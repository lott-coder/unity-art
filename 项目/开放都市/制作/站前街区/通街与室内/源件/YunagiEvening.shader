Shader "OpenCity/Yunagi Evening"
{
    Properties
    {
        _MainTex ("Shop print / sky", 2D) = "white" {}
        _Pavers ("Paving", 2D) = "white" {}
        [NoScaleOffset] _SunDepth ("Baked sunset depth RG", 2D) = "white" {}
        [NoScaleOffset] _Pools ("Irradiance", 2D) = "black" {}
        [NoScaleOffset] _Profile ("Sun and moon", 2D) = "black" {}
        _House ("Sheltered", Float) = 0
        [NoScaleOffset] _Letters ("Station and trade signs", 2D) = "white" {}
        [NoScaleOffset] _InteriorField ("Indoor radiance", 2D) = "black" {}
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
            sampler2D _MainTex, _Pavers, _SunDepth, _Pools, _Profile;
            float4 _StationTime, _StationWeights, _StationSun;
            half _Sky, _Shade, _Haze, _House;
            sampler2D _InteriorField, _Letters;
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
                float4 w=_StationTime.w>.5 ? _StationWeights : float4(.25926,.74074,0,0);
                float lamps=_StationTime.w>.5 ? _StationTime.y : 0;
                float day=_StationTime.w>.5 ? _StationTime.z : 1;
                float3 sun=_StationTime.w>.5 ? _StationSun.xyz : normalize(float3(.654,.603,.226));
                float3 ray=i.world-_WorldSpaceCameraPos;
                float distanceToEye=length(ray);
                float cosSun=clamp(dot(normalize(ray),sun),-1.,1.);
                float glint=saturate(cosSun);
                half4 solar=tex2Dlod(_Profile,float4(saturate(acos(cosSun)),.5,0,0));
                if(_Sky>.5)
                {
                    float2 st=clamp(i.uv,.001,.999)*.5;
                    half3 c=tex2D(_MainTex,st+float2(0,.5)).rgb*w.x
                          +tex2D(_MainTex,st+float2(.5,.5)).rgb*w.y
                          +tex2D(_MainTex,st).rgb*w.z
                          +tex2D(_MainTex,st+float2(.5,0)).rgb*w.w;
                    c+=solar.r*(half3(.73,.4,.024)*w.z+half3(.36,.21,.09)*w.x+half3(.11,.14,.15)*w.y+half3(.04,.065,.11)*w.w);
                    c+=solar.g*(half3(.77,.58,.42)*(w.x+w.z)+half3(.43,.5,.59)*w.y+half3(.12,.13,.21)*w.w);
                    c=lerp(c,half3(1,1,.905),solar.b*(1-w.w));
                    c=lerp(c,half3(.87,.92,1),solar.a*w.w);
                    return half4(c,1);
                }
                half3 mist=w.x*half3(.97,.79,.76)+w.y*half3(.69,.853,1)+w.z*half3(.98,.69,.63)+w.w*half3(.112,.153,.311);
                mist=lerp(mist,half3(1,.86,.57),pow(glint,5)*w.z);
                float3 N=normalize(i.normal);
                float nl=dot(N,sun);
                float live=SHADOW_ATTENUATION(i);
                float visible=saturate(1.-(1.-live)*1.45);
                // Preserve the rail silhouette at sunset. Blend out the stored edges as the source turns.
                float3 sunsetDir=normalize(float3(-.775,.38,-.54));
                float fixedWeight=smoothstep(.998,1,dot(sun,sunsetDir))*w.z;
                if (fixedWeight>.001)
                {
                    float4 wp=float4(i.world+N*.037,1);
                    float3 q=float3(dot(wp,float4(.00968957,0,-.01390633,.27812658)),
                       dot(wp,float4(.00680495,.02061645,.00474151,-.21852892)),
                       dot(wp,float4(.00650586,-.00318997,.00453312,-.07152253)))*.5+.5;
                    float2 uv=q.xy;
                    float dz=q.z-.00021;
                    float2 du=float2(.000115,.000115);
                    half baked=.25*(sunset(uv+du,dz)+sunset(uv-du,dz)+sunset(uv+du*float2(-1,1),dz)+sunset(uv+du*float2(1,-1),dz));
                    if (all(abs(uv-.5)<.499)) visible=lerp(visible,baked,fixedWeight);
                }
                half lit=smoothstep(.025,.065,nl)*lerp(1.,visible,_Shade);
                half3 atlas=lerp(tex2D(_MainTex,i.uv).rgb,tex2D(_Letters,i.uv).rgb,step(1.5,i.uv.x));
                half3 paint=lerp(atlas,tex2D(_Pavers,i.uv).rgb,step(4.25,i.uv.x))*i.color.rgb;
                if(_House>.5)
                {
                    // Covered rooms use authored diffuse light and a view of the ambient sky at openings.
                    half3 field=tex2D(_InteriorField,(i.world.xz+float2(36,31))/float2(72,92)).rgb;
                    half contact=1-(1-field.b)*saturate(1. - i.world.y*1.35)*.63;
                    half3 fill=lerp(half3(.76,.71,.74),half3(.47,.464,.662),w.w);
                    half room=saturate(field.r+.13*abs(N.x)+.08*abs(N.z));
                    half3 light=fill+half3(.345,.239,.116)*room*(.79+.37*lamps)+field.g*half3(.118,.183,.206)*day;
                    half3 c=paint*light*(.897+.107*N.y)*contact;
                    c+=room*half3(.068,.035,.014)+half3(.032,.023,.042);
                    half glow=saturate(i.color.a*1.3);
                    c=lerp(c,paint*half3(1.21,1.099,.962),glow);
                    c=lerp(c,mist,1-exp(-.007*max(0,distanceToEye-12)));
                    return half4(c,1);
                }
                half3 shadow=paint*(half3(.46,.51,.70)+.093*N.y)+half3(.064,.043,.096);
                half3 noon=paint*half3(1.03,1.01,.974)*(.88+.147*nl)+half3(.047,.054,.062);
                half3 dawn=paint*half3(1.04,.816,.705)*(.82+.27*nl)+half3(.118,.075,.074);
                half3 dusk=paint*half3(1.15,.96,.74)*(.89+.23*nl)+half3(.075,.032,.026);
                half3 night=paint*half3(.302,.39,.615)+half3(.021,.042,.106);
                half3 cool=paint*(half3(.195,.242,.44)+.055*N.y)+half3(.022,.032,.067);
                half3 direct=dawn*w.x+noon*w.y+dusk*w.z+night*w.w;
                half3 shade=shadow*(w.z+w.x*.97)+cool*w.w+w.y*(paint*(half3(.62,.747,.89)+.074*N.y)+half3(.045,.051,.072));
                half3 c=lerp(shade,direct,lit);
                c*=lerp(.76,1.,live)*(.71+.29*day+.29*w.w);
                // Local warm and reflected pools, separating the bridge from the underpass.
                float2 lightUV=(i.world.xz+float2(32.,12.))/64.;
                half3 pools=tex2D(_Pools,lightUV).rgb;
                float dek=smoothstep(.2,1.,i.world.y)*smoothstep(3.7,5.,i.world.x);
                float falloff=saturate(1.-max(i.world.y-3.,0.)*.181);
                half warm=(pools.r*falloff+pools.b*dek*saturate(1.-abs(i.world.y-3.85)*.24))*(.78+N.y*.18);
                c+=lamps*((half3(.52,.279,.082)*warm+half3(.083,.26,.37)*pools.g*falloff)*(.368+paint));
                // Alpha is authored by surface class. Opaque geometry stays opaque.
                half ink=i.color.a;
                half bulb=smoothstep(.82,.95,ink);
                half lampMix=lerp(1.,.28+.72*lamps,bulb);
                half3 emit=paint*lerp(half3(1,1,1),half3(1,.89,.696),lamps*.44)*lampMix;
                half emphasis=saturate((ink+.18*lamps*smoothstep(.25,.5,ink))*lerp(.69,1.,saturate(lamps+w.z+w.x*.4)));
                c=lerp(c,emit*(1.075+.296*lamps),emphasis);
                c=lerp(c,mist,1-exp(-_Haze*max(0,distanceToEye-8.)*(1.+w.x*.41+w.w*.57)));
                c+=(half3(.31,.139,.056)*w.z+half3(.154,.095,.082)*w.x+half3(.044,.064,.084)*w.y)*pow(glint,14);
                c+=half3(.34,.25,.11)*pow(glint,86)*(w.z+w.x*.6);
                return half4(c,1.);
            }
            ENDCG
        }
        UsePass "Legacy Shaders/VertexLit/SHADOWCASTER"
    }
    Fallback Off
}
