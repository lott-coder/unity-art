// Isolated readback. No runtime dependency.
using System;
using System.IO;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using Object=UnityEngine.Object;
public static partial class Proof{
 static Transform h,g;
 static Canvas cv;
 static Camera cam;
 static int shots;
 static AnimationClip wind=>g.GetComponent<Animator>().runtimeAnimatorController.animationClips[0];
 static Transform Find(string key){var t=h.Find(key);if(t==null)throw new Exception(key);return t;}
 static void On(string key,bool b=true){Find(key).gameObject.SetActive(b);}
 static void Say(string key,string s){var a=Find(key).GetComponent<Text>();a.text=s;Glyph(a);}
 static void Glyph(Text a){foreach(char c in a.text)if(!a.font.HasCharacter(c))throw new Exception($"missing {c} on {a.name}: {a.text}");}
 static void Page(string name,string extra=""){foreach(Transform t in h)t.gameObject.SetActive(t.name==name||t.name==extra);}
 static void Paint(string path,string hex){Color c;if(!ColorUtility.TryParseHtmlString(hex,out c))throw new Exception(hex);Find(path).GetComponent<Image>().color=c;}
 static void Swap(string a,string b){On(a+"/Focus",false);On(b+"/Focus");}
 static void Shoot(string key,float zoom=1.145f,float x=0,int w=1600,int height=900,float time=1.53f,float ui=.5f,bool compensate=true){
 wind.SampleAnimation(g.gameObject,time);
 var far=g.Find("Far");float floor=Mathf.Max(.32f,zoom-.82f);
 if(key.Contains("Apex"))floor=Mathf.Clamp(zoom-.82f,.32f,1.64f*zoom-2.261f);if(h.Find("Select").gameObject.activeSelf)floor=.686f;if(h.Find("Result").gameObject.activeSelf)floor=.865f;cam.transform.position=new Vector3(x,zoom-floor,-10);cam.orthographicSize=zoom;cam.aspect=(float)w/height;
 far.localScale=Vector3.one*(compensate?Mathf.Max((zoom*2-floor+.106f)/5.07f,(zoom*cam.aspect+.2f*Mathf.Abs(x)+.13f)/6.8f):1);
 far.localPosition=Vector3.right*(compensate?x*.8f:0);
 foreach(var q in h.GetComponentsInChildren<Animation>())q.clip.SampleAnimation(q.gameObject,Mathf.Min(ui,q.clip.length));
 var rt=RenderTexture.GetTemporary(w,height,24,RenderTextureFormat.ARGB32, RenderTextureReadWrite.Default,key.StartsWith("Live")?4:1);cam.targetTexture=rt;cv.scaleFactor=Mathf.Min(w/1600f,height/900f);
 Canvas.ForceUpdateCanvases();cam.Render();if(!key.StartsWith("Film/")){Canvas.ForceUpdateCanvases();cam.Render();}
 RenderTexture.active=rt;
 var tex=new Texture2D(w,height,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,w,height),0,0);tex.Apply();
 File.WriteAllBytes("Proof/"+key+".png",tex.EncodeToPNG());RenderTexture.active=null;cam.targetTexture=null;RenderTexture.ReleaseTemporary(rt);Object.DestroyImmediate(tex);shots++;
 }
 static void Check(){
 foreach(var r in new[]{g,h}){
 foreach(var comp in r.GetComponentsInChildren<Component>(true))if(!comp)throw new Exception("missing script");
 foreach(var a in r.GetComponentsInChildren<Animation>(true)){
 if(!a.clip)throw new Exception(a.name);
 foreach(var b in AnimationUtility.GetCurveBindings(a.clip))if(b.path!=""&&!a.transform.Find(b.path))throw new Exception(b.path);
 foreach(var b in AnimationUtility.GetObjectReferenceCurveBindings(a.clip)){
 if(!a.transform.Find(b.path))throw new Exception(b.path);
 foreach(var key in AnimationUtility.GetObjectReferenceCurve(a.clip,b))if(!key.value)throw new Exception("cel "+b.path);}
 }}
 foreach(var b in AnimationUtility.GetObjectReferenceCurveBindings(wind)){
 if(!g.Find(b.path))throw new Exception("binding "+b.path);
 foreach(var key in AnimationUtility.GetObjectReferenceCurve(wind,b))if(!key.value)throw new Exception("missing cel "+b.path);}
 var images=h.GetComponentsInChildren<Image>(true);var texts=h.GetComponentsInChildren<Text>(true);var sprites=g.GetComponentsInChildren<SpriteRenderer>(true);
 foreach(var i in images)if(!i.sprite||i.raycastTarget)throw new Exception("image "+i.name);
 foreach(var t in texts){if(!t.font||t.raycastTarget)throw new Exception(t.name);Glyph(t);}
 foreach(var s in sprites)if(!s.sprite||!s.sharedMaterial)throw new Exception(s.name);
 long bytes=0;int count=0;
 foreach(var f in Directory.GetFiles(Signal.Dir,"*.png")){
 var tex=AssetDatabase.LoadAssetAtPath<Texture2D>(f.Replace('\\','/'));long mem=UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(tex);bytes+=mem;if(mem>1000000)Debug.Log($"SS_SIZE {tex.name} {tex.width}x{tex.height} {tex.format} {mem}");count++;}
 Debug.Log($"SS_READBACK {texts.Length} texts {images.Length} images {sprites.Length} renderers {count} textures {bytes} bytes {AnimationUtility.GetObjectReferenceCurveBindings(wind).Length} frame tracks duration {wind.length}");
 }
 public static void Bake(){Signal.Bake();Review();}
 public static void Review(){Start();Samples();}
 static void Start(){
 Directory.CreateDirectory("Proof");cam=new GameObject("Viewer").AddComponent<Camera>();cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.magenta;
 g=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(Signal.Dir+"StormGate.prefab")).transform;
 h=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(Signal.Dir+"StormHud.prefab")).transform;
 h.GetComponent<CanvasScaler>().enabled=false;cv=h.GetComponent<Canvas>();cv.renderMode=RenderMode.ScreenSpaceCamera;cv.worldCamera=cam;cv.planeDistance=2;
 Check();}
 static void Samples(){
 Page("");Shoot("Harbor",2.57f,0,1920,1080);Shoot("NearFixed",1.115f,0,1280,720,1.53f,.5f,false);Shoot("Near",1.115f,0,1280,720);
 Page("Menu");Shoot("Title",2.72f);Shoot("MenuClose",1.64f);Swap("Menu/Solo","Menu/Duo");Shoot("Two",1.64f,0,1280,720,1.53f,.034f);Swap("Menu/Duo","Menu/Solo");
 Page("Select");Shoot("Ran",1.155f);Swap("Select/Ran","Select/Yue");On("Select/Ran/Other");On("Select/Yue/Other",false);Say("Select/Ran/Other/Tag","2P");Shoot("Yue",1.155f,0,1280,720);
 Page("Menu");Shoot("Return",2.72f);
 Page("Pause");Swap("Pause/Resume","Pause/Guide");Shoot("Pause");Page("Guide");Shoot("Guide");Shoot("Narrow",1.511f,0,1024,768);
 Page("Battle","Call");Shoot("Round");Say("Call/Label","开战");Shoot("Fight",1.145f,0,1280,720,1.52f,.065f);
 Page("Battle");string p="Battle/P1/",q="Battle/P2/";
 Shoot("FullHp");Shoot("DuelWide",2.56f,0,1600,900);On(p+"Win1");On(q+"Win1");Say("Battle/Timer","07");Say(p+"Hp","810");Say(q+"Hp","249");
 Find(p+"Health").GetComponent<Image>().fillAmount=.81f;Find(q+"Health").GetComponent<Image>().fillAmount=.249f;
 Find(p+"Trail").GetComponent<Image>().fillAmount=.94f;Find(q+"Trail").GetComponent<Image>().fillAmount=.473f;
 On(p+"Full");On(q+"Absorb");On(q+"Combo");Say(q+"Combo/Count","8");Say(p+"Feedback","被顶住");
 Shoot("Mechanics");On(p+"Full",false);On(q+"Absorb",false);On(p+"Charge");On(q+"Follow");Say(p+"Feedback","");
 Find(p+"Charge/Progress").GetComponent<Image>().fillAmount=.49f;Find(q+"Follow/Progress").GetComponent<Image>().fillAmount=.27f;
 Shoot("Follow",1.081f,-2.96f,1280,720);On(p+"Charge",false);On(q+"Follow",false);On(q+"Armor");
 Say(p+"Status","柄击  /  可取消");Shoot("Edge",1.26f,3.23f,1280,720);On(q+"Armor",false);On(q+"Combo",false);Say(p+"Status","");
 Say(p+"Hp","1");Find(p+"Health").GetComponent<Image>().fillAmount=.005f;Say("Battle/Timer","01");Shoot("One",2.645f,0,960,540);
 Shoot("Wide",1.761f,3.16f,1680,720);Shoot("Tall",3.64f,0,1024,768);
 Say(p+"Name","岳");Say(q+"Name","岚");Say(q+"Side","2P");Paint(p+"Badge","#FF6935");Paint(p+"Health","#FF6935");Paint(q+"Badge","#29E9EC");Paint(q+"Health","#29E9EC");
 Shoot("Switch",1.697f,-2.82f,1280,720);
 Page("Battle","Call");Say("Call/Label","时间到  /  岚 胜");Say("Battle/Timer","00");Shoot("Timeout",1.5f);
 Say("Call/Label","平局  ·  重打");Shoot("Draw",1.30f,0,1280,720);Say("Call/Label","击倒  /  岳 胜");Shoot("KO",1.05f,0,1280,720);
 Page("Result");Say("Result/Verdict","岳获胜");Shoot("Result",1.55f);Debug.Log("SS_REVIEW_DONE "+shots);
 }
 public static void Motion(){Start();Directory.CreateDirectory("Proof/Film");Page("");
 for(int i=0;i<=288;i++)Shoot("Film/"+i.ToString("D3"),2.52f,0,1280,720,i/24f);
 Debug.Log("SS_FILM "+shots);}
}

