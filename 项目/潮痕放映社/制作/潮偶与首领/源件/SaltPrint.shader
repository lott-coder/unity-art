Shader "Tide/Enemies/Salt Print"
{
 Properties
 {
  _MainTex("Lithograph", 2D)="white"{}
  _Stroke("Ink width (m)", Range(0,.02))=.004
  _Line("Ink", Color)=(.038,.071,.144,1)
 }
 SubShader
 {
  Tags { "RenderType"="Opaque" "Queue"="Geometry" "DisableBatching"="True" }
  Pass
  {
   Name "Contour"
   Cull Front
   CGPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #include "UnityCG.cginc"
   half4 _Line;
   float _Stroke;
   float4 vert(appdata_base v):SV_POSITION
   {
    float4 p=mul(unity_ObjectToWorld,v.vertex);
    p.xyz+=UnityObjectToWorldNormal(v.normal)*_Stroke;
    return mul(UNITY_MATRIX_VP,p);
   }
   half4 frag():SV_Target { return _Line; }
   ENDCG
  }
  Pass
  {
   Name "SaltPrint"
   Cull Off
   CGPROGRAM
   #pragma vertex vert
   #pragma fragment frag
   #pragma target 3.0
   #include "UnityCG.cginc"
   sampler2D _MainTex;
   struct v2f { float4 pos:SV_POSITION; float2 uv:TEXCOORD0; half3 n:TEXCOORD1; float3 world:TEXCOORD2; };
   v2f vert(appdata_base v)
   {
    v2f o;
    o.pos=UnityObjectToClipPos(v.vertex);
    o.n=UnityObjectToWorldNormal(v.normal);
    o.world=mul(unity_ObjectToWorld,v.vertex).xyz;
    o.uv=v.texcoord.xy;
    return o;
   }
   half4 frag(v2f i, half face:VFACE):SV_Target
   {
    half3 v=normalize(_WorldSpaceCameraPos.xyz-i.world);
    half3 n=normalize(i.n)*sign(face);
    half3 l=normalize(half3(-.42,.85,-.48));
    half f=dot(l,n);
    half3 rgb=tex2D(_MainTex,i.uv).rgb;
    float x=i.uv.x,y=1-i.uv.y;
    half metal=(y>.25 && y<.375 && x<.75);
    half lit=(y>.375 && y<.5 && x<.75) || (y>.5 && y<.75 && x>.5 && x<.75);
    half enamel=(y>.375 && y<.5 && x>.75);
    half paper=(y>.5 && x>.75) || y>.75 || (y>.25 && y<.375 && x>.75);
    half3 tint=lerp(half3(.57,.63,.80),half3(.97,.985,1),smoothstep(-.105,-.055,f));
    tint*=lerp(half3(.71,.81,.95),half3(1.,1.,1.),smoothstep(-.62,-.58,f));
    half3 c=rgb*tint + half3(.041,.085,.12)*saturate(-n.y)*.78;
    c+=rgb*half3(.119,.072,.028)*smoothstep(.57,.62,f);
    half gloss=dot(n,normalize(v+l));
    c+=half3(1.,.93,.71)*smoothstep(.87,.891,gloss)*(.035+.43*metal+.19*enamel);
    c+=half3(.8,.97,1.)*smoothstep(.979,.988,gloss)*(.064+.3*metal+.34*enamel);
    half edge=saturate(dot(n,v));
    c+=half3(.22,.51,.55)*(1.-smoothstep(.205,.237,edge))*saturate(.38+n.y)*(.41+enamel*.62);
    c*=lerp(.55,1.,smoothstep(.028,.103,edge)+paper*.07);
    if(y>.5 && y<.75 && x>.25 && x<.5)
     c=lerp(c,rgb*half3(1.,1.,.96),.78);
    c=lerp(c,rgb*half3(1.2,1.055,.91)+half3(.056,.042,.047),lit);
    return half4(c,1);
   }
   ENDCG
  }
  UsePass "Legacy Shaders/VertexLit/SHADOWCASTER"
 }
}


