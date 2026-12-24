Shader "Storm/Ran/Harbour Ink"
{
 Properties
 {
  _Width ("Ink mm", Range(0,4))=2.05
  _Rim ("Sky bounce", Range(0,1))=.32
  _Sun ("Key direction", Vector)=(.52,.82,-.46,0)
  _Ink ("Contour", Color)=(.052,.043,.103,1)
 }
 SubShader
 {
  Tags { "Queue"="Geometry" "RenderType"="Opaque" "DisableBatching"="True" }
  Pass
  {
   Name "Outline"
   Cull Front
   CGPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #include "UnityCG.cginc"
   float _Width;
   fixed4 _Ink;
   struct Out {float4 pos: SV_POSITION;float type:TEXCOORD0;};
   Out vert (appdata_full i) {
    Out o;
    float3 v=mul(UNITY_MATRIX_MV,i.vertex).xyz;
    float3 n=mul((float3x3)UNITY_MATRIX_V,UnityObjectToWorldNormal(i.normal));
    v+=n*(_Width*.001);
    v.z-=_Width*.00065;
    o.pos=mul(UNITY_MATRIX_P,float4(v,1));o.type=i.color.a;
    return o;
   }
   fixed4 frag(Out i):SV_Target { clip(.68-i.type);return _Ink; }
   ENDCG
  }
  Pass
  {
   Name "Key"
   Cull Off
   CGPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #include "UnityCG.cginc"
   float4 _Sun;float _Rim;
   struct Out {float4 pos: SV_POSITION;float3 normal:TEXCOORD0;fixed4 col:COLOR;};
   Out vert (appdata_full i) {
    Out o;o.pos=UnityObjectToClipPos(i.vertex);o.normal=UnityObjectToWorldNormal(i.normal);o.col=i.color;return o;
   }
   fixed4 frag(Out i):SV_Target {
    float3 n=normalize(i.normal);
    float l=dot(n,normalize(_Sun.xyz));float a=i.col.a*5.1;
    float3 c=i.col.rgb;
    float3 umbra=lerp(c*float3(.48,.50,.68),float3(.23,.15,.30),.16);
    float3 col=l<-.33?umbra*.69:l<.16?umbra:c;
    if(a>1.5&&a<2.5&&l>.8)col=lerp(c,float3(1,1,.87),.42);
    if(a>2.5)col=a>3.5||l>-.19?c:c*float3(.87,.66,.71);
    if(a<2.5&&-n.z<.22&&n.y>-.25&&n.x<-.17)col=lerp(col,float3(.37,.82,1),_Rim);
    return fixed4(col,1);
   }
   ENDCG
  }
 }
}
