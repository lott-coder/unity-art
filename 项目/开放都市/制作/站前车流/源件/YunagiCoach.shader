Shader "OpenCity/Yunagi Coach"
{
 Properties
 {
  [NoScaleOffset] _MainTex("Coach transfers",2D)="white"{}
  _Livery("Fleet number",Range(0,3))=0
  _Brake("Brake pressure",Range(0,1))=0
  _Paint0("Paint A",Color)=(.88,.35,.3,1)
  _Paint1("Paint B",Color)=(.45,.75,.7,1)
  _Paint2("Paint C",Color)=(.94,.76,.4,1)
  _Paint3("Paint D",Color)=(.45,.54,.74,1)
  _Roof0("Roof A",Color)=(1,.93,.86,1)
  _Roof1("Roof B",Color)=(.22,.31,.42,1)
  _Roof2("Roof C",Color)=(1,.94,.85,1)
  _Roof3("Roof D",Color)=(.87,.91,.95,1)
 }
 SubShader
 {
  Tags { "Queue"="Geometry" "RenderType"="Opaque" }
  Pass
  {
   Tags { "LightMode"="ForwardBase" }
   CGPROGRAM
   #pragma target 3.0
   #pragma vertex vert
   #pragma fragment frag
   #pragma multi_compile_fwdbase nolightmap nodynlightmap nodirlightmap novertexlight
   #include "UnityCG.cginc"
   #include "AutoLight.cginc"
   float4 _StationTime, _StationWeights, _StationSun;
   sampler2D _StationPools, _MainTex;
   half4 _Paint0,_Paint1,_Paint2,_Paint3,_Roof0,_Roof1,_Roof2,_Roof3;
   float _Livery, _Brake;
   struct Input
   {
    float4 vertex:POSITION;
    float3 normal:NORMAL;
    half4 color:COLOR;
    float2 uv:TEXCOORD0;
   };
   struct Data
   {
    float4 pos:SV_POSITION;
    float3 world:TEXCOORD0;
    float3 N:TEXCOORD1;
    float2 uv:TEXCOORD2;
    half4 color:COLOR;
    SHADOW_COORDS(3)
   };
   Data vert(Input v)
   {
    Data o;
    o.pos=UnityObjectToClipPos(v.vertex);
    o.world=mul(unity_ObjectToWorld,v.vertex).xyz;
    o.N=UnityObjectToWorldNormal(v.normal);
    o.uv=v.uv;
    o.color=v.color;
    float code=round(v.color.a*12.75);
    float slot=clamp(round(_Livery),0.,3.);
    half4 paint=slot<.5?_Paint0:slot<1.5?_Paint1:slot<2.5?_Paint2:_Paint3;
    half4 roof=slot<.5?_Roof0:slot<1.5?_Roof1:slot<2.5?_Roof2:_Roof3;
    if(code==1)o.color.rgb*=paint.rgb;
    if(code==2)o.color.rgb*=roof.rgb;
    if(code==10)
    {
     float id=4*(round(v.color.r*4)-1)+slot;
     float row=floor(id/6.);
     o.uv+=float2((id-row*6)*170.,-row*80.)/1024.;
     o.color.rgb=1;
    }
    TRANSFER_SHADOW(o)
    return o;
   }
   half4 frag(Data i):SV_Target
   {
    half4 w=_StationTime.w>.5?_StationWeights:half4(.25926,.74074,0,0);
    float3 sun=_StationTime.w>.5?_StationSun.xyz:normalize(float3(.654,.603,.226));
    half lamps=saturate(_StationTime.y);
    half brake=saturate(_Brake);
    half3 N=normalize(i.N);
    float3 ray=_WorldSpaceCameraPos-i.world;
    half3 V=normalize(ray);
    half d=dot(N,sun);
    half rim=1-saturate(dot(V,N));
    half live=SHADOW_ATTENUATION(i);
    // Street-level skylight occlusion under the deck. No elevated lamp contribution here.
    half over=1-smoothstep(1.72,2.38,abs(i.world.x-20));
    half lookout=(1-smoothstep(1.28,1.81,abs(i.world.x-16.6)))*(1-smoothstep(2.71,3.32,abs(i.world.z-18)));
    half shelter=max(over,lookout)*(1-smoothstep(3.1,3.72,i.world.y))*(1-smoothstep(10.,12.,abs(i.world.z-18)));
    half sunlit=smoothstep(.012,.1,d)*saturate(1.-(1.-live)*1.45)*(1-.89*shelter);
    half3 tex=tex2D(_MainTex,i.uv).rgb;
    half code=round(i.color.a*12.75);
    half3 base=i.color.rgb*tex;
    if(code==11)base=lerp(base,i.color.rgb,smoothstep(.89,.99,min(tex.g,tex.b))*.052);
    half3 warmth=w.x*half3(1.05,.861,.759)+w.y*half3(1.025,1,.994)+w.z*half3(1.17,.94,.711)+w.w*half3(.35,.438,.69);
    half3 shade=w.y*half3(.636,.727,.872)+(w.x+w.z)*half3(.49,.51,.711)+w.w*half3(.21,.276,.473);
    half3 bounce=lerp(half3(.052,.045,.091),half3(.019,.029,.064),w.w);
    half3 body=base*lerp(shade+.056*N.y,warmth*(.865+.149*d),sunlit)+bounce;
    body*=lerp(.858,1.,live)*(1-.221*shelter);
    half3 pools=tex2D(_StationPools,(i.world.xz+float2(32,12))/64).rgb;
    half3 local=(half3(.49,.252,.089)*pools.r+half3(.085,.23,.35)*pools.g)*(.77+.18*N.y);
    body+=lamps*local*(base+.273);
    // Lacquer edge, chrome, canvas and rubber have deliberately different highlights.
    half coat=(code==1 || code==2 || code==8);
    half gleam=smoothstep(.966,.988,dot(reflect(-V,N),sun))*sunlit;
    body+=coat*(rim*rim*.118*(.34+.66*sunlit)+gleam*.209)*warmth*(1-.68*shelter);
    body*=1-.225*smoothstep(.81,.99,rim);
    if(code==9)body=lerp(body,base*(.84-.48*w.w-.19*shelter)+bounce,.47);
    if(code==4)body=lerp(body,half3(1,.969,.796),lamps);
    if(code==5)body=lerp(body,half3(.88,.083,.126),lamps*.86);
    if(code==6)body=lerp(body,half3(1,.236,.143),brake);
    if(code==5)body=lerp(body,half3(1,.154,.092),brake);
    if(code==10)body=lerp(body,tex*.77,lamps*.34);
    if(code==7)body=lerp(body,tex*i.color.rgb*half3(1.12,1.031,.9),lamps*.862);
    half3 mist=w.x*half3(.97,.79,.76)+w.y*half3(.69,.853,1)+w.z*half3(.98,.69,.63)+w.w*half3(.112,.153,.311);
    half haze=1-exp(-.0087*max(0,length(ray)-8.)*(1.+w.x*.41+w.w*.57));
    if(code>=4 && code<=7)haze*=1-.46*max(lamps,brake);
    return half4(lerp(body,mist,haze),1);
   }
   ENDCG
  }
  UsePass "Legacy Shaders/VertexLit/SHADOWCASTER"
 }
 Fallback Off
}
