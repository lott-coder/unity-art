Shader "Lab/Lens"{
 Properties{_MainTex("source",2D)="white"{}}
 SubShader{
 Cull Off ZWrite Off ZTest Always
 CGINCLUDE
 #include "UnityCG.cginc"
 sampler2D _MainTex,_Soft,_Wide;
 float4 _MainTex_TexelSize;
 float _DOF,_Glow,_AO,_Room;
 float4 src(float2 uv){return tex2Dlod(_MainTex,float4(uv,0,0));}
 float4 blur(v2f_img i):SV_Target{
  float2 s=abs(_MainTex_TexelSize.xy)*1.27;
  float3 a=0;
  [unroll]for(int x=-2;x<=2;x++) [unroll]for(int y=-2;y<=2;y++){
    float3 c=src(i.uv+s*float2(x,y)).rgb;
    a+=max(0,c-.69)*exp(-.42*(x*x+y*y));
  }
  return float4(a*.145,1);
 }
 float4 wide(v2f_img i):SV_Target{
  float3 c=0;
  [unroll]for(int x=-2;x<=2;x++) [unroll]for(int y=-2;y<=2;y++)
    c+=src(i.uv+float2(x,y)*_MainTex_TexelSize.xy*1.45).rgb*exp(-.38*(x*x+y*y));
  return float4(c*.127,1);
 }
 float4 lens(v2f_img i):SV_Target{
  float2 uv=i.uv,px=abs(_MainTex_TexelSize.xy);
  float4 s=src(uv);
  float z=s.a;
  float r=max(.0,abs(z-15.86)-.91);
  float radius=_DOF*min(12.,r*1.05)*(_MainTex_TexelSize.w/720.);
  float3 color=s.rgb;
  if(radius>.3){
   float m=1;
   [unroll]for(int k=0;k<32;k++){
    float a=2.4*k;
    float4 other=src(uv+float2(cos(a),sin(a))*px*radius*sqrt((k+.5)/32));
    float wt=smoothstep(-1.6,-.18,other.a-z);
    color+=wt*other.rgb;m+=wt;
   }
   color/=m;
  }
  if(_AO>.5){
    float occl=0;
    [unroll]for(int k=0;k<16;k++){
     float a=2.4*k;
     float d=z-src(uv+float2(cos(a),sin(a))*px*(2+k*.93)).a;
     occl+=smoothstep(.04,.21,d)*(1.-smoothstep(.26,1.05,d));
    }
    color*=1.-occl*.037;
  }
  color+=_Glow*(tex2D(_Soft,uv).rgb*.21+tex2D(_Wide,uv).rgb*.37);
  float2 v=uv-.5;
  color*=1.-.85*dot(v,v);
  color=1.22*(1.-exp(-max(0,color)*1.38));
  color=pow(saturate(color),1.12);
  return float4(color,1);
 }
 ENDCG
 Pass{
 CGPROGRAM
 #pragma vertex vert_img
 #pragma fragment blur
 #pragma target 4.5
 ENDCG
 }
 Pass{
 CGPROGRAM
 #pragma vertex vert_img
 #pragma fragment wide
 #pragma target 4.5
 ENDCG
 }
 Pass{
 CGPROGRAM
 #pragma vertex vert_img
 #pragma fragment lens
 #pragma target 4.5
 ENDCG
 }
 }
}