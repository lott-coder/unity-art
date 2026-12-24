Shader "OpenCity/Yunagi Road Contact"
{
 SubShader
 {
  Tags { "Queue"="Transparent-100" "RenderType"="Transparent" "IgnoreProjector"="True" }
  Pass
  {
   Blend One OneMinusSrcAlpha
   ZWrite Off
   Cull Back
   CGPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #include "UnityCG.cginc"
   float4 _StationTime;
   struct v2f { float4 pos:SV_POSITION; float2 uv:TEXCOORD0; half beam:TEXCOORD1; half facing:TEXCOORD2; };
   v2f vert(appdata_full v)
   {
    v2f o;
    o.pos=UnityObjectToClipPos(v.vertex);
    o.beam=step(.7,v.color.r)+step(.65,v.color.r-v.color.b);
    o.facing=saturate(dot(UnityObjectToWorldNormal(v.normal),normalize(WorldSpaceViewDir(v.vertex))));
    o.uv=v.texcoord.xy;
    return o;
   }
   half4 frag(v2f i):SV_Target
   {
    float2 p=abs(i.uv*2-1);
    if(i.beam>1.5)
    {
     half lens=saturate(1-length(p));
     half3 aura=half3(.68,.49,.245)*lens*lens*i.facing*_StationTime.y;
     return half4(aura,0);
    }
    if(i.beam>.5)
    {
     float f=i.uv.y;
     half spread=1.-smoothstep(.055,.98,p.x/(.427+.58*f));
     half atten=smoothstep(.06,.29,f)*(1.-smoothstep(.28,.97,f));
     return half4(half3(.235,.186,.114)*spread*atten*_StationTime.y,0);
    }
    float q=length(max(0,p-float2(.529,.659))/float2(.465,.341));
    half opacity=.47*(1-smoothstep(.15,1.,q));
    return half4(half3(.072,.066,.132)*opacity,opacity);
   }
   ENDCG
  }
 }
}
