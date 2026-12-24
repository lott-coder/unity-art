Shader "Storm/Ran/Salt spray"
{
 Properties { _Opacity ("Opacity", Range(0,1))=1 }
 SubShader
 {
  Tags { "Queue"="Transparent+4" "RenderType"="Transparent" }
  Cull Off ZWrite Off Blend SrcAlpha OneMinusSrcAlpha
  Pass
  {
   CGPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #include "UnityCG.cginc"
   float _Opacity;
   struct Out {float4 pos:SV_POSITION;fixed4 col:COLOR;};
   Out vert (appdata_full i) {
    Out o;o.pos=UnityObjectToClipPos(i.vertex);o.col=i.color;o.col.a*=_Opacity;return o;
   }
   fixed4 frag(Out i):SV_Target {return i.col;}
   ENDCG
  }
 }
}
