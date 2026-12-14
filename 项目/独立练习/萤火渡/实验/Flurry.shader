Shader "Lab/Flurry"{
 SubShader{
 Tags{"Queue"="Transparent"}
 Pass{
 Cull Off ZWrite Off ColorMask RGB Blend SrcAlpha OneMinusSrcAlpha
 CGPROGRAM
 #pragma vertex vert
 #pragma fragment frag
 #pragma target 4.0
 #include "UnityCG.cginc"
 struct data{float4 pos:SV_POSITION;float4 tone:COLOR;float2 uv:TEXCOORD0;};
 data vert(float4 v:POSITION,float4 c:COLOR,float2 uv:TEXCOORD0){
  data o;o.pos=UnityObjectToClipPos(v);o.tone=c;o.uv=uv*2-1;return o;
 }
 float4 frag(data i):SV_Target{
  float2 v=i.uv;
  float l=length(v);float a=i.tone.a;
  if(a<0)a=-a*smoothstep(.67,.83,l)*(1.-smoothstep(.83,.98,l));
  else if(a>2)a=(a-2)*exp(-l*l*6);
  else a*=saturate(1-l*l);
  return float4(i.tone.rgb,saturate(a));
 }
 ENDCG
 }
 }
}