Shader "Cinder/Kindle" {
Properties {
    _Flux ("Curl field (linear, repeat)",2D)="gray"{}
    _Power ("Radiance",Range(0,3))=1
    _Plume ("Flame height",Range(.5,1.25))=1
    _Rate ("Flow",Range(.2,2))=1
    _Clock ("Preview time (-1 auto)", Float)=-1
}
SubShader {
Tags {"Queue"="Transparent+6" "RenderType"="Transparent" }
Pass {
ZWrite Off Cull Back ZTest LEqual Blend One One
HLSLPROGRAM
#pragma target 3.5
#pragma vertex vert
#pragma fragment frag
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
TEXTURE2D(_Flux); SAMPLER(sampler_Flux);
float _Clock,_Power,_Plume,_Rate;
struct V {float4 p:SV_POSITION;float3 q:TEXCOORD0;};
V vert(float3 p:POSITION){V o;o.p=TransformObjectToHClip(p);o.q=p;return o;}
float4 flux(float2 p){return SAMPLE_TEXTURE2D_LOD(_Flux,sampler_Flux,p,0);}
float4 frag(V i):SV_Target{
    float t=(_Clock<0?_Time.y:_Clock)*_Rate;
    float3 d=normalize(i.q-TransformWorldToObject(GetCameraPositionWS()));
    float3 hit=(float3(0,.76,0)+sign(d)*float3(.38,.70,.38)-i.q)/(d+1e-7);
    float span=min(min(hit.x,hit.y),hit.z);
    // H is the local direction of rising gas, D measures thickness through it.
    float3 up=normalize(mul((float3x3)unity_WorldToObject,float3(0,1,0)));
    float2 H=normalize(up.xz+float2(-.09,.055));
    float2 D=float2(-H.y,H.x);
    float slope=clamp(up.y*.66+.29,-.34,.91);
    float3 col=0;
    float stepLen=span/56;
    float jitter=frac(52.982*frac(dot(floor(i.p.xy),float2(.06711056,.00583715))));
    float3 p=i.q+d*stepLen*(.18+jitter*.64);
    [loop] for(int k=0;k<56;k++,p+=d*stepLen){
        float h=dot(H,p.xz);
        float z=dot(D,p.xz);
        // Account for the faceted blade inside the closed proxy.
        float steel=lerp(.046,.031,saturate((p.y-.17)/.84))*saturate((1.16-p.y)*11);
        if(abs(p.x)<steel && abs(p.z)<.0115*saturate((1-abs(p.x)/max(steel,.0001))*2.8) && p.y<1.16)break;
        if(h>.364||h<-.126||abs(z)>.153)continue;
        float a=p.y-h*slope;
        float2 uv=float2(a*1.14+z*.32-t*.11,h*1.03-t*.73);
        float4 n=flux(uv);
        float2 w=uv+float2(n.b-.5,n.a-.5)*.093;
        float4 b=flux(w*1.87+float2(.07*t,-.32*t));
        float shred=flux(w*3.48+float2(.43,-.4*t)).r;
        float v=n.r*.49+b.g*.35+shred*.16;
        float bend=(n.g-.5)*(.035+max(0,h)*.22);
        float end=smoothstep(.125,.275,a+.042*(v-.5))*(1-smoothstep(1.062,1.199,a-.078*(v-.5)));
        float reach=(.053+.192*saturate((v-.29)*2.6))*_Plume;
        float side=abs(z+bend)/(.044+.024*n.a);
        float q=max(h,0)/reach+max(-h,0)/.067;
        float heat=1.16-length(float2(q,side))+1.37*(v-.5)-1.47*(1-end);
        float inner=smoothstep(.54,1.2,heat);
        float band=smoothstep(.24,.39,heat);
        float density=smoothstep(.03,.16,heat)*(.18+band*.55+inner*.66)*smoothstep(0,.065,.364-h);
        float3 fire=float3(1,.015,.002)*.84;
        fire+=float3(1.95,.25,.006)*band+float3(1.07,1.76,.19)*inner*inner;
        float keep=1-.982*(1-smoothstep(.015,.035,abs(p.x)))*(1-smoothstep(.023,.052,abs(p.z)));
        col+=fire*(stepLen*14.5)*density*keep;
    }
    return float4(col*_Power,0);
}
ENDHLSL
}
}
}
