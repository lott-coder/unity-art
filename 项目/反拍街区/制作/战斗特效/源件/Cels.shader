Shader "Backbeat/Printed Cels"
{
    Properties
    {
        [PerRendererData] _MainTex ("Printed Sheet", 2D) = "white" {}
        _Color ("Tint", Color) = (1,1,1,1)
        _CelX ("Offset X", Float) = 0
        _CelY ("Offset Y", Float) = 0
        _Exposure ("Opacity", Range(0,1)) = 1
        [HideInInspector] _RendererColor ("RendererColor", Color) = (1,1,1,1)
        [HideInInspector] _Flip ("Flip", Vector) = (1,1,1,1)
        [PerRendererData] _AlphaTex ("External Alpha", 2D) = "white" {}
        [PerRendererData] _EnableExternalAlpha ("Enable External Alpha", Float) = 0
    }
    SubShader
    {
        Tags {"Queue"="Transparent" "IgnoreProjector"="True" "RenderType"="Transparent" "PreviewType"="Plane" "CanUseSpriteAtlas"="False"}
        Cull Off Lighting Off ZWrite Off
        Blend One OneMinusSrcAlpha
        Pass
        {
            CGPROGRAM
            #pragma vertex PrintedVert
            #pragma fragment SpriteFrag
            #pragma multi_compile_instancing
            #include "UnitySprites.cginc"
            float _CelX, _CelY, _Exposure;
            v2f PrintedVert(appdata_t v)
            {
                v2f o = SpriteVert(v);
                o.texcoord += float2(_CelX,_CelY);
                o.color.a *= _Exposure;
                return o;
            }
            ENDCG
        }
    }
}
