Shader "OpenCity/Yunagi Evening"
{
    Properties
    {
        _MainTex ("Shop print / sky", 2D) = "white" {}
        _Pavers ("Paving", 2D) = "white" {}
        [NoScaleOffset] _SunDepth ("Baked sunset depth RG", 2D) = "white" {}
        _Sky ("Panorama", Float) = 0
        _Shade ("Static shade", Range(0,1)) = 1
        _Haze ("Aerial perspective", Range(0,0.03)) = 0.0087
    }
    SubShader
    {
        Tags { "RenderType"="Opaque" "Queue"="Geometry" }
        Pass
        {
            Tags { "LightMode"="ForwardBase" }
            Cull Off
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile_fwdbase nolightmap nodirlightmap nodynlightmap novertexlight
            #include "UnityCG.cginc"
            #include "AutoLight.cginc"
            sampler2D _MainTex, _Pavers, _SunDepth;
            half _Sky, _Shade, _Haze;
            struct InputData
            {
                float4 vertex : POSITION;
                float3 normal : NORMAL;
                float2 uv : TEXCOORD0;
                half4 color : COLOR;
            };
            struct VOut
            {
                float4 pos : SV_POSITION;
                float3 world : TEXCOORD0;
                float3 normal : TEXCOORD1;
                float2 uv : TEXCOORD2;
                half4 color : COLOR;
                SHADOW_COORDS(3)
            };
            VOut vert(InputData v)
            {
                VOut o;
                o.pos=UnityObjectToClipPos(v.vertex);
                o.world=mul(unity_ObjectToWorld,v.vertex).xyz;
                o.normal=UnityObjectToWorldNormal(v.normal);
                o.color=v.color;
                o.uv=v.uv;
                TRANSFER_SHADOW(o)
                return o;
            }
            float sunset(float2 uv, float depth)
            {
                float2 rg=tex2Dlod(_SunDepth,float4(uv,0,0)).rg;
                return step(depth,dot(rg,float2(65280.0,255.0)/65535.0));
            }
            half4 frag(VOut i) : SV_Target
            {
                half3 atlas=tex2D(_MainTex,i.uv).rgb;
                if(_Sky>0.5) return half4(atlas,1);
                float3 ray=i.world-_WorldSpaceCameraPos;
                float distanceToEye=length(ray);
                float3 sun=normalize(float3(-.775,.38,-.54));
                float glint=saturate(dot(normalize(ray),sun));
                half3 mist=lerp(half3(.98,.69,.63),half3(1,.86,.57),pow(glint,5));
                half3 N=normalize(i.normal);
                float nl=dot(N,sun);
                // Orthographic projection used by the static light bake.
                float4 wp=float4(i.world+N*.037,1);
                float3 q=float3(dot(wp,float4(.00968957,0,-.01390633,.27812658)),
                    dot(wp,float4(.00680495,.02061645,.00474151,-.21852892)),
                    dot(wp,float4(.00650586,-.00318997,.00453312,-.07152253)))*.5+.5;
                float2 uv=q.xy;
                float dz=q.z-.00021;
                float2 du=float2(.000115,.000115);
                half visibility=.25*(sunset(uv+du,dz)+sunset(uv-du,dz)+
                    sunset(uv+du*float2(-1,1),dz)+sunset(uv+du*float2(1,-1),dz));
                if (any(abs(uv-.5)>.499)) visibility=1;
                half live=SHADOW_ATTENUATION(i);
                half lit=step(.04,nl)*lerp(1,visibility,_Shade);
                half3 paint=lerp(atlas,tex2D(_Pavers,i.uv).rgb,step(1.5,i.uv.x))*i.color.rgb;
                half3 c=paint*(half3(.46,.51,.70)+.093*N.y)+half3(.064,.043,.096);
                c=lerp(c,paint*half3(1.15,.96,.74)*(.89+.23*nl)+half3(.075,.032,.026),lit);
                c*=lerp(.74,1,live);
                c=lerp(c,paint*1.075,i.color.a);
                c=lerp(c,mist,1-exp(-_Haze*max(0,distanceToEye-8)));
                c+=half3(.31,.139,.056)*pow(glint,14)+half3(.34,.25,.11)*pow(glint,86);
                return half4(c,1);
            }
            ENDCG
        }
        UsePass "Legacy Shaders/VertexLit/SHADOWCASTER"
    }
    Fallback Off
}
