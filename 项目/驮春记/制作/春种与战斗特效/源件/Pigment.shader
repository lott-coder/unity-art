Shader "Tuochunji/SpringFX/Pigment" {
 Properties {
   _MainTex ("Paint", 2D) = "white" {}
   _Opacity ("Opacity",Float)=1
   _Color ("Dye",Color) = (1,1,1,1)
   _Arena ("Arena X Z radius enabled",Vector)=(0,0,0,0)
   _Wall ("Wall normal X Z + offset enabled",Vector)=(0,0,0,0)
   _Wall2 ("Second plane",Vector)=(0,0,0,0)
   _Safe ("Safe X Z radius enabled",Vector)=(0,0,0,0)
 }
 SubShader {
  Tags {"Queue"="Transparent" "RenderType"="Transparent" "IgnoreProjector"="True" }
  Pass {
   Cull Off ZWrite Off ZTest LEqual Blend SrcAlpha OneMinusSrcAlpha
   Offset -1,-1
   CGPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #include "UnityCG.cginc"
   struct vout {float4 pos:SV_POSITION;float2 uv:TEXCOORD0; float2 world:TEXCOORD1; fixed4 tint:COLOR;};
   sampler2D _MainTex; fixed4 _Color; float _Opacity; float4 _Arena,_Safe,_Wall,_Wall2;
   vout vert(appdata_full i){
    vout o;o.pos=UnityObjectToClipPos(i.vertex);o.world=mul(unity_ObjectToWorld,i.vertex).xz;
    o.uv=i.texcoord.xy;o.tint=i.color*_Color;o.tint.a*=_Opacity;return o;
   }
   fixed4 frag(vout i):SV_Target{
    float2 x=i.world;
    if(_Arena.w>0) clip(_Arena.z*_Arena.z-dot(x-_Arena.xy,x-_Arena.xy));
    if(_Safe.w>0 && dot(x-_Safe.xy,x-_Safe.xy)<=_Safe.z*_Safe.z) discard;
    if(_Wall.w>0) clip(dot(_Wall.xy,x)+_Wall.z);
    if(_Wall2.w>0) clip(dot(_Wall2.xy,x)+_Wall2.z);
    return tex2D(_MainTex,i.uv)*i.tint;
   }
   ENDCG
  }
 }
}
