Shader "OpenCity/Yunagi Cabin"
{
 Properties { _Tint("Sky reflection",Color)=(.23,.375,.494,1) }
 SubShader
 {
  Tags { "Queue"="Transparent-40" "RenderType"="Transparent" }
  Pass
  {
   Blend SrcAlpha OneMinusSrcAlpha
   ZWrite Off
   Cull Back
   CGPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #include "UnityCG.cginc"
   half4 _StationTime,_StationWeights,_Tint;
   struct v2f { float4 pos:SV_POSITION; float3 world:TEXCOORD0; half3 normal:TEXCOORD1; float2 uv:TEXCOORD2; };
   v2f vert(appdata_base v)
   {
    v2f o;
    o.pos=UnityObjectToClipPos(v.vertex);
    o.world=mul(unity_ObjectToWorld,v.vertex).xyz;
    o.normal=UnityObjectToWorldNormal(v.normal);
    o.uv=v.texcoord.xy;
    return o;
   }
   half4 frag(v2f i):SV_Target
   {
    half4 w=_StationTime.w>.5?_StationWeights:half4(.25926,.74074,0,0);
    float3 V=normalize(_WorldSpaceCameraPos-i.world);
    float3 N=normalize(i.normal);
    float edge=1-saturate(dot(V,N));
    float3 R=reflect(-V,N);
    float2 uv=i.uv;
    half deck=(1-smoothstep(1.8,2.76,abs(i.world.x-20)));
    half3 sky=w.x*half3(.93,.693,.547)+w.y*half3(.58,.814,.94)+w.z*half3(1,.626,.404)+w.w*half3(.145,.249,.489);
    float streak=uv.x-uv.y*.235+.17*R.x+.067*R.z;
    float strip=smoothstep(.58,.594,streak)-smoothstep(.69,.702,streak)+smoothstep(.723,.733,streak)-smoothstep(.75,.762,streak);
    half reflection=.26*smoothstep(.42,.45,uv.y+.157*R.y)+.36*strip;
    half3 glass=lerp(_Tint.rgb*(1-.58*w.w),sky,reflection)*(.98-.33*deck);
    glass*=1-.35*smoothstep(.878,.97,uv.y);
    return half4(glass,.31+.37*edge*edge+.18*strip+.15*smoothstep(.86,.97,uv.y));
   }
   ENDCG
  }
 }
}
