Shader "RiverArt/FerryLight"
{
    Properties
    {
        _MainTex ("Pigment", 2D) = "white" {}
        _Dusk ("Day to night", Range(0,1)) = 1
        _Grain ("Coverage pattern", 2D) = "gray" {}
        _Feet ("Actor foot XYZ and clearance switch", Vector) = (0,0,0,0)
        _Coverage ("Opacity", Range(0,1)) = 1
        [HideInInspector] _Dest ("Destination", Float) = 0
        [HideInInspector] _Write ("Depth", Float) = 1
        [HideInInspector] _Scatter ("Lantern halo", Float) = 0
    }
    SubShader
    {
        Tags { "Queue"="AlphaTest" "RenderType"="TransparentCutout" }
        Pass
        {
            Cull Off
            Blend One [_Dest]
            ZWrite [_Write]
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex, _Grain;
            float _Dusk, _Coverage, _Scatter; float4 _Feet;
            struct paint { float4 vertex:POSITION; float2 uv:TEXCOORD0; float3 day:TEXCOORD1; float3 night:TEXCOORD2; };
            struct wash { float4 vertex:SV_POSITION; float2 uv:TEXCOORD0; half3 tint:COLOR0; float3 offset:TEXCOORD1; };
            wash vert(paint v) {
                wash o;
                o.vertex=UnityObjectToClipPos(v.vertex);
                o.uv=v.uv;
                o.offset=mul((float3x3)UNITY_MATRIX_V,mul(unity_ObjectToWorld,v.vertex).xyz-_Feet.xyz);
                o.tint=lerp(v.day,v.night,_Dusk);
                return o;
            }
            half4 frag(wash i):SV_Target {
                half4 c=tex2D(_MainTex,i.uv);
                if (_Scatter<.5) {
                    clip(c.a-.5);
                    half coverage=_Coverage;
                    if(_Feet.w>.5 && i.offset.z>.13) {
                        half2 q=(i.offset.xy-half2(0,.96))*half2(.97,.62);
                        coverage*=lerp(.22,1,smoothstep(.54,1.08,dot(q,q)));
                    }
                    if(coverage<1) clip(coverage-tex2D(_Grain,i.vertex.xy/256).g);
                    return half4(c.rgb*i.tint,1);
                }
                return half4(c.rgb*i.tint*c.a,1);
            }
            ENDCG
        }
    }
}
