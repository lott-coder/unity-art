Shader "Cinder/Wake" {
Properties {
    _Flux ("Curl field",2D)="gray"{}
    _Frame ("Animated pose (60 Hz)",Float)=0
    _Gain ("Light",Range(0,3))=1
    _Start ("First pose",Float)=36
    _End ("Release",Float)=52
    _Width ("Width factor",Range(.25,1))=1
}
SubShader {
Tags { "RenderType"="Transparent" "Queue"="Transparent+1" }
Pass {
Cull Off ZWrite Off ZTest LEqual Blend One One
HLSLPROGRAM
#pragma vertex vert
#pragma fragment frag
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
TEXTURE2D(_Flux); SAMPLER(sampler_Flux);
float _Frame,_Gain,_Start,_End,_Width;
struct V {float4 p:SV_POSITION;float2 uv:TEXCOORD0;};
V vert(float3 p:POSITION,float2 uv:TEXCOORD0){V o;o.p=TransformObjectToHClip(p);o.uv=uv;return o;}
float4 noiseTap(float2 p){return SAMPLE_TEXTURE2D(_Flux,sampler_Flux,p);}
float thread(float d,float width){return 1-smoothstep(0,width+fwidth(d)*.52,abs(d));}
float4 frag(V i):SV_Target{
    // UV.x is delay in frames. Reject samples from windup or recovery even on a seek.
    float stamp=_Frame-i.uv.x;
    clip(min(stamp-_Start,_End-stamp));
    float a=i.uv.x/9;
    float v=(1-i.uv.y)/_Width;
    float t=(_Frame-_Start)/60;
    float2 p=float2(a*.29+t*.82,v*.96+a*a*.13);
    float4 curl=noiseTap(p*.78+float2(.26,-.08*t));
    float4 n=noiseTap(p*float2(1,1.9)+.042*(curl.rg-.5));
    float4 streak=noiseTap(p*float2(1.12,6.7)+float2(.00,.043)*(n.g-.5));
    float4 dust=noiseTap(p*float2(2.45,13.8)+float2(.05,.05)*(n.rb-.5));
    float f=curl.g*.22+n.g*.34+streak.r*.32+dust.a*.12;
    float feather=smoothstep(0,.14,(1-a)*.96+(f-.5)*1.14-v*.64);
    float dissolve=smoothstep(.02,.32,1-a+(f-.5)*.66);
    float mantle=(.09+f*f*1.1)*feather*(1-smoothstep(.1,1,v));
    float base=pow(saturate(1-v),2.2)*(1-a);
    float ridge=v-.012-.05*a*a-.012*(n.g-.5);
    float lip=thread(ridge,.014)*(1-a*.72);
    float strand=thread(ridge-.034-a*(.011+.046*curl.a),.008)*smoothstep(.12,.46,n.r);
    strand+=thread(ridge-.108-a*.097+.014*n.a,.005)*smoothstep(.22,.57,streak.g);
    strand+=thread(ridge-.19-a*.135+.024*n.a,.004)*smoothstep(.41,.64,n.b);
    float licks=smoothstep(.52,.802,f+.12*(1-v))*feather;
    float3 c=float3(.84,.049,.009)*mantle+float3(.65,.119,.016)*base;
    c+=float3(1.7,.385,.021)*(licks*licks+strand*.85);
    c+=float3(5.7,2.65,.39)*lip;
    c+=float3(1.9,.44,.028)*thread(ridge,.067)*base;
    float ends=smoothstep(0,1.55,stamp-_Start)*smoothstep(0,1.25,_End-stamp);
    float fade=dissolve*pow(saturate(1-a),.73)*ends*(1-smoothstep(.78,1,v));
    return float4(c*fade*_Gain,0);
}
ENDHLSL
}
}
}

