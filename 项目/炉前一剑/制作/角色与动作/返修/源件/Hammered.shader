Shader "ForgeDuelR2/Hammered"
{
 Properties
 {
  _MainTex("Pigment and grain",2D)="white"{}
  _Temper("Metal, fabric, heat, smoothness",2D)="black"{}
  _Color("Dye",Color)=(1,1,1,1)
  _Relief("Occlusion",Range(0,1))=.67
 }
 SubShader
 {
  Tags{"RenderType"="Opaque" "Queue"="Geometry"}
  LOD 220
  CGPROGRAM
  #pragma surface surf Forged fullforwardshadows noambient addshadow exclude_path:deferred
  #pragma target 3.0
  #include "UnityCG.cginc"
  sampler2D _MainTex;
  sampler2D _Temper;
  fixed4 _Color;
  half _Relief;
  struct Input {
   float2 uv_MainTex;
   float4 color:COLOR;
   float3 worldNormal;
   float3 viewDir;
  };
  struct SurfaceOutputForged {
   fixed3 Albedo;
   fixed3 Normal;
   half3 Emission;
   half Specular;
   fixed Gloss;
   fixed Alpha;
   half Fiber;
   half Occlusion;
  };
  inline half4 LightingForged(SurfaceOutputForged s,half3 L,half3 V,half atten){
   half3 n=normalize(s.Normal);
   half3 H=normalize(L+V);
   half nl=saturate((dot(n,L)+.17)*.85);
   half ndh=saturate(dot(n,H));
   half nv=1-saturate(dot(n,V));
   half diffuse=lerp(smoothstep(.03,.92,nl),nl,.65);
   half glint=pow(ndh,exp2(3.1+4.7*s.Gloss))*nl;
   half3 white=lerp(half3(.92,.96,1),s.Albedo*1.06+.28,s.Specular);
   half3 spec=white*glint*(.022+.24*s.Gloss+.36*s.Specular);
   half3 silk=(.052+.13*s.Albedo)*s.Fiber*pow(nv,2.7)*nl;
   half3 lit=(s.Albedo*diffuse*.758+spec+silk)*_LightColor0.rgb*atten*s.Occlusion;
   return half4(lit,1);
  }
  void surf(Input i,inout SurfaceOutputForged o){
   half4 data=tex2D(_Temper,i.uv_MainTex);
   half3 base=tex2D(_MainTex,i.uv_MainTex).rgb*_Color.rgb;
   half ao=lerp(1,saturate(i.color.r),_Relief);
   half3 n=normalize(i.worldNormal);
   half3 V=normalize(i.viewDir);
   half edge=pow(1-saturate(dot(n,V)),3);
   half sky=saturate(.51+.49*n.y);
   half3 R=reflect(-V,n);
   half horizon=1-smoothstep(.0,.025,abs(R.y-.21)*.12);
   half3 iron=(.115*saturate(R.y+.23)+.15*horizon+.14*edge)*(.38+base)*data.r;
   half3 ambient=lerp(half3(.241,.234,.277),half3(.43,.455,.516),sky);
   o.Fiber=data.g;o.Specular=data.r;o.Gloss=data.a;o.Occlusion=ao;
   o.Albedo=base;o.Emission=(iron+base*(ambient+.044)+edge*half3(.09,.109,.155)*(.37+sky)*(.65*data.g+data.r))*ao+base*data.b;
   o.Alpha=1;
  }
  ENDCG
 }
 Fallback "Diffuse"
}
