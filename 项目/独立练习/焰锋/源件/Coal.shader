Shader "Cinder/Coal" {
SubShader{
Tags { "RenderType"="Transparent" "Queue"="Transparent+9" }
Pass {
Cull Off ZWrite Off Blend One One
HLSLPROGRAM
#pragma vertex vert
#pragma fragment frag
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
struct V {float4 p:SV_POSITION; float2 uv:TEXCOORD0; half4 c:COLOR;};
V vert(float3 p:POSITION,float2 uv:TEXCOORD0,half4 c:COLOR){V o;o.p=TransformObjectToHClip(p);o.c=c;o.uv=uv;return o;}
float4 frag(V i):SV_Target{
    float2 v=i.uv-.5;
    float d=abs(v.x)*2.25+abs(v.y+v.x*.26)*1.9;
    float r=1-smoothstep(.04,.91,d);
    return float4(i.c.rgb*i.c.a*(float3(5,2.4,.61)*r+float3(.57,.094,.008)*saturate(1-d)),0);
}
ENDHLSL
}
}
}
