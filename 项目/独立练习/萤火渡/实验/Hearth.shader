Shader "Lab/Hearth"{
 Properties{_MainTex("Paint",2D)="white"{}}
 SubShader{
 Pass{
 Cull Off
 CGPROGRAM
 #pragma target 4.5
 #pragma vertex vert
 #pragma fragment frag
 #include "UnityCG.cginc"
 sampler2D _MainTex,_SunZ,_PointZ,_Mirror;
 float4x4 _SunVP,_PointVP,_OtherVP;
 float3 _L,_Key,_Ambient,_Mist,_Src,_Flux;
 float _State,_Room,_Dapple,_WithShadow,_LightSize,_Reflection,_Pigment,_Air,_Tick,_Rim;
 float4 _Lanterns[8],_Tints[8];
 struct Vin{float4 vertex:POSITION;float3 normal:NORMAL;float4 color:COLOR;float2 uv:TEXCOORD0;};
 struct VOut{float4 vertex:SV_POSITION;float3 w:TEXCOORD0;float3 normal:TEXCOORD1;float4 color:COLOR;float2 uv:TEXCOORD2;};
 VOut vert(Vin v){
  VOut o;o.vertex=UnityObjectToClipPos(v.vertex);o.w=mul(unity_ObjectToWorld,v.vertex).xyz;
  o.normal=v.normal;o.uv=v.uv;o.color=v.color;return o;
 }
 float h(float2 p){
  p=frac(p*float2(.1031,.11369));p+=dot(p,p.yx+25.64);return frac((p.x+p.y)*p.y);
 }
 float noise(float2 p){
  float2 a=floor(p),f=frac(p);f=f*f*(3-2*f);
  return lerp(lerp(h(a),h(a+float2(1,0)),f.x),lerp(h(a+float2(0,1)),h(a+1),f.x),f.y);
 }
 float readZ(sampler2D map,float2 uv,float z,float bias){
  return smoothstep(-bias,bias,tex2Dlod(map,float4(uv,0,0)).r-z+bias);
 }
 float Beam(float3 w) {
   // An art-directed overhead cookie in the sun's frame, fixed to the same ground ray.
   float2 p=w.xz-w.y*_L.xz/_L.y;
   float shift=.11*sin(_Tick);
   float window=exp(-pow(abs(p.y-.38+.09*p.x),2)*.24);
   float q=p.x+shift+.045*sin(2*p.y);
   float cuts=.92*exp(-pow(abs(q+.07),2)*4.68)+.79*exp(-pow(abs(q-1.21),2)*8.)
     +.53*exp(-pow(abs(q+.87),2)*69.)+.61*exp(-pow(abs(q+2.79),2)*13.);
   return saturate(cuts*window);
 }
 float sunshine(float3 w){
  float2 uv=mul(_SunVP,float4(w,1)).xy*.5+.5;
  if(max(abs(uv.x-.5),abs(uv.y-.5))>.498)return 1;
  return readZ(_SunZ,uv,-dot(_L,w),.021);
 }
 float flareShadow(float3 w){
  float4 q=mul(_PointVP,float4(w,1));float2 uv=q.xy/q.w*.5+.5;
  if(q.w<.015||max(abs(uv.x-.5),abs(uv.y-.5))>.498)return 1;
  float z=distance(w,_Src);float2 d=float2(.00045,.00045);
  return .25*(readZ(_PointZ,uv+d,z,.012)+readZ(_PointZ,uv-d,z,.012)
    +readZ(_PointZ,uv+float2(d.x,-d.y),z,.012)+readZ(_PointZ,uv+float2(-d.x,d.y),z,.012));
 }
 float4 frag(VOut i):SV_Target{
   float3 w=i.w;float kind=round(i.color.w);float4 col=i.color;
   float3 N=normalize(i.normal);
   float2 uv=i.uv;
   bool sprite=kind==3;
   if(sprite){
      float4 src=tex2Dlod(_MainTex,float4(uv,0,0));
      clip(src.a-.5);col.rgb=src.rgb;
   }
   if(_State==1)return float4(-dot(w,_L),0,0,1);
   if(_State==2)return float4(length(w-_Src),0,0,1);
   if(_State==3 && w.y<.021)discard;
   float3 eye=_WorldSpaceCameraPos.xyz-w;
   float depth=length(eye);
   float3 V=eye/depth;
   if(kind==9)return float4(1,1,1,depth);
   float3 tex=col.rgb;
   float3 grid=floor(w*20.+.001);
   float2 xz=grid.xz+float2(.19,1.038)*grid.y;
   float speck=h(xz)-.5;
   float pat=noise(xz*.095)*.6+noise(xz*.34)*.4-.5;
   if(!sprite){
     tex*=1+.34*pat+.118*speck;
     if(kind==1){ // timber grain
      float streak=noise(xz*float2(.22,.039));
      tex*=.76+.46*streak;
     }
     if(kind==2){ // mineral flecks and lichen
      tex=lerp(tex,tex*float3(.67,1.24,.64),smoothstep(.13,.34,pat)*(_Room==0?.78:.034));
     }
     if(kind==4)tex*=.85+.3*h(floor(xz*.45));
   }
   float3 base=tex;
   float rim=0;
   if(sprite){
      float2 e=float2(1./32,1./40);
      float4 a=tex2Dlod(_MainTex,float4(uv+float2(e.x,0),0,0));
      float4 b=tex2Dlod(_MainTex,float4(uv-float2(e.x,0),0,0));
      float4 c=tex2Dlod(_MainTex,float4(uv+float2(0,e.y),0,0));
      float4 d=tex2Dlod(_MainTex,float4(uv-float2(0,e.y),0,0));
      float2 edge=float2(b.a-a.a,d.a-c.a);
      float2 grad=float2(b.r-a.r,d.r-c.r);
      N=normalize(float3(edge*2.1+grad*.28+(uv-float2(.52,.48))*.94,-.85));
      rim=saturate(length(edge))*_Rim;
   }
   float3 response=_Ambient*(.89+.31*N.y);
   float lit=sunshine(w+N*.016);
   if(_Room==0)lit*=.47+.65*Beam(w);
   float ndl=saturate(dot(N,_L));
   response+=_Key*lit*(.08+ndl*.92);
   float3 bounce=0;
   [unroll] for(int j=0;j<8;j++){
     float3 toLamp=_Lanterns[j].xyz-w;
     float d2=max(.005,dot(toLamp,toLamp));
     float strength=saturate(1.-d2*_Lanterns[j].w);
     bounce+=_Tints[j].rgb*(strength*strength/(.5+d2*.47))*(.18+.82*saturate(dot(N,toLamp*rsqrt(d2))));
   }
   float3 p=_Src-w;
   float PL=max(.001,length(p));p/=PL;
   float vis=1;
   if(!sprite&&_WithShadow>.5&&_LightSize>0)vis=flareShadow(w+N*.012);
   float falloff=pow(saturate(1.-PL/max(.01,_LightSize)),2)*vis;
   float3 energy=_Flux*falloff;
   float3 direct=energy*(.18+.82*saturate(dot(N,p)));
   float3 rgb=base*(response+bounce+direct);
   if(sprite){
      // Painted clusters keep their own minimum value, point filtering preserves edges.
      float3 shade=base*(.62+.34*_Ambient+.21*response+.43*bounce+.41*direct);
      shade+=rim*(saturate(dot(N,_L))*lit*_Key*.38+direct*.29+bounce*.29);
      shade+=energy*.028*base;
      rgb=lerp(rgb,shade,_Pigment);
      if(_Pigment<-.1)rgb=base;
   }
   if(kind==5)rgb=tex*(1+.045*sin(_Tick*5+w.x*2));
   if(kind==6)rgb=tex; // lit distant window signs
   if(kind==7 && _Reflection>.1 && _State==0 && N.y>.7){
      float4 pr=mul(_OtherVP,float4(w,1));
      float2 reflUV=pr.xy/pr.w*.5+.5;
      float2 tile=floor(w.xz*31.)/31;
      float ripple=noise(tile*float2(4,17)+float2(cos(_Tick*2),sin(_Tick*2)));
      float puddle=smoothstep(.23,.73,noise(tile*.66)+.13*pat);
      float2 warp=float2(pat*.022+.002*sin(w.z*48+_Tick*5),.03*(ripple-.5));
      float3 reflectCol=tex2Dlod(_Mirror,float4(saturate(reflUV+warp),0,0)).rgb;
      rgb=lerp(rgb,reflectCol*float3(.94,.94,1.15),(.10+.5*puddle)*(.65+.42*ripple));
   }
   if(_Room==2 && kind==2 && N.y>.65){
      rgb+=energy*pow(saturate(dot(reflect(-p,N),V)),12)*.32;
   }
   if(kind==8)rgb=tex*(_Flux.r+.055);
   if(_State==3)return float4(rgb,1);
   float farFog=max(0,w.z-1);
   float thick=(_Room==0?.066:(_Room==1?.044:.068));
   float haze=(1-exp(-farFog*thick))*.97;
   rgb=lerp(rgb,_Mist,haze);
   if(_Room==0 && _Air>.1){
      float sum=0;float span=min(depth,31.);
      float jitter=frac(52.982*frac(dot(floor(i.vertex.xy),float2(.067,.00584))));
      [loop]for(int j=0;j<56;j++){
         float t=(j+jitter)/56;
         float3 s=_WorldSpaceCameraPos-V*(depth-span*(1-t));
         float mask=smoothstep(-6.,.4,s.z);
         sum+=sunshine(s)*mask*(.035+Beam(s)*4.1);
      }
      rgb+=float3(1,.81,.43)*sum*(span*.00118);
   }
   return float4(max(rgb,0),depth);
 }
 ENDCG
 }
 }
}