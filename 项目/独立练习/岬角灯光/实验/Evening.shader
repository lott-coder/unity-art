// Built-in, Gamma. World directions stay continuous across the six skybox faces.
Shader "Cape/Evening" {
Properties {
 _ToSun("Surface to sun",Vector)=(0,0.3,0.95,0)
 _Phase("Weather phase",Float)=0
}
SubShader {
 Tags {"Queue"="Background" "RenderType"="Background" "PreviewType"="Skybox"}
 Cull Off ZWrite Off
 Pass {
 CGPROGRAM
 #pragma target 3.5
 #pragma vertex vert
 #pragma fragment frag
 #include "UnityCG.cginc"
 float3 _ToSun;
 float _Phase;
 struct vOut {float4 pos:SV_POSITION; float3 ray:TEXCOORD0;};
 vOut vert(float4 p:POSITION) {vOut o; o.pos=UnityObjectToClipPos(p); o.ray=p.xyz; return o;}
 float hash21(float2 p){
   float3 a=frac(float3(p.xyx)*float3(.1271,.1517,.1633));
   a+=dot(a,a.yzx+23.17); return frac((a.x+a.y)*a.z);
 }
 float n(float2 p){
   float2 b=floor(p),f=frac(p);f=f*f*(3.-2.*f);
   return lerp(lerp(hash21(b),hash21(b+float2(1,0)),f.x),
               lerp(hash21(b+float2(0,1)),hash21(b+1),f.x),f.y);
 }
 float field(float2 p){
   float2x2 m=float2x2(1.82,1.07,-1.07,1.82);
   float a=.5*n(p);p=mul(m,p)+2.12;
   a+=.25*n(p);p=mul(m,p)+5.53;
   a+=.135*n(p);p=mul(m,p);
   return a+.07*n(p)+.045*n(mul(m,p));
 }
 float3 air(float3 v,float3 sun,float phase){
   float h=max(v.y,0.);
   float d=length(v-sun);
   float toward=dot(sun,v);
   float hot=exp(-d*3.3);
   float3 low=lerp(float3(.8,.57,.62),float3(1.,.72,.40),smoothstep(-.2,.9,toward));
   float3 high=lerp(float3(.06,.16,.35),float3(.125,.30,.53),saturate(1.-h));
   float3 mid=lerp(float3(.48,.41,.65),float3(.62,.47,.61),saturate(toward));
   float3 col=lerp(low,mid,smoothstep(.00,.38,h));
   col=lerp(col,high,smoothstep(.18,.54,h));
   col+=hot*float3(.63,.29,.0);
   col+=float3(.17,.075,.012)*exp(-abs(h-.075)*16.)*saturate(toward);
   // Two cloud sheets, with a closed advection path. Keep the sun and coast fixed.
   float2 drift=float2(sin(phase),cos(phase));
   float2 uv=v.xz/(h+.106);
   float fil=field(uv*float2(.83,2.7)+drift*.17+float2(1,5));
   col=lerp(col,float3(.99,.68,.61)+hot*.18,smoothstep(.53,.82,fil)*.54);
   float2 q=uv*float2(1.12,1.58)+float2(12.2,24.1)+.32*drift;
   float f=field(q);
   float cut=.52+.14*exp(-d*5.);
   float cover=smoothstep(cut-.025,cut+.02,f)*smoothstep(.01,.105,h);
   float edge=saturate((f-field(q-.09*sun.xz))*(-8.)+.25);
   float3 c1=lerp(float3(.37,.27,.50),float3(.97,.46,.32),saturate(hot*1.65+.23+h*.33));
   float3 c2=lerp(float3(1.,.50,.37),float3(1.,.92,.59),saturate(hot*1.8+h*.21));
   float3 cloud=lerp(c1,c2,saturate(.76*edge+.34-2.9*(f-cut)));
   col=lerp(col,cloud,cover*.94);
   col+=float3(1.,.72,.22)*exp(-d*18.)*.76;
   col=lerp(col,float3(1.,1.,.84),1.-smoothstep(.050,.053,d));
   // Distant headlands. No azimuth angle unwrap and no singular pole coordinates.
   float2 pos=v.xz;
   float farRidge=.005+.126*field(pos*7.4+1.8)+.017*n(pos*70)-.050*saturate(toward);
   float nearRidge=.009+.075*field(pos*12+7.7)+.008*n(pos*81)-.049*toward;
   col=lerp(col,float3(.49,.34,.50)+float3(.50,.26,.06)*hot,1.-smoothstep(farRidge-.001,farRidge+.001,h));
   col=lerp(col,float3(.29,.25,.42)+float3(.26,.09,.03)*hot,1.-smoothstep(nearRidge-.001,nearRidge+.001,h));
   return col;
 }
 float4 frag(vOut i):SV_Target{
   float3 v=normalize(i.ray);
   float3 s=normalize(_ToSun);
   float3 c=air(v,s,_Phase);
   // The lower hemisphere is a painted suggestion of the sea, not a reflective plane.
   if(v.y<.001){
     float h=max(0.,-v.y);
     float2 st=v.xz/(h+.036);
     float ripple=n(st*float2(2.1,28.)+.46*float2(cos(_Phase),sin(_Phase)));
     float band=n(st*float2(1.1,10.)-.32*float2(cos(_Phase),sin(_Phase)));
     float glint=length(v.xz-s.xz*rsqrt(max(1e-6,dot(s.xz,s.xz)))*length(v.xz));
     float beam=exp(-glint*(20.+36.*ripple));
     float3 water=lerp(float3(.95,.51,.38),float3(.29,.27,.48),smoothstep(0.,.115,h));
     water=lerp(water,float3(.035,.23,.31),smoothstep(.07,.32,h));
     water+=(float3(.15,.10,.10)*(band-.34)+.13*smoothstep(.73,.91,ripple))*(1.-.83*smoothstep(.44,.96,h));
     water+=float3(1.,.61,.12)*(beam*(.35+1.7*smoothstep(.41,.76,band))+
       smoothstep(.76,.84,ripple)*exp(-glint*10.)*.74)*smoothstep(0.,.009,h)*(1.-smoothstep(.36,.78,h));
     c=lerp(c,water,smoothstep(-.0005,.001,-v.y));
   }
   return float4(c,1);
 }
 ENDCG
 }
}
}
