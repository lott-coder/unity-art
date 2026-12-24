Shader "OpenCity/Yunagi Evening"
{
    Properties
    {
        _MainTex ("Shop print / sky", 2D) = "white" {}
        _Pavers ("Paving", 2D) = "white" {}
        [NoScaleOffset] _SunDepth ("Baked sunset depth RG", 2D) = "white" {}
        [NoScaleOffset] _Pools ("Irradiance", 2D) = "black" {}
        [NoScaleOffset] _Profile ("Sun and moon", 2D) = "black" {}
        [NoScaleOffset] _Breakwater ("Paving / plaster / veneer / aggregate", 2D)="gray" {}
        [NoScaleOffset] _StoneShade ("Street / platform occlusion", 2D)="white" {}
        [NoScaleOffset] _Workshop ("Stock and spines", 2D)="white" {}
        [NoScaleOffset] _Ginkgo ("Leaf and silhouette", 2D)="white" {}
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
        CGINCLUDE
        #include "UnityCG.cginc"
        float4 _StationTime, _StationWeights, _StationSun;
        float4 _StationBounce, _StationAir;
        sampler2D _Ginkgo;
        float3 seaBreeze(float3 p, float k, float2 uv) {
            float t=_StationTime.x*.261799387799;
            if(abs(k-8.)<.1 || abs(k-11.)<.1 || abs(k-5.)<.1) {
                float knots=dot(p.xz,float2(.831,.46));
                float gust=sin(t*279.-knots+p.y*.74)+.45*sin(511.*t+.638*knots+p.y);
                float swing=sin(158.*t-dot(p.xz,float2(.4,.37)));
                float cloth=abs(k-5.)<.1?(.012*saturate(3.1-p.y)*1.6):0.;
                float flag=abs(k-11.)<.1?.119:0.;
                float sway=abs(k-8.)<.1? min(.093,.015*max(.29,p.y-.17))*(.19+.81*frac(uv.y*2.)):0.;
                p+=float3(.76*gust+.38*swing,.26*gust,.52*swing+.211*gust)*sway;
                p+=float3(.195*gust,.421*gust,swing+.42*gust)*(flag+cloth);
            }
            return p;
        }
        ENDCG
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
            sampler2D _Breakwater, _StoneShade, _Workshop, _StationShelter;
            half _Sky, _Shade, _Haze, _House;
            sampler2D _InteriorField, _Letters;
            struct InputData
            {
                float4 vertex : POSITION;
                float3 normal : NORMAL;
                float2 uv : TEXCOORD0;
                float2 surface : TEXCOORD1;
                half4 color : COLOR;
            };
            struct VOut
            {
                float4 pos : SV_POSITION;
                float3 world : TEXCOORD0;
                float3 normal : TEXCOORD1;
                float2 uv : TEXCOORD2;
                half4 color : COLOR;
                float2 surface : TEXCOORD4;
                SHADOW_COORDS(3)
            };
            VOut vert(InputData v)
            {
                VOut o;
                o.surface=v.surface;
                v.vertex.xyz=seaBreeze(v.vertex.xyz,v.surface.x,v.uv);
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
                mist=_StationAir.w>.001?_StationAir.rgb:mist;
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
                // Rest-position material channels are measured in world metres.
                float K=floor(i.surface.x+.5);
                float3 V=-normalize(ray);
                float NoV=saturate(abs(dot(V,N)));
                float fres=pow(1-NoV,3.);
                float3 R=reflect(-V,N);
                float hue=dot(i.world,float3(.12,.41,.175));
                float4 rebound=_StationBounce.w>.1 ? _StationBounce : float4(.86,.71,.58,.82);
                float2 slabUV=(i.world.xz+float2(36,31))/float2(72,92);
                float4 shelter=tex2D(_StationShelter,slabUV);
                float cover=_StationBounce.w>.1?lerp(shelter.r,shelter.g,smoothstep(3.1,7.55,i.world.y)):0.;
                float2 plane=abs(N.y)>.56?i.world.xz:float2(abs(N.x)>.71?i.world.z:i.world.x,i.world.y);
                float2 pattern=plane*float2(.22,.27);
                float4 micro=tex2D(_Breakwater,pattern);
                float4 dust=tex2D(_Breakwater,float2(.65*plane.x+.47*plane.y,.53*plane.y-.45*plane.x)*.104);
                float occ=saturate(i.surface.y);
                // large outdoor faces get a continuous second, independent contact term.
                float y=i.world.y;
                float isFloor=saturate(N.y*4-2.7);
                float upper=saturate(1-abs(y-4.09)*5.)*step(4.,i.world.x)*step(4.,i.world.z)*step(i.world.z,31.);
                upper=max(upper,saturate(1-abs(y-7.82)*5.)*step(i.world.z,-13.7));
                float2 stoneUV=float2((i.world.x+34.)/68.,.25+.75*(i.world.z+30.)/90.);
                stoneUV.y=lerp(stoneUV.y,.25*(i.world.z+24.)/56.,upper);
                float floorAO=tex2D(_StoneShade,stoneUV).r;
                float footprint=upper+smoothstep(.25,.05,abs(y));
                float underfoot=saturate(footprint)*saturate(34.-abs(i.world.x));
                float localSh=lerp(occ,1.,.72*underfoot*isFloor);
                float ao=lerp(.69,1.09,smoothstep(.015,.956,localSh));
                ao*=1.-saturate((1.-floorAO)*1.25)*underfoot*(.193+.512*isFloor);
                if(K==10. || K==0.)ao=1.;
                half4 foliage=tex2D(_Ginkgo,i.uv);
                if(K==8.){clip(foliage.a-.36);ao=.969;}
                if(K==7.)ao=.94;
                half3 baseCol=i.color.rgb;
                half3 paint=baseCol;
                half3 sheen=0;
                float edge=pow(saturate(1-NoV),2);
                float spec=pow(saturate(dot(sun,R)),24);
                float grain=(micro.a-.498);
                float noise=(dust.g-.498);
                if(K==1.) {
                    float2 xy=i.world.xz;
                    float exterior=1-step(.5,_House);
                    float lane=step(24.,xy.y);
                    float side=step(xy.x,-12.985)*lane;
                    float court=saturate(1.-lane-side);
                    float2 pavingUV=xy*.142857;
                    if(side>.5)pavingUV=xy.yx*float2(.214,.238);
                    else if(lane>.5)pavingUV=float2(xy.x+xy.y,xy.y-xy.x)*.166;
                    float4 blocks=tex2D(_Breakwater,pavingUV);
                    half3 cast=lerp(half3(.912,.829,.704),half3(.919,.736,.591),lane);
                    cast=lerp(cast,half3(.496,.532,.567),side);
                    if(_House>.5)cast=baseCol*.983;
                    paint=cast*clamp(1.+(blocks.r-.503)*1.813+noise*.41+grain*.33,.519,1.261);
                    paint+=float3(.042,.019,-.003)*sin(.879*xy.y+.44*xy.x+noise*8.);
                    sheen=half3(.164,.196,.217)*(fres+spec*.47)*(.68+micro.g*.53);
                }
                if(K==2.) {
                    float blocks=abs(frac(plane.y*2.806)-.5);
                    float grout=1.-smoothstep(.005,.019+fwidth(plane.y)*1.42,blocks);
                    float seam=1.-smoothstep(.004,.017+fwidth(plane.x)*.824,abs(frac(plane.x*1.193+floor(plane.y*2.806+.5)*.5)-.5));
                    float mask=(1-isFloor)*smoothstep(.58,.92,max(abs(N.x),abs(N.z)))*(1.-smoothstep(9.,30.,distanceToEye));
                    paint*=.993+(micro.g-.50)*1.18+noise*.37+grain*.26-.065*max(grout,seam)*mask;
                    paint*=1.-.114*saturate(.87-y+noise);
                }
                if(K==3.){
                    float4 veneer=tex2D(_Breakwater,plane*float2(.697,1.245));
                    paint*=1.+(veneer.b-.48)*1.959+noise*.38;
                    sheen=half3(.158,.119,.066)*(edge+.51*spec)*(.33+micro.b);
                }
                if(K==4.) {
                    float sky=smoothstep(-.25,.52,R.y);
                    float brush=tex2D(_Breakwater,plane*float2(.071,1.374)).g;
                    float rim=saturate(1.-9.*abs(R.y-.11+noise*.2));
                    paint*=.968+.074*N.y+(brush-.5)*.694+grain*.23;
                    sheen=half3(.116,.154,.182)*(.25+.75*sky)*(.43+.81*edge)+half3(.194,.164,.112)*rim+half3(.333,.253,.145)*spec;
                }
                if(K==5. || K==11.) {
                    paint*=.91+.127*cos(26.*plane.x+17.*plane.y)+grain*.46;
                    sheen=half3(.16,.121,.084)*edge;
                }
                if(K==6.)paint*=tex2D(_Workshop,i.uv).rgb;
                if(K==7. || K==8.){
                    float leaf=K==8.?foliage.r:.468;
                    float stray=(sin(i.world.x*3.74+i.world.z*2.43)+cos(i.world.y*4.26-i.world.z*3.12))*.5;
                    paint*=half3(.92,1.035,.91)*(.768+.466*leaf+.082*stray);
                    paint+=half3(.114,.159,.052)*step(.74,leaf);
                    lit=saturate(lit*.56+(.41+.17*stray)*visible);
                    sheen=half3(.101,.09,.024)*glint*day;
                }
                if(K==9. || K==12. || K==0.) {
                    paint*=lerp(tex2D(_MainTex,i.uv).rgb,tex2D(_Letters,i.uv).rgb,step(1.5,i.uv.x));
                    if(K==12.) {paint*=.993+grain*.212;sheen=half3(.082,.067,.043)*fres;}
                    if(K==9.) {
                        float strip=abs(frac(dot(R,float3(.82,1.7,1.17))+.166)-.491);
                        paint=lerp(paint,half3(.45,.69,.813),.094+.251*fres);
                        sheen=half3(.223,.277,.291)*(smoothstep(-.05,.367,R.y)+.35*(1.-smoothstep(.06,.124,strip)));
                    }
                }
                if(K==13. || K==15.){
                    float wear=sin(i.world.z*1.122+i.world.x*.074)+noise;
                    float tyre=abs(frac((i.world.z-12.)/6.)-.5);
                    float dry=smoothstep(.032,.144,abs(tyre-.128));
                    paint*=.935+micro.a*.971-.471+noise*1.303+grain*.34+.064*wear+.086*dry;
                    if(K==13.)paint=paint*half3(.697,.785,.899)+half3(.022,.025,.03);
                    sheen=half3(.192,.204,.233)*(spec*.449+fres)*(.712+.256*wear);
                }
                if(K==10.)paint*=.964+noise*.679;
                float sunWash=.184+.816*day;
                float closeRange=1-smoothstep(26.,80.,distanceToEye);
                sheen*=sunWash*(.447+.553*lit)*closeRange;
                if(_House>.5)
                {
                    // Covered rooms use authored diffuse light and a view of the ambient sky at openings.
                    half3 field=tex2D(_InteriorField,(i.world.xz+float2(36,31))/float2(72,92)).rgb;
                    half contact=1-(1-field.b)*saturate(1. - i.world.y*1.35)*.63;
                    half3 fill=lerp(half3(.76,.71,.74),half3(.47,.464,.662),w.w);
                    half room=saturate(field.r+.13*abs(N.x)+.08*abs(N.z));
                    half3 light=fill+half3(.345,.239,.116)*room*(.81+.36*lamps)*rebound.w+field.g*half3(.118,.183,.206)*day;
                    half3 c=paint*light*(.921+.092*N.y)*lerp(1.,contact,.51)*(.74+.29*ao)*ao+sheen*.42;
                    c+=paint*room*half3(.084,.052,.028)*(.48+lamps)+paint*field.g*half3(.047,.073,.099)*day;
                    c+=room*half3(.068,.035,.014)+half3(.032,.023,.042);
                    half glow=saturate(i.color.a*1.23);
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
                c*=lerp(.797,1.,live)*(.73+.27*day+.27*w.w);
                c+=rebound.rgb*paint*(1.-lit)*(.082+.045*saturate(-N.y))*(1.-cover*.376);
                c=c*ao+sheen*(.58+.42*ao);
                c+=paint*half3(.069,.041,.022)*w.y*lit;
                c*=1.-.104*cover*(1.-lit);
                if(K==8. || K==7.)c+=half3(.085,.072,.021)*lit;
                if(K==10.)c+=w.w*step(.45,i.color.a)*half3(.183,.12,.053);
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
                if(K==9.)emphasis*=.29+.81*lamps;
                c=lerp(c,emit*(1.075+.296*lamps),emphasis);
                c+=sheen*(K==9.?.534:.035)*day;
                c=lerp(c,mist,1-exp(-(_StationAir.w>.001?_StationAir.w:_Haze)*max(0,distanceToEye-9.)*(.813+.171*glint)));
                c+=(half3(.31,.139,.056)*w.z+half3(.154,.095,.082)*w.x+half3(.044,.064,.084)*w.y)*pow(glint,14);
                c+=half3(.34,.25,.11)*pow(glint,86)*(w.z+w.x*.6);
                return half4(c,1.);
            }
            ENDCG
        }
        Pass
        {
            Tags { "LightMode"="ShadowCaster" }
            ZWrite On ZTest LEqual Cull Off
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex cast
            #pragma fragment opacity
            #pragma multi_compile_shadowcaster
            struct Source {float4 vertex:POSITION; float3 normal:NORMAL; float2 uv:TEXCOORD0; float2 surface:TEXCOORD1;};
            struct CastVertex {V2F_SHADOW_CASTER; float3 card:TEXCOORD1;};
            CastVertex cast(Source v){
                CastVertex o;
                v.vertex.xyz=seaBreeze(v.vertex.xyz,v.surface.x,v.uv);
                o.card=float3(v.uv,v.surface.x);
                TRANSFER_SHADOW_CASTER_NORMALOFFSET(o)
                return o;
            }
            float4 opacity(CastVertex i):SV_Target{
                if(abs(i.card.z-8.)<.1)clip(tex2D(_Ginkgo,i.card.xy).a-.49);
                SHADOW_CASTER_FRAGMENT(i)
            }
            ENDCG
        }
    }
    Fallback Off
}
