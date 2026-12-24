Shader "OpenCity/Opaline"
{
    Properties
    {
        [NoScaleOffset] _MainTex ("Lamp halo", 2D) = "black" {}
        _Gain ("Strength", Range(0,1.5)) = .83
    }
    SubShader
    {
        Tags { "Queue"="Transparent" "RenderType"="Transparent" "DisableBatching"="True" }
        Pass
        {
            Cull Off ZWrite Off Blend One One
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex;
            float4 _StationTime;
            half _Gain;
            struct InputData { float4 vertex:POSITION; float2 uv:TEXCOORD0; half4 paint:COLOR; };
            struct OutputData { float4 pos:SV_POSITION; float2 uv:TEXCOORD0; half3 light:COLOR; };
            OutputData vert(InputData v)
            {
                OutputData o;
                float2 offset=(v.uv-.5)*4*v.paint.a;
                float3 pivot=UnityObjectToViewPos(v.vertex.xyz-float3(offset,0));
                o.light=v.paint.rgb*smoothstep(.55,3,-pivot.z)*_StationTime.y*_Gain;
                pivot.xy+=offset;
                pivot.z+=.22;
                o.pos=mul(UNITY_MATRIX_P,float4(pivot,1));
                o.uv=v.uv;
                return o;
            }
            half4 frag(OutputData i):SV_Target { return half4(i.light*tex2D(_MainTex,i.uv).r,0); }
            ENDCG
        }
    }
}
