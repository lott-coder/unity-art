Shader "RiverArt/Canal"
{
    Properties
    {
        _MainTex ("Morning", 2D) = "white" {}
        _DuskMap ("Moonlight", 2D) = "white" {}
        _Flow ("Ripple field", 2D) = "gray" {}
        _Dusk ("Day to night", Range(0,1)) = 1
        _Wreck ("Wreck visible", Range(0,1)) = 0
        _Still ("Calm", Range(0,1)) = 0
        _Phase ("Phase", Float) = 0
    }
    SubShader
    {
        Tags { "RenderType"="Opaque" }
        Pass
        {
            Cull Off
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex, _DuskMap, _Flow;
            float _Dusk,_Still,_Phase,_Wreck;
            struct flowVertex { float4 vertex:SV_POSITION; float2 uv:TEXCOORD0; };
            flowVertex vert(appdata_base v) {
                flowVertex o;
                o.vertex=UnityObjectToClipPos(v.vertex);
                o.uv=(v.vertex.xz+float2(42,58))/84;
                return o;
            }
            half4 frag(flowVertex i):SV_Target {
                float t=frac((_Time.y*(1-_Still)+_Phase)/16);
                float4 a=tex2D(_Flow,i.uv*4+float2(t,-t));
                float4 b=tex2D(_Flow,i.uv*3+float2(-t,2*t));
                float2 q=i.uv+(a.rg+b.gb-1)*float2(.0024,.003);
                float3 c=lerp(tex2D(_MainTex,q).rgb,tex2D(_DuskMap,q).rgb,_Dusk);
                // Unbroken water from the open reach for the town-only view.
                if (i.uv.y < .468 && _Wreck < 1) {
                    float2 reach=float2(q.x,.071+q.y*.239);
                    float3 plain=lerp(tex2D(_MainTex,reach).rgb,tex2D(_DuskMap,reach).rgb,_Dusk);
                    c=lerp(plain,c,max(_Wreck,smoothstep(.453,.468,i.uv.y)));
                }
                c+=(a.a*.54+b.a*.25)*float3(.34,.56,.61);
                return half4(c,1);
            }
            ENDCG
        }
    }
}
