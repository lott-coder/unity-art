Shader "Backbeat/Spot Ink Echo"
{
    Properties
    {
        [PerRendererData] _MainTex ("Apai original sprite", 2D) = "white" {}
        _Color ("Tint", Color) = (1,1,1,1)
        _Ink ("Key line", Color) = (.018,.054,.132,1)
        _Cool ("Shadow plate", Color) = (.025,.224,.390,1)
        _Pool ("Midtone plate", Color) = (.02,.61,.727,1)
        _Acid ("Cyan plate", Color) = (.045,.972,.989,1)
        _Paper ("Paper", Color) = (.816,1,1,1)
        _Rim ("Edge width (source px)", Range(0,3)) = 1.9
        [HideInInspector] _RendererColor ("RendererColor", Color) = (1,1,1,1)
        [HideInInspector] _Flip ("Flip", Vector) = (1,1,1,1)
        [PerRendererData] _AlphaTex ("External Alpha", 2D) = "white" {}
        [PerRendererData] _EnableExternalAlpha ("Enable External Alpha", Float) = 0
    }
    SubShader
    {
        Tags {"Queue"="Transparent" "IgnoreProjector"="True" "RenderType"="Transparent" "PreviewType"="Plane" "CanUseSpriteAtlas"="True"}
        Cull Off Lighting Off ZWrite Off
        Blend One OneMinusSrcAlpha
        Pass
        {
            CGPROGRAM
            #pragma vertex SpriteVert
            #pragma fragment SpotInk
            #pragma target 3.0
            #pragma multi_compile_instancing
            #include "UnitySprites.cginc"
            float4 _MainTex_TexelSize;
            half4 _Ink, _Cool, _Pool, _Acid, _Paper;
            half _Rim;
            half4 SpotInk(v2f i) : SV_Target
            {
                float2 uv = i.texcoord;
                half4 sampleInk = SampleSpriteTexture(uv);
                half l = dot(sampleInk.rgb, half3(0.27,0.6,0.13));
                half3 rgb = lerp(_Ink.rgb,_Cool.rgb,smoothstep(0.084,0.21,l));
                rgb = lerp(rgb,_Pool.rgb,smoothstep(0.25,0.53,l));
                rgb = lerp(rgb,_Acid.rgb,smoothstep(0.56,0.77,l));
                rgb = lerp(rgb,_Paper.rgb,smoothstep(0.87,0.98,l));
                float2 d = _Rim * _MainTex_TexelSize.xy;
                half rim = max(max(tex2D(_MainTex,uv+float2(d.x,0)).a,tex2D(_MainTex,uv-float2(d.x,0)).a),
                               max(tex2D(_MainTex,uv+float2(0,d.y)).a,tex2D(_MainTex,uv-float2(0,d.y)).a));
                half a = max(rim, sampleInk.a);
                half3 plate = rgb*sampleInk.a + _Acid.rgb*(a-sampleInk.a);
                return half4(plate*i.color.rgb,a)*i.color.a;
            }
            ENDCG
        }
    }
}
