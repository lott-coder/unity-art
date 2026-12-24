Shader "Cinder/Alloy" {
Properties { _Heat ("Blade heat",Range(0,1))=1 }
SubShader { Tags { "RenderType"="Opaque" }
Pass {
Cull Off
HLSLPROGRAM
#pragma vertex vert
#pragma fragment frag
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
float _Heat;
struct Input {float3 p:POSITION; float3 n:NORMAL; float2 uv:TEXCOORD0;};
struct V {float4 p:SV_POSITION;float3 world:TEXCOORD0;float3 n:TEXCOORD1;float3 local:TEXCOORD2;float id:TEXCOORD3;};
V vert(Input v){ V o; o.p=TransformObjectToHClip(v.p);o.world=TransformObjectToWorld(v.p);o.n=TransformObjectToWorldNormal(v.n);o.local=v.p;o.id=v.uv.x;return o; }
float4 frag(V i):SV_Target{
    float3 eye=normalize(GetCameraPositionWS()-i.world);
    float3 n=normalize(i.n); n*=dot(n,eye)<0?-1:1;
    float3 r=reflect(-eye,n);
    float3 l=normalize(float3(-.55,.8,.3));
    float t=saturate(dot(n,l)*.55+.5);
    float sky=smoothstep(-.09,.07,r.y);
    float strip=pow(saturate(1-abs(dot(r,normalize(float3(.22,.25,-1.0)))-.17)),11);
    float b=.15+.65*t+.6*sky+1.55*strip+pow(saturate(1-abs(r.y-.27)),48)*3;
    float f=pow(1-saturate(dot(n,eye)),3);
    float y=i.local.y;
    float3 cold=float3(.31,.57,.88);
    float3 gold=float3(.92,.466,.132);
    float3 c=float3(.022,.036,.063)*b;
    float3 light=float3(1,.23,.018);
    float etch=.035*sin(i.local.y*385+i.local.x*91);
    if(i.id<.5) c=float3(.095,.137,.215)*(b+etch)+cold*f*.35+_Heat*light*.22;
    else if(i.id<1.5) c=cold*(b*.5+f)+_Heat*float3(3.8,1.05,.056);
    else if(i.id<2.5) c=gold*(b*.82+.05)+float3(.52,.38,.21)*strip;
    else if(i.id<3.5) c+=cold*f*.2;
    else if(i.id<4.5) c=float3(.011,.012,.017)*b;
    else if(i.id<5.5) c=gold*.6+float3(3.7,.39,.026)*_Heat;
    else if(i.id<6.5) c=float3(1.65,.068,.006)*(.33+b*.57+strip);
    else if(i.id<7.5) c=gold*(b*.38+.06);
    else c=float3(.049,.033,.038)*(.35+b*.5)+cold*f*.11;
    c+=light*(.65+.4*t)*_Heat*exp(-abs(y-.155)*17.0);
    return float4(c,1);
}
ENDHLSL
}
}
}
