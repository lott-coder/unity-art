Shader "Tide/Environment/Wet Tiles"
{
    Properties
    {
        _TileLight ("Wet tile tint (x2)", Color) = (0.833,0.725,0.636,1)
        _Ink ("Reflected shadow tint", Color) = (0.045,0.047,0.118,1)
        _Opacity ("Shadow weight", Range(0,1)) = 0.80
    }
    SubShader
    {
        // Include the walkway in the built-in forward shadow receiver pass.
        // The under-water mirrored architecture is already rendered. Keep its depth.
        Tags { "Queue"="Geometry+499" "RenderType"="Opaque" "IgnoreProjector"="True" }
        Pass
        {
            Name "Wet paving"
            Tags { "LightMode"="ForwardBase" }
            Blend One OneMinusSrcAlpha
            ZWrite Off
            ColorMask RGB
            Cull Off
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile_fwdbase nolightmap nodirlightmap nodynlightmap novertexlight
            #include "UnityCG.cginc"
            #include "AutoLight.cginc"
            fixed4 _TileLight, _Ink;
            half _Opacity;
            struct v2f
            {
                float4 pos : SV_POSITION;
                fixed4 tile : COLOR0;
                SHADOW_COORDS(0)
            };
            v2f vert(appdata_full v)
            {
                v2f o;
                o.pos = UnityObjectToClipPos(v.vertex);
                o.tile = v.color * _TileLight;
                o.tile.rgb *= 2.0h;
                TRANSFER_SHADOW(o);
                return o;
            }
            fixed4 frag(v2f i) : SV_Target
            {
                half shade = saturate((1 - SHADOW_ATTENUATION(i)) * _Opacity);
                // Combine the tinted tile and the cast shadow in premultiplied form.
                // No shadow means the full original vertex transparency is retained.
                half remaining = i.tile.a * (1 - shade);
                half a = remaining + shade;
                return fixed4((i.tile.rgb * remaining + _Ink.rgb * shade), a);
            }
            ENDCG
        }
        UsePass "Legacy Shaders/VertexLit/SHADOWCASTER"
    }
}
