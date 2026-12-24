Shader "OpenCity/Lower Road Mist"
{
    Properties { _Tint ("Interior haze", Color)=(.031,.045,.094,.52) }
    SubShader
    {
        Tags { "Queue"="Transparent-10" "RenderType"="Transparent" }
        Pass
        {
            Cull Back ZWrite Off Blend SrcAlpha OneMinusSrcAlpha
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            half4 _Tint;
            float4 vert(float4 vertex:POSITION):SV_POSITION {return UnityObjectToClipPos(vertex);}
            half4 frag():SV_Target {return _Tint;}
            ENDCG
        }
    }
}
