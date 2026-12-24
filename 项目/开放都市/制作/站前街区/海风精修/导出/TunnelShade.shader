Shader "OpenCity/Lower Road Mist"
{
    Properties
    {
        _Tint ("Interior haze", Color)=(.031,.045,.094,.52)
        [NoScaleOffset] _GlassArc ("Forty street reflections",2D)="gray"{}
    }
    SubShader
    {
        Tags { "Queue"="Transparent-10" "RenderType"="Transparent" }
        Pass
        {
            Cull Off ZWrite Off Blend SrcAlpha OneMinusSrcAlpha
            CGPROGRAM
            #pragma target 3.0
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _GlassArc;
            half4 _Tint;
            float4 _StationTime, _StationWeights, _StationSun;
            struct I {float4 p:POSITION;float3 n:NORMAL;float2 uv:TEXCOORD0;};
            struct O {float4 p:SV_POSITION;float3 w:TEXCOORD0;float3 n:TEXCOORD1;float2 uv:TEXCOORD2;};
            O vert(I i) {
                O o;
                o.p=UnityObjectToClipPos(i.p);
                o.w=mul(unity_ObjectToWorld,i.p).xyz;
                o.n=UnityObjectToWorldNormal(i.n);
                o.uv=i.uv;
                return o;
            }
            half4 frag(O i, fixed side:VFACE):SV_Target {
                if(i.uv.x<1.5){ if(side<0) discard; return _Tint; }
                float index=floor((i.uv.x-2.)*.5);
                float2 xy=float2(i.uv.x-2.-index*2.,i.uv.y);
                float3 normal=normalize(i.n);
                float3 eye=normalize(_WorldSpaceCameraPos-i.w);
                float nv=dot(normal,eye);
                float3 refl=reflect(-eye,normal);
                float3 dir=float3(normal.z,0,-normal.x);
                float u=atan2(dot(refl,dir),abs(dot(refl,normal)))*.31830989+.5;
                float v=.5-asin(clamp(refl.y,-1.,1.))*.35765;
                float2 loc=float2(fmod(index,8.),floor(index/8.))+clamp(float2(u,v),.013,.987);
                float2 st=loc*float2(.125,-.1875)+float2(0,1);
                half4 arc=tex2D(_GlassArc,st);
                half4 broad=tex2Dlod(_GlassArc,float4(st,0,2.7));
                half L=_StationTime.y;
                half3 reflection=lerp(arc.rgb*half3(.91,1.067,1.124),arc.rgb*half3(.283,.392,.679)+half3(.012,.026,.049),L);
                reflection+=L*(arc.a*arc.rgb*half3(1.59,1.15,.695)+broad.a*half3(.32,.207,.062));
                reflection+=_StationWeights.z*arc.rgb*half3(.216,.053,-.174);
                float streak=abs(frac(dot(xy,float2(.986,-.463))+.117*u)-.5);
                float edge=min(min(xy.x,xy.y),min(1-xy.x,1-xy.y));
                float polish=.04*(1-smoothstep(.024,.086,streak))+.081*(1-smoothstep(.002,.012,streak));
                reflection+=polish+half3(.076,.131,.153);
                float sun=pow(saturate(dot(refl,_StationSun.xyz)),173)*.748;
                half fres=.117+.484*pow(1.-abs(nv),3.)+.043*L;
                half opacity=fres+polish*.51+.179*(1.-smoothstep(.0,.034,edge))+.264*arc.a*L;
                float inner=step(nv,0.);
                float halo=exp(-abs(xy.y-.798+.08*(u-.5))*39.)*smoothstep(.17,.76,xy.y);
                reflection+=inner*half3(1.,.67,.29)*halo;
                opacity*=nv<0?.91:1.19;
                opacity+=inner*(.046+halo*.286+.033*L);
                return half4(reflection+sun,saturate(opacity+sun*.308));
            }
            ENDCG
        }
    }
}
