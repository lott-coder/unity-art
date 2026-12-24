Shader "Station/Menu/Print" {
Properties {
  [PerRendererData] _MainTex ("Sprite",2D) = "white" {}
  _Ink ("Midnight", Color) = (0.095,0.08,0.235,1)
  _Paper ("Porcelain", Color) = (1,0.987,0.972,1)
  _Fire ("Signal", Color) = (1,0.26,0.118,1)
}
SubShader {
 Tags { "Queue"="Transparent" "RenderType"="Transparent" "IgnoreProjector"="True" "CanUseSpriteAtlas"="True" }
 Cull Off ZWrite Off ZTest [unity_GUIZTestMode]
 Blend SrcAlpha OneMinusSrcAlpha
 Pass {
  CGPROGRAM
  #pragma vertex vert
  #pragma fragment frag
  #include "UnityCG.cginc"
  sampler2D _MainTex;
  fixed4 _Ink,_Paper,_Fire;
  struct V {float4 vertex:POSITION; float2 uv:TEXCOORD0; fixed4 color:COLOR;};
  struct O {float4 clip:SV_POSITION; float2 uv:TEXCOORD0; fixed4 color:COLOR;};
  O vert(V input){ O o; o.clip=UnityObjectToClipPos(input.vertex);o.uv=input.uv;o.color=input.color;return o; }
  fixed4 frag(O input):SV_Target{
    fixed4 src=tex2D(_MainTex,input.uv);
    // Preserve local ink values. A narrow knockout separates successive print exposures.
    float brightness=dot(src.rgb,float3(.23,.59,.18));
    float coverage=smoothstep(.12,.98,brightness);
    float signal=smoothstep(.13,.48,src.r-max(src.b,src.g));
    fixed3 printColor=lerp(lerp(_Ink.rgb,_Paper.rgb,coverage),_Fire.rgb,signal);
    fixed3 paint=lerp(src.rgb,printColor,.34);
    return fixed4(paint*input.color.rgb,smoothstep(.047,.987,src.a)*smoothstep(.48,.52,input.color.a));
  }
  ENDCG
 }
}
}
