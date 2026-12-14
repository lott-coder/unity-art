Shader "Star/Crest" {
Properties {
    _Flow ("Noise RG", 2D) = "gray" {}
    _T ("Seconds from touch", Float) = .1
    _Warp ("UV warp", Range(0,1)) = 1
    _Pan ("Noise motion", Range(0,1)) = 1
    _Break ("Erosion", Range(0,1)) = 1
}
SubShader {
Tags { "RenderPipeline"="UniversalPipeline" "Queue"="Transparent+2" "RenderType"="Transparent" }
Pass {
ZWrite Off Cull Off Blend One One
HLSLPROGRAM
#pragma vertex vert
#pragma fragment frag
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
TEXTURE2D(_Flow); SAMPLER(sampler_Flow);
CBUFFER_START(UnityPerMaterial)
float _T,_Warp,_Pan,_Break;
CBUFFER_END
struct Attr { float3 pos: POSITION; float2 uv:TEXCOORD0; };
struct Var { float4 pos:SV_POSITION; float2 uv:TEXCOORD0; };
Var vert(Attr a) { Var o; o.pos=TransformObjectToHClip(a.pos); o.uv=a.uv; return o; }
float stroke(float d,float w) { return 1-smoothstep(0,w,abs(d)); }
float3 curl(float2 xy, float t, float seed, float scale, float wide) {
    float life=saturate((t+.038)/.55);
    float travel=1-pow(1-life,3.3);
    float2 p=xy/scale;
    p.y*=1.72;
    float r=length(p);
    float a=atan2(p.y,p.x)/6.2831853;
    float lead=.07+travel*.62+seed;
    float u=frac(lead-a);
    float len=.035+travel*.51;
    float h=u/len;
    float env=smoothstep(0,.18,h)*(1-smoothstep(.61,1,h));
    float mid=.17+.73*travel-.44*u+.048*sin(18*u+travel*5);
    float2 st=float2(u*2.4-t*_Pan*1.72+seed,r*2.8);
    float2 n=SAMPLE_TEXTURE2D(_Flow,sampler_Flow,st).rg-.5;
    float2 fine=SAMPLE_TEXTURE2D(_Flow,sampler_Flow,st*float2(2,2.9)-t*_Pan*.7).rg-.5;
    float drift=_Warp*((n.r+.46*fine.g)*.18*env+(n.g-.3)*.032);
    float d=r-mid+drift;
    float k=(.029+.13*env)*wide;
    float body=stroke(d+.45*k,.92*k)*env;
    float thin=stroke(d-.014,.012+.009*env)*env;
    float edge=stroke(d+.12*k,.018+.035*env)*env;
    float fringe=stroke(d+.20+.095*n.r+.04*sin(31*u),.006+.006*env)*env;
    float gold=stroke(r-mid-.052-.033*sin(13*u+seed*6)-.05*drift,.005+.003*env)*env;
    float foam=.58+.53*body+.66*n.g+.31*fine.r;
    float threshold=lerp(-.25,life*1.24,_Break);
    float keep=smoothstep(threshold,threshold+.11,foam);
    float3 col=float3(.012,.39,.63)*body*(.83+1.33*n.r);
    col+=float3(.05,1.55,1.33)*edge+float3(.97,2.9,2.6)*thin;
    col+=float3(.025,.65,1.2)*fringe+float3(2.9,1.17,.19)*gold;
    col+=float3(.02,.15,.18)*stroke(d,.33)*env;
    return col*keep*smoothstep(0,.09,life)*(1-smoothstep(.64,1,life));
}
half4 frag(Var i):SV_Target {
    float2 p=(i.uv-.5)*2;
    p=mul(float2x2(.96,.28,-.28,.96),p);
    float t=_T;
    float3 c=curl(p,t,0,.96,1.0)+curl(-p,t-.037,.037,.86,.76);
    float q=saturate(t/.21);
    float bead=exp(-length(p*float2(.84,1.15))*16);
    float flash=stroke(p.y-.014*p.x,.007)*(1-smoothstep(0,.8,abs(p.x)));
    c+=(bead*float3(5.2,1.9,.3)+flash*float3(2.3,.87,.16))*smoothstep(-.05,.008,t)*(1-smoothstep(0,1,q));
    return half4(c,0);
}
ENDHLSL
}
}
}