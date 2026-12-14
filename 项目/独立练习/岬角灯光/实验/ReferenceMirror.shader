Shader "Cape/ReferenceMirror" {
 Properties { _Env("Captured sky",Cube)=""{} }
 SubShader {Pass{
 CGPROGRAM
 #pragma vertex vert
 #pragma fragment frag
 #include "UnityCG.cginc"
 samplerCUBE _Env;
 struct vOut {float4 pos:SV_POSITION; float3 N:TEXCOORD0; float3 I:TEXCOORD1;};
 vOut vert(appdata_base v){
   vOut o; o.pos=UnityObjectToClipPos(v.vertex);
   o.N=UnityObjectToWorldNormal(v.normal);
   o.I=mul(unity_ObjectToWorld,v.vertex).xyz-_WorldSpaceCameraPos;
   return o;
 }
 float4 frag(vOut i):SV_Target {
   return float4(texCUBE(_Env,reflect(normalize(i.I),normalize(i.N))).rgb,1.);
 }
 ENDCG
 }
 UsePass "Legacy Shaders/VertexLit/SHADOWCASTER"
 }
}
