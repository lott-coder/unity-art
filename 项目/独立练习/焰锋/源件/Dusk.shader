Shader "Cinder/Dusk" {
Properties { _Flux ("Cloud field",2D)="gray"{} }
SubShader {
Tags { "Queue"="Background" }
Pass {
Cull Off ZWrite Off
HLSLPROGRAM
#pragma vertex vert
#pragma fragment frag
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
TEXTURE2D(_Flux); SAMPLER(sampler_Flux);
struct V {float4 p:SV_POSITION;float2 uv:TEXCOORD0;};
V vert(float3 p:POSITION,float2 uv:TEXCOORD0){ V o;o.p=TransformObjectToHClip(p);o.uv=uv;return o;}
float4 frag(V i):SV_Target{
    float2 uv=GetNormalizedScreenSpaceUV(i.p);
    float2 p=uv-.5;
    float r=length(p*float2(1.35,1.0));
    float2 q=uv*float2(.84,.39);
    q.x+=q.y*.55;
    float4 g=SAMPLE_TEXTURE2D(_Flux,sampler_Flux,q);
    float4 w=SAMPLE_TEXTURE2D(_Flux,sampler_Flux,q*.55+g.rb*.055);
    float3 haze=float3(.009,.019,.039)*(.64+.45*w.r+.27*g.b);
    float3 c=float3(.0017,.0028,.007)+haze*exp(-r*r*4.8);
    c+=float3(.006,.014,.023)*exp(-dot(p+float2(.27,.56),p+float2(.27,.56))*5)*(w.b+.31*g.r);
    c+=float3(.007,.002,.004)*smoothstep(.1,.63,p.y);
    return float4(c,1);
}
ENDHLSL
}
}
}
