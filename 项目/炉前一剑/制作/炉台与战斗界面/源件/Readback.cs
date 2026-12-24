// Independent check on exported prefab dependencies; never runs in a shipping client.
using System;
using System.IO;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using Obj=UnityEngine.Object;
public static class Readback {
 static void expect(bool ok,string msg){if(!ok)throw new Exception(msg);}
 public static void Run(){
  HudExport.Check();
  string root="Assets/Game/Art/";
  var ui=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(root+"ForgeHud/ForgeHud.prefab")).transform;
  var env=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(root+"ForgeArena/ForgeArena.prefab")).transform;
  expect(ui.GetComponent<Canvas>().renderMode==RenderMode.ScreenSpaceOverlay,"canvas");
  foreach(var tr in new[]{ui,env})foreach(var t in tr.GetComponentsInChildren<Transform>(true))expect(GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(t.gameObject)==0,"missing script "+t.name);
  foreach(string n in new[]{"Intro","Player","Boss","Execute","Victory","Defeat","Notice"})expect(ui.Find(n).gameObject.activeSelf==(n=="Intro"),n);
  foreach(string n in new[]{"Player/Health","Boss/Health","Player/Posture","Boss/Posture","Execute/Remaining"}){
   var a=ui.Find(n).GetComponent<Image>();expect(a.type==Image.Type.Filled&&a.fillMethod==Image.FillMethod.Horizontal,n);
   foreach(float f in new[]{1f,0,.1f,.5f,1f}){a.fillAmount=f;expect(a.fillAmount==f,"fill");}
  }
  var body=ui.Find("Notice/Label").GetComponent<Text>().font;
  string s="弹反焰刃穿防玄砧架刀格挡破势失衡点燃终结斩中受创12 刀";
  body.RequestCharactersInTexture(s,31);foreach(char ch in s)expect(body.HasCharacter(ch),"character "+ch);
  foreach(string n in new[]{"Player/Charging","Player/Ready","Player/Burning","Player/Ember1","Player/Ember2","Player/Burning/Count","Execute","Victory","Defeat","Intro","Notice"}){
   var go=ui.Find(n).gameObject;go.SetActive(true);go.SetActive(false);
  }
  long bytes=0;int images=0;
  foreach(string dir in new[]{"ForgeArena","ForgeHud"}) {
   foreach(string p in AssetDatabase.GetDependencies(root+dir+"/"+dir+".prefab",true)){
    if(p.EndsWith(".png")){var tex=AssetDatabase.LoadAssetAtPath<Texture2D>(p);bytes+=UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(tex);images++;}
    expect(!p.Contains("Editor/"),"editor dependency "+p);
   }
  }
  Debug.Log("ASSET_MEMORY "+images+" pngs "+bytes+" bytes");
  var heat=env.Find("Coals").GetComponent<Animation>();var clip=heat.clip;
  float lo=2,hi=0;for(int i=0;i<=95;i++){clip.SampleAnimation(heat.gameObject,i/30f);Vector3 size=heat.transform.localScale;
   expect(Mathf.Abs(size.x-1.135f)<.001f&&Mathf.Abs(size.z-1.135f)<.001f,"scale");lo=Mathf.Min(lo,size.y);hi=Mathf.Max(hi,size.y);}
  expect(lo<.94f&&hi>1.06f&&Mathf.Abs(heat.transform.localScale.y-1)<.001f,"loop");
  Debug.Log("BELLOWS "+clip.wrapMode+" "+clip.length+" "+lo+".."+hi);
  int tris=0;foreach(var mf in env.GetComponentsInChildren<MeshFilter>()){
   var mat=mf.GetComponent<MeshRenderer>().sharedMaterial;
   expect(mf.sharedMesh&&mat&&mat.mainTexture&&mat.shader.isSupported,mf.name);
   tris+=(int)mf.sharedMesh.GetIndexCount(0)/3;
  }
  expect(env.GetComponentsInChildren<Camera>().Length==0&&env.GetComponentsInChildren<Collider>().Length==0,"ownership");
  expect(tris==50191,"tris");Debug.Log("READBACK_PASS "+tris+" triangles");
  Obj.DestroyImmediate(env.gameObject);Obj.DestroyImmediate(ui.gameObject);
 }
}
