using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using System.IO;
using System;
using Obj=UnityEngine.Object;

public static class Review{
 static Transform hud,stage;
 static Camera cam;
 static Canvas cv;
 static RawImage[] pose=new RawImage[2];
 static void Show(string key,bool visible){hud.Find(key).gameObject.SetActive(visible);}
 static void Say(string key,string value){hud.Find(key).GetComponent<Text>().text=value;}
 static void Place(int side,int who,float x,float y,bool attack=false){
 var i=pose[side];i.texture=AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/Actor"+who+(attack?"Heavy":"Idle")+".png");
 i.enabled=i.texture!=null;i.rectTransform.anchoredPosition=new Vector2(x,y-236);
 i.rectTransform.localScale=new Vector3(x<0?1:-1,1,1);
 var sh=(RectTransform)stage.Find(side==0?"PlayerShadow":"CpuShadow");sh.gameObject.SetActive(i.enabled);sh.anchoredPosition=new Vector2(x,-236);sh.localScale=Vector3.one*(1-y*.0015f);
 if(side==0)((RectTransform)hud.Find("Battle/Marker")).anchoredPosition=new Vector2(x,Mathf.Min(288,y+52));}
 static void Shot(string name,int w=1600,int h=900,float at=.92f){
 
 float z=name.StartsWith("Wind/")?1:hud.Find("Select").gameObject.activeSelf?1.13f:name=="Cross"?1.88f:name=="Edge"?1:1.36f;
 var world=(RectTransform)stage.parent;world.localScale=Vector3.one*z;world.anchoredPosition=Vector2.up*236*(z-1);
 var pos=pose[0].rectTransform.anchoredPosition;
 ((RectTransform)hud.Find("Battle/Marker")).anchoredPosition=new Vector2(pos.x*z,Mathf.Min(291,(pos.y+236+259)*z-214));
 var a=stage.GetComponent<Animation>();a.clip.SampleAnimation(stage.gameObject,at);
 var rt=RenderTexture.GetTemporary(w,h,24);cam.targetTexture=rt;cam.aspect=(float)w/h;cv.scaleFactor=Mathf.Min(w/1600f,h/900f);
 Canvas.ForceUpdateCanvases();cam.Render();Canvas.ForceUpdateCanvases();cam.Render();
 RenderTexture.active=rt;var tex=new Texture2D(w,h,TextureFormat.RGB24,false);
 tex.ReadPixels(new Rect(0,0,w,h),0,0);tex.Apply();File.WriteAllBytes("Shots/"+name+".png",tex.EncodeToPNG());RenderTexture.active=null;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);Obj.DestroyImmediate(tex);}
 static void Mode(int n,bool xi=false){
 Show("Select",n==0);Show("Select/Jin/Focus",!xi);Show("Select/Xi/Focus",xi);Show("Battle",n>0);Show("Fight",n==1);Show("Result",n>=3);Show("Battle/Marker",n==2);Show("Battle/Controls",true);Show("Battle/Combo",false);
 Say("Battle/Timer",n==2?"09":n==4?"00":"60");Say("Result/Cause",n==4?"时间到":"K.O.");Say("Result/Verdict",n==4?"平局":n==5?"失败":"胜利");
 for(int i=0;i<2;i++){
 bool blue=(i==0?xi:!xi);string key="Battle/"+(i==0?"Player/":"Cpu/");
 Say(key+"Name",blue?"汐":"烬");int hp=n==4?43:n==5?(i==0?0:100):n==3?(i==0?44:0):n==2?(i==0?7:63):100;
 Say(key+"Hp",hp.ToString());var bar=hud.Find(key+"Health").GetComponent<Image>();bar.fillAmount=hp/100f;bar.color=blue?new Color32(50,217,255,255):new Color32(255,98,59,255);}
 Place(0,xi&&n>0?1:0,-345,0);Place(1,xi&&n>0?0:1,345,0);}
 public static void Bake(){Station.Bake();Render();}
 public static void Render(){
 Directory.CreateDirectory("Shots");cam=new GameObject("Proof").AddComponent<Camera>();cam.transform.position=new Vector3(0,0,-20);cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.04f,.047f,.085f);
 hud=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(Station.dir+"RailHud.prefab")).transform;
 var world=(RectTransform)new GameObject("World",typeof(RectTransform)).transform;world.SetParent(hud,false);world.SetAsFirstSibling();world.sizeDelta=new Vector2(1600,900);stage=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(Station.dir+"Terminus.prefab"),world,false).transform;stage.SetAsFirstSibling();
 hud.GetComponent<CanvasScaler>().enabled=false;cv=hud.GetComponent<Canvas>();cv.renderMode=RenderMode.ScreenSpaceCamera;cv.worldCamera=cam;cv.planeDistance=10;
 var labels=hud.GetComponentsInChildren<Text>(true);var images=hud.GetComponentsInChildren<Image>(true);
 foreach(var label in labels){if(!label.font || label.raycastTarget)throw new Exception(label.name);foreach(char c in label.text)if(!label.font.HasCharacter(c))throw new Exception("missing: "+c);}
 foreach(var i in images)if(!i.sprite||i.raycastTarget)throw new Exception(i.name);
 long size=0;foreach(string f in Directory.GetFiles(Station.dir,"*.png"))size+=UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(AssetDatabase.LoadAssetAtPath<Texture2D>(f.Replace('\\','/')));
 Debug.Log($"STATION_READBACK {labels.Length} text {images.Length} sprites {size} bytes");
 for(int n=0;n<2;n++){var t=(RectTransform)new GameObject("Pose",typeof(RectTransform),typeof(RawImage)).transform;t.SetParent(world,false);t.SetSiblingIndex(1);t.sizeDelta=new Vector2(573.44f,368.64f);t.pivot=new Vector2(352f/896,64f/576);pose[n]=t.GetComponent<RawImage>();}
 Mode(0);Shot("Jin");hud.Find("Select/Navigation").localPosition=new Vector3(0,25,0);Shot("NavAlt");hud.Find("Select/Navigation").localPosition=new Vector3(0,-283,0);
 Mode(0,true);Shot("Xi",1280,720,2.3f);
 Mode(1,true);Shot("Start",1280,720);
 Mode(2,true);Shot("Fight");Say("Battle/Timer","01");Say("Battle/Player/Hp","1");hud.Find("Battle/Player/Health").GetComponent<Image>().fillAmount=.01f;Shot("One",960,540);
 Place(0,1,688,253);Place(1,0,-688,0);Shot("Edge",1280,720,1.55f);
 Place(0,1,140,0,true);Place(1,0,-140,0);Show("Battle/Combo",true);Shot("Cross",1280,720,4.3f);
 Mode(3);Shot("KO",1280,720);Mode(4);Shot("Draw",1024,768);Say("Result/Cause","TIME");Shot("Time",1280,720);Mode(5);Shot("Loss",1680,720);
 Mode(0);Shot("Return");
 if(File.Exists("Sample.flag")){
 Directory.CreateDirectory("Shots/Wind");Mode(2);Show("Battle",false);for(int i=0;i<=160;i++)Shot("Wind/"+i.ToString("000"),640,360,i/20f);}
 Obj.DestroyImmediate(hud.gameObject);Obj.DestroyImmediate(cam.gameObject);Debug.Log("STATION_PROOFS_OK");}
}




