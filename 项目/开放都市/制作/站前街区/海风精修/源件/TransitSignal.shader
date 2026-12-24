Shader "OpenCity/Traffic Lens"
{
    Properties { _Signal ("Red 0   Green 1   Amber 2", Float) = 0 }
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
            float _Signal;
            struct appdata { float4 vertex:POSITION; float4 color:COLOR; };
            struct v2f { float4 pos:SV_POSITION; half3 color:COLOR; };
            v2f vert(appdata v)
            {
                v2f o;
                o.pos=UnityObjectToClipPos(v.vertex);
                float k=round(v.color.a*2.);
                half3 on=k<.5 ? half3(1,.138,.057) : k<1.5 ? half3(.08,1,.655) : half3(1,.682,.042);
                o.color=abs(_Signal-k)<.4 ? on : half3(.062,.087,.133)+on*.034;
                return o;
            }
            half4 frag(v2f i):SV_Target { return half4(i.color,1); }
            ENDCG
        }
    }
}
