Shader "Tide/ChengCheng/Emulsion"
{
    Properties {
        _MainTex("Paint",2D)="white"{}
        _Rim("Sea reflection",Color)=(.23,.46,.57,1)
        _Shade("Shadow tint",Color)=(.70,.73,.84,1)
        _Light("Film luminance",Range(0,2))=0
        _Edge("Contour width",Range(0,.003))=.0009
    }
    SubShader {
        Tags { "Queue"="Geometry" "RenderType"="Opaque" "DisableBatching"="True" }
        Pass {
            Name "Ink"
            Cull Front
            CGPROGRAM
            #include "UnityCG.cginc"
            #pragma vertex silhouette
            #pragma fragment outline
            float _Edge;
            float4 silhouette(appdata_base v):SV_POSITION {
                float3 p=mul(unity_ObjectToWorld,v.vertex).xyz;
                float d=distance(p,_WorldSpaceCameraPos.xyz);
                p+=UnityObjectToWorldNormal(v.normal)*_Edge*clamp(d*.42,.38,2.55);
                return mul(UNITY_MATRIX_VP,float4(p,1));
            }
            half4 outline():SV_Target {return half4(.086,.097,.175,1);}
            ENDCG
        }
        Pass {
            Name "Colour"
            Cull Back
            CGPROGRAM
            #include "UnityCG.cginc"
            #pragma vertex project
            #pragma fragment lightPaint
            sampler2D _MainTex;
            half3 _Rim,_Shade;
            half _Light;
            struct Surface {
                float4 clip:SV_POSITION;
                float2 uv:TEXCOORD0;
                half3 normal:TEXCOORD1;
                float3 world:TEXCOORD2;
            };
            Surface project(appdata_base input) {
                Surface s;
                s.clip=UnityObjectToClipPos(input.vertex);
                s.world=mul(unity_ObjectToWorld,input.vertex).xyz;
                s.normal=UnityObjectToWorldNormal(input.normal);
                s.uv=input.texcoord.xy;
                return s;
            }
            half4 lightPaint(Surface s):SV_Target {
                half3 paint=tex2D(_MainTex,s.uv).rgb;
                half3 n=normalize(s.normal);
                half3 v=normalize(_WorldSpaceCameraPos-s.world);
                half3 key=normalize(v*.71+half3(.16,.83,-.15)-UNITY_MATRIX_V[0].xyz*.49);
                half amount=dot(n,key);
                half facing=saturate(dot(n,v));
                half chip=floor(s.uv.x*8)+floor((1-s.uv.y)*8)*8;
                half skin=(abs(chip-30)<.3||abs(chip-18)<.3||abs(chip-32)<.3);
                half glass=(abs(chip-31)<.3||abs(chip-24)<.3);
                half metal=(abs(chip-14)<.3||abs(chip-6)<.3||abs(chip-15)<.3);
                half3 shadow=lerp(_Shade,half3(.87,.76,.78),skin);
                half keyBand=smoothstep(.09,.165,amount+.125*skin);
                half3 dye=paint*lerp(shadow,half3(1,.988,.97),.83*keyBand+.17*saturate(amount));
                half gloss=dot(n,normalize(v+key));
                dye+=metal*half3(.26,.22,.13)*smoothstep(.84,.89,gloss);
                dye+=_Rim*(1-smoothstep(.14,.25,facing))*saturate(n.y+.42)*(.43+.23*metal);
                dye=lerp(dye,paint,.86*glass);
                return half4(lerp(dye,paint*half3(1.3,1.43,1.56),_Light),1);
            }
            ENDCG
        }
        UsePass "Legacy Shaders/VertexLit/SHADOWCASTER"
    }
    Fallback "Diffuse"
}
