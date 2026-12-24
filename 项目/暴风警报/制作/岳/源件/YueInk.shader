Shader "StormSignal/Yue/CarbonInk"
{
    Properties
    {
        _Width("Ink width",Range(0,0.005))=0.00225
        _Ink("Ink",Color)=(.062,.037,.10,1)
        _Sun("Key direction",Vector)=(-.26,.75,-.52,0)
    }
    SubShader
    {
        Tags { "RenderType"="Opaque" "Queue"="Geometry" }
        Pass
        {
            Name "Colour"
            Cull Off
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            struct V {float4 pos:POSITION; float3 n:NORMAL; float4 c:COLOR;};
            struct F {float4 pos:SV_POSITION; float3 n:TEXCOORD0; float4 c:COLOR;};
            float4 _Sun;
            F vert(V v)
            {
                F o;
                o.pos=UnityObjectToClipPos(v.pos);
                o.n=UnityObjectToWorldNormal(v.n);
                o.c=v.c;
                return o;
            }
            fixed4 frag(F i) : SV_Target
            {
                float3 n=normalize(i.n);
                float d=dot(n,normalize(_Sun.xyz));
                float kind=i.c.a;
                float3 c=i.c.rgb;
                float3 tone=d>.14 ? 1 : d>-.43 ? float3(.67,.56,.65) : float3(.39,.32,.49);
                if (kind>.5 && kind<.7)
                    tone=d>-.12 ? 1 : d>-.66 ? float3(.81,.64,.65) : float3(.54,.36,.43);
                float3 rgb=c*tone;
                if(kind>.73 && kind<.9 && d>.73)
                    rgb=lerp(rgb,float3(1,.96,.8),.63);
                if(kind>.92 || kind<.1) rgb=c;
                return fixed4(rgb,1);
            }
            ENDCG
        }
        Pass
        {
            Name "Ink"
            Cull Off
            Offset 1, 1
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            struct V {float4 pos:POSITION; float3 n:NORMAL; float4 c:COLOR;};
            fixed4 _Ink;
            float _Width;
            struct Line { float4 pos:SV_POSITION;float facing:TEXCOORD0; };
            Line vert(V v)
            {
                float width=min(_Width,unity_OrthoParams.y*.0027)*step(.12,v.c.a);
                Line o;
                float3 n=UnityObjectToWorldNormal(v.n);
                o.facing=mul((float3x3)UNITY_MATRIX_V,n).z;
                o.pos=UnityObjectToClipPos(v.pos.xyz+normalize(v.n)*width);
                return o;
            }
            fixed4 frag(Line i) : SV_Target {clip(-i.facing);return _Ink;}
            ENDCG
        }
    }
}
