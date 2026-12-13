using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using UnityEditor;
using UnityEditor.SceneManagement;
using System;
using System.Linq;
using System.Collections.Generic;
using System.IO;
using Object=UnityEngine.Object;
public static class ProofDesk {
 static Camera cam;static EventSystem ev;static RenderTexture buffer;
 static GameObject obj;static Transform RT=>obj.transform;
 static List<string> notes=new List<string>();
 static int failures,rays,fields;
 static int width,height;static string Out="Proof/";
 static Texture2D[] backgrounds;
 static void Require(bool ok,string msg){if(!ok){failures++;notes.Add("FAIL "+msg);}}
 static void Init(){
  Directory.CreateDirectory(Out);
  EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  ev=new GameObject("Pointer").AddComponent<EventSystem>();
  cam=new GameObject("Lens").AddComponent<Camera>();cam.orthographic=true;cam.nearClipPlane=.1f;cam.farClipPlane=500;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.15f,.3f,.48f);cam.allowHDR=false;
  backgrounds=new Texture2D[4];
  for(int i=0;i<4;i++){backgrounds[i]=new Texture2D(2,2);backgrounds[i].LoadImage(File.ReadAllBytes("bg"+i+".jpg"));}
 }
 static void Size(int w,int h){
  if(buffer){cam.targetTexture=null;RenderTexture.ReleaseTemporary(buffer);}
  width=w;height=h;buffer=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32);
  cam.targetTexture=buffer;cam.aspect=(float)w/h;
 }
 static void Put(string q,string v){RT.Find(q).GetComponent<Text>().text=v;}
 static void On(string q,bool state=true){RT.Find(q).gameObject.SetActive(state);}
 static void Pick(string q,int state=0){
  var sel=RT.Find(q).GetComponent<Selectable>();
  if(state==0)ev.SetSelectedGameObject(sel.gameObject);
  else if(state==1)sel.interactable=false;
  else if(state==2)sel.OnPointerDown(new PointerEventData(ev){button=PointerEventData.InputButton.Left});
 }
 static void Open(string name,int b=0){
  if(obj){ev.SetSelectedGameObject(null);Object.DestroyImmediate(obj);}
  var pf=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Resources/TideUI/"+name+".prefab");
  obj=Object.Instantiate(pf);obj.name=name;
  var all=obj.GetComponentsInChildren<Transform>(true);
  foreach(var r in all)Require(r.GetComponents<Component>().All(t=>t!=null),name+" script "+r.name);
  foreach(var im in obj.GetComponentsInChildren<Image>(true))Require(im.sprite!=null,name+" sprite "+im.name);
  foreach(var a in obj.GetComponentsInChildren<Animation>(true))Require(a.clip!=null,name+" anim "+a.name);
  foreach(var t in obj.GetComponentsInChildren<Text>(true))Require(t.font!=null,name+" font "+t.name);
  foreach(var sel in obj.GetComponentsInChildren<Selectable>(true)){var st=sel.spriteState;Require(st.selectedSprite&&st.highlightedSprite&&st.pressedSprite&&st.disabledSprite,name+" selectable "+sel.name);}
  var c=obj.GetComponent<Canvas>();
  obj.GetComponent<CanvasScaler>().enabled=false;c.renderMode=RenderMode.ScreenSpaceCamera;c.worldCamera=cam;c.planeDistance=5;c.scaleFactor=Mathf.Min(width/1920f,height/1080f);
  if(b>=0){
   var go=new GameObject("Reference",typeof(RectTransform));var img=go.AddComponent<RawImage>();
   var r=img.rectTransform;r.SetParent(RT,false);r.SetAsFirstSibling();r.anchorMin=Vector2.zero;r.anchorMax=Vector2.one;r.sizeDelta=Vector2.zero;r.anchoredPosition=Vector2.zero;
   img.texture=backgrounds[b];img.raycastTarget=false;
  }
  Canvas.ForceUpdateCanvases();
 }
 static void Render(string name,bool check=true,bool verbose=false){
  Canvas.ForceUpdateCanvases();cam.Render();Canvas.ForceUpdateCanvases();cam.Render();
  if(check)Check(name,verbose);
  if(name.Length==0)return;
  RenderTexture.active=buffer;
  var read=new Texture2D(width,height,TextureFormat.RGB24,false);
  read.ReadPixels(new Rect(0,0,width,height),0,0);read.Apply();RenderTexture.active=null;
  File.WriteAllBytes(Out+name+".jpg",read.EncodeToJPG(96));Object.DestroyImmediate(read);
 }
 static void Check(string tag,bool verbose){
  notes.Add("SAMPLE "+tag+" "+width+"x"+height+" "+((RectTransform)RT).rect.size+" scale "+obj.GetComponent<Canvas>().scaleFactor);
  foreach(var t in obj.GetComponentsInChildren<Text>()){
   if(t.text.Length==0)continue;
   var gen=t.cachedTextGenerator;fields++;
   if(gen.characterCountVisible<t.text.Length-t.text.Count(char.IsWhiteSpace))Require(false,tag+" truncate "+t.name+" "+gen.characterCountVisible+" / "+t.text.Length+" "+t.text);
   if(verbose||gen.fontSizeUsedForBestFit<t.fontSize*.75*obj.GetComponent<Canvas>().scaleFactor)
    notes.Add("TEXT "+t.name+" "+gen.characterCountVisible+" "+gen.fontSizeUsedForBestFit+" "+t.text.Replace("\n"," / "));
  }
  var ray=obj.GetComponent<GraphicRaycaster>();
  if(!ray)return;
  foreach(var s in obj.GetComponentsInChildren<Selectable>()){
   if(!s.IsInteractable())continue;
   var r=(RectTransform)s.transform;var pos=RectTransformUtility.WorldToScreenPoint(cam,r.position);
   var list=new List<RaycastResult>();var pd=new PointerEventData(ev){position=pos};ray.Raycast(pd,list);
   bool ok=list.Count>0&&list[0].gameObject==s.gameObject;
   rays++;Require(ok,tag+" ray "+s.name+" "+pos+" "+(list.Count==0?"empty":list[0].gameObject.name));
   Require(pos.x>=0&&pos.x<=width&&pos.y>=0&&pos.y<=height,tag+" outside "+s.name);
  }
 }
 static void Stress(){
  Put("Commands/Description","漏光 + 灼印   灯水母 盾−18 血−28 势−1   卷壳蟹 盾−12 血−33 势−1   卷壳蟹 血−24   光 5 → 3");
  Put("Commands/Hint","左右  换片与组合    上下  换目标    Tab  叠映    Esc  返回");
  Put("Commands/Heal/Cost","2 光 · 余2");Put("Commands/Overlay/Label","取消叠映");Put("Commands/Confirm/Label","确认放映");
  On("Commands/Draw/Mark",false);On("Commands/Project/Mark");On("Commands/Overlay/Mark");
  for(int j=1;j<3;j++){string p="Commands/Film"+j;On(p+"/Empty",false);On(p+"/Loaded");On(p+"/Mark",j==1);}
  Put("Commands/Film1/Loaded/Type","黄·漏光");Put("Commands/Film2/Loaded/Type","红·灼印");Put("Commands/Film2/Loaded/Name","重钳");On("Commands/Film2/Loaded/Blue",false);On("Commands/Film2/Loaded/Red");
  RT.Find("Commands/Film2/Loaded/Type").GetComponent<Text>().color=new Color32(255,110,56,255);
  Put("Enemy1/Intent","重钳  38 伤 × 1");On("Enemy1/Strike");On("Enemy1/Guard",false);Put("Enemy2/Name","灯水母");Put("Enemy2/Intent","增亮  卷壳蟹盾 +18");On("Enemy2/Strike",false);On("Enemy2/Guard");
  Put("Enemy1/HP","132 / 132");Put("Enemy1/Shield","12");Put("Player/HP","185 / 185");Put("Player/Shield","60");
  for(int j=1;j<=5;j++)On("Player/Light"+j);
  Pick("Commands/Project");
 }
 static void Ring(bool wave,float time){
  On("Commands",false);On("Defence");Put("Round/Phase","敌方");
  On("Defence/Cue/Wave",wave);On("Defence/Cue/Strike",!wave);
  Put("Defence/Cue/Move",wave?"灯水母   /   环潮":"白幕鲸   /   鲸落三叠");
  Put("Defence/Cue/Count",wave?"第 1 / 1 拍":"第 2 / 3 拍");On("Defence/Cue/Beat2",!wave);On("Defence/Cue/Beat3",!wave);On("Defence/Cue/Beat2/Lit",!wave);
  On("Enemy2",false);Put("Enemy1/Name",wave?"灯水母":"白幕鲸");Put("Enemy1/Intent",wave?"环潮   23 伤 × 1":"鲸落三叠   18 伤 × 3");
  On("Enemy1/Guard",false);On("Enemy1/Wave",wave);On("Enemy1/Strike",!wave);
  Put("Enemy1/HP",wave?"98 / 98":"255 / 540");Put("Enemy1/Poise",wave?"4 / 4":"7 / 9");
  RT.Find("Enemy1/HealthFill").GetComponent<Image>().fillAmount=wave?1:255f/540;
  RT.Find("Enemy1/PoiseFill").GetComponent<Image>().fillAmount=wave?1:7f/9;
  if(wave)RT.Find("Defence/Contact/Closing").GetComponent<Image>().color=new Color32(67,245,229,255);
  Sample("Defence/Contact","Converge",time);
 }
 static void Sample(string path,string clip,float f){
  var g=path==""?obj:RT.Find(path).gameObject;
  var a=g.GetComponent<Animation>().GetClip(clip);if(!a)throw new Exception("clip "+clip);
  a.SampleAnimation(g,f*a.length);
 }
 static void Finish(){
  notes.Add("Failures "+failures+" | rays "+rays+" | texts "+fields);
  File.WriteAllLines(Out+"Checks.txt",notes);Debug.Log("PRINT "+notes.Last());
 }
 public static void Rebuild(){ PrintDesk.Make();Test(); }
 public static void Test(){
  Init();Size(1920,1080);
  foreach(var v in new[]{"Title:NewGame","Room:Stage1","Growth:Talent1","Prepare:Depart","Memory:Keep","Memories:Memory2","Ending:Back","Result:Next","Settings:Music","Confirm:Cancel","Dialogue:Next","Pause:Resume","BattleHUD:Commands/Draw"}){
   var pair=v.Split(':');string q=pair[0];Open(q,q=="BattleHUD"||q=="Result"?1:q=="Ending"?3:0);
   Pick(pair[1]);if(q=="Title")Pick("Continue",1);
   if(q=="Settings"){RT.Find("Assist").GetComponent<Toggle>().isOn=true;RT.Find("Calibration").GetComponent<Slider>().value=-150;Put("Calibration/Value","-150 ms");}
   if(q=="Dialogue")Put("Body","程澄想在天亮前修好十年前和姐姐拍的电影。\n鼠标或方向键选择，回车确认，Esc 返回或暂停。Tab 快进对白。放映室按 F1 重看说明。");
   if(q=="Growth"){On("Talent1/Owned");Put("Talent1/Effect","主动伤害每目标增加 +5");}
   Render(q,true,q=="Title");
   if(q=="Result"){On("Victory",false);On("Defeat");Pick("Retry");Put("Body","每次开场都会恢复全部生命。先用架盘稳住，截到胶片再放映。");Put("Reward","可调整成长后再战");Render("Defeat");}
  }
  Stress();Render("Mix",true,true);On("Tutorial");Put("Tutorial/Body","两张异色片可以一起放。先点主片，再点「叠映」或按 Tab。主副互换，效果也会变。回车才会消耗两张片。");Render("Tutorial");
  Open("BattleHUD",2);Ring(true,.35f);Render("Wave");
  Open("BattleHUD",3);Ring(false,.65f);Render("Strike");Ring(false,1);On("Feedback");On("Number");On("Notice");Put("Notice/Message","截取「鲸落三叠」  黄·漏光 · 3 段    淘汰「错拍双啄」");Put("Number/Value","灯水母 盾−18 −32\n卷壳蟹 盾−12 −32\n盾 +24");Render("Impact");
  Open("Changeover",-1);Sample("","Enter",.5f);Render("Mid",false);
  Size(1280,720);Open("BattleHUD",1);Stress();Render("Mix720",true,true);Open("Room");Pick("Stage2");Render("Room720");Open("Settings");Render("Settings720");
  Size(2560,1080);Open("Title");Pick("Exit");Render("TitleWide");Open("BattleHUD",2);Ring(true,.6f);Render("Wide");Open("Changeover",-1);Sample("","Return",.5f);Render("MidWide",false);
  Size(1280,960);Open("Room");Render("Room43");Open("BattleHUD",1);Stress();Render("Mix43");
  Size(1920,1080);Open("Ending",3);Put("Body","空白处传来一声笑。姐姐把半袋爆米花递过来，说，剩下的，我们现在补拍。");Put("Title","默片场");Render("EndingB");
  Open("Prepare");Put("Story","架盘能减轻伤害，还能截下来招。下一轮，选放映将它打回去。");Render("PrepLong");
  Open("BattleHUD",2);On("Tutorial");Put("Tutorial/Body","先选「架盘」，挨到这一下也能留下胶片。两环重合时，按 F 弹反，或按空格闪避。每招只留一张。");Render("FirstLesson");
  On("Tutorial",false);On("Commands/Film1/Loaded");On("Commands/Film1/Empty",false);On("Commands/Film1/Loaded/Blue");On("Commands/Film1/Loaded/Yellow",false);Put("Commands/Film1/Loaded/Type","蓝·回流");Put("Commands/Film1/Loaded/Name","票浪");Put("Commands/Film1/Loaded/Hits","1 段");RT.Find("Commands/Film1/Loaded/Type").GetComponent<Text>().color=new Color32(67,245,229,255);
  Put("Commands/Description","回流   卷壳蟹 血−18 势−1    自身盾 +30    光 2 → 1");On("Commands/Draw/Mark",false);On("Commands/Project/Mark");On("Commands/Film1/Mark");Pick("Commands/Film1");On("Enemy2/Red");Render("SingleBlue");
  Finish();
 }
}
