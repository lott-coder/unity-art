Shader "Star/Dust" {
Properties {
    _MainTex ("Tile", 2D) = "white" {}
    _Gain ("Linear gain",Float) = 1
    [Enum(UnityEngine.Rendering.BlendMode)] _Dst ("Blend dest",Float) = 1
}
SubShader {
Tags { "RenderPipeline"="UniversalPipeline" "Queue"="Transparent" "RenderType"="Transparent" }
Pass {
ZWrite Off Cull Off Blend SrcAlpha [_Dst]
HLSLPROGRAM
#pragma vertex vert
#pragma fragment frag
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
TEXTURE2D(_MainTex); SAMPLER(sampler_MainTex);
CBUFFER_START(UnityPerMaterial)
float _Gain;
CBUFFER_END
struct Attr { float3 pos: POSITION; float2 uv:TEXCOORD0; half4 color:COLOR; };
struct Var { float4 pos:SV_POSITION; float2 uv:TEXCOORD0; half4 color:COLOR; };
Var vert(Attr a) { Var o; o.pos=TransformObjectToHClip(a.pos); o.uv=a.uv; o.color=a.color; return o; }
half4 frag(Var i):SV_Target {
    half4 c=SAMPLE_TEXTURE2D(_MainTex,sampler_MainTex,i.uv)*i.color;
    return half4(c.rgb*_Gain,c.a);
}
ENDHLSL
}
}
}