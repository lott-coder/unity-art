// Read the same game prefab and the seven data rows, then exercise the native controls and clips.
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using R=UnityEngine.RectTransform;
using Object=UnityEngine.Object;
public partial class Bind{
 [Serializable] class Ins{public int id; public string title,site,body;}
 [Serializable] class Seven{public Ins[] rows;}
 static void Word(R b,string path,string value){b.Find(path).GetComponent<Text>().text=value;}
 static void Fate(R b,int j){
  Toggle(b,"Stay",j==0);Toggle(b,"Sea",j==1);
  if(b.name=="BellConfirm"){
   Word(b,"Heading",j==0?"将丧钟留在王都？":"将丧钟送往黑海？");
   Word(b,"Body",effects[j]+"\n"+codas[j]);
   Word(b,"Warning","本轮结局将定为「"+endingNames[j]+"」，无法再改选。");
   Word(b,"Confirm/Label",endingNames[j]);
  }else if(b.name=="Afterword"){
   Word(b,"Heading",endingNames[j]);Word(b,"Body",codas[j]);
  }
 }
 static void Land(R h,string k,string txt){
  var t=(R)h.Find("Terrain");t.gameObject.SetActive(true);
  foreach(string n in new[]{"High","Dry","Low"})Toggle(t,n,n==k);
  Word(t,"Label",txt);
 }
 static void River(int frame){
  var file=Path.Combine(Path.GetDirectoryName(Environment.GetEnvironmentVariable("PALL_BG")),"River_"+frame.ToString("00")+".jpg");
  var field=root.Find("Board").GetComponent<RawImage>();
  if(!((Texture2D)field.texture).LoadImage(File.ReadAllBytes(file)))throw new Exception(file);
  field.SetMaterialDirty();
 }
 public static void VerifyToll(){
  if(!AssetDatabase.LoadAssetAtPath<GameObject>(U+"ProcessionUI.prefab").transform.Find("Passage"))AddToll();
  if(Environment.GetEnvironmentVariable("PALL_CAP")=="1")ConstrainCaptions();
  output=Environment.GetEnvironmentVariable("PALL_OUT");
  root=(R)Object.Instantiate(Resources.Load<GameObject>("Procession/UI/ProcessionUI")).transform;
  es=new GameObject("EventSystem").AddComponent<EventSystem>();
  lens=new GameObject("Lens").AddComponent<Camera>();lens.clearFlags=CameraClearFlags.SolidColor;
  lens.backgroundColor=C("302b30");lens.orthographic=true;lens.transform.position=new Vector3(0,0,-100);
  canvas=root.GetComponent<Canvas>();root.GetComponent<CanvasScaler>().enabled=false;
  canvas.renderMode=RenderMode.WorldSpace;canvas.worldCamera=lens;root.position=Vector3.zero;root.localScale=Vector3.one;
  Size(1920,1080);
  int total=0;
  foreach(var a in root.GetComponentsInChildren<Animator>(true)){
   a.enabled=false;
   foreach(var clip in a.runtimeAnimatorController.animationClips)
    foreach(var curve in AnimationUtility.GetCurveBindings(clip)){
     if(!AnimationUtility.GetAnimatedObject(a.gameObject,curve))throw new Exception("Broken curve "+clip.name+" "+curve.path);
     total++;
    }
  }
  checks.Add("Channels "+total);
  var bg=new Texture2D(2,2);string src=Environment.GetEnvironmentVariable("PALL_BG");
  bg.LoadImage(File.ReadAllBytes(src));
  var scenic=Box(root,"Board",0,0,0,0);Stretch(scenic);scenic.SetAsFirstSibling();
  var im=scenic.gameObject.AddComponent<RawImage>();im.texture=bg;im.raycastTarget=false;
  im.uvRect=src.EndsWith("Procession.png")?new Rect(.116f,.414f,.768f,.582f):new Rect(0,0,1,1);
  string[] extra={"Passage/Enter","Sluice/Cancel","BellChoice/Stay","BellConfirm/Cancel","Ending/Skip","Afterword/Replay"};
  foreach(string k in keys.Concat(extra)){
   R b=Open(k);
   if(k.Contains("Chapter")||k.Contains("Passage"))River(2);
   if(k.Contains("Sluice"))River(15);
   if(k.Contains("BellChoice"))River(23);
   if(k.Contains("Ending"))River(25);
   if(extra.Contains(k)||k=="Chapter/Continue"||k=="Confirm/Cancel")Capture(b.name,true);
   else{Canvas.ForceUpdateCanvases();lens.Render();Canvas.ForceUpdateCanvases();lens.Render();}
   Checks(b);
  }
  Size(1280,720);
  var pause=Open("Pause/Resume");
  Word(pause,"Art","法杖   ·   挽星     /     遗烬 99999999   待回收 99999999");
  Word(pause,"Location","王陵  ·  日棺祭场");
  Word(pause,"Effect","留下一枚迟发星火，再按战技可立即引爆。");
  Capture("PauseLong",true);
  var rest=Open("Rest/Grow");
  Word(rest,"Summary","休整恢复生命、耐力和 4 瓶药，普通敌人复起。\n奥铎 · 亵渎     待回收 99999999 遗烬");
  Capture("RestLong",true);
  var purchase=Open("Confirm/Cancel");
  var txts=new[]{"Heading","Body","Warning","Confirm/Label"};
  var oldText=txts.Select(z=>purchase.Find(z).GetComponent<Text>().text).ToArray();
  Word(purchase,"Heading","添薪  ·  体魄");Word(purchase,"Body","120 → 128    ·    消耗 175 遗烬");
  Word(purchase,"Warning","三项共用六次添薪。确认后剩余 99999999 遗烬。");
  Word(purchase,"Confirm/Label","确认添薪");Capture("Purchase",true);
  if(purchase.Find("Cancel/Label").GetComponent<Text>().text!="取消")throw new Exception("Purchase cancel");
  for(int t=0;t<4;t++)Word(purchase,txts[t],oldText[t]);
  checks.Add("REUSE Confirm for restart and growth");
  River(23);
  var choice=Open("BellChoice/Sea");
  Word(choice,"Hint","十字键  比较       A  查看后果       B  暂不决定");
  Capture("Choice720",true);
  var confirm=Open("BellConfirm/Cancel");Fate(confirm,1);
  Word(confirm,"Hint","十字键  选择       A  确定       B  返回");
  Capture("Sea720",true);
  River(27);
  var replay=Open("Afterword/Roam");Fate(replay,1);Capture("AfterSea",true);
  var film=Open("Ending/Skip");
  Word(film,"Label","丧钟随日棺入海。活人留在城里。");Word(film,"Hint","A");Capture("EndSea",true);
  Size(960,720);im.uvRect=new Rect(.125f,0,.75f,1);
  Word(film,"Label","丧钟随日棺沉入黑海。往后，活人便在城里听潮水。");
  Capture("End43",true);
  RectTransform sub=(R)film.Find("Label"),key=(R)film.Find("Hint"),skip=(R)film.Find("Skip");
  if(sub.position.x+sub.rect.xMax>=key.position.x+key.rect.xMin||key.position.x+key.rect.xMax>=skip.position.x+skip.rect.xMin)throw new Exception("Skip overlap");
  checks.Add("CAPTION 4:3 label / hint / skip disjoint");
  Size(1280,720);
  im.uvRect=new Rect(0,0,1,1);River(2);
  var notes=JsonUtility.FromJson<Seven>("{\"rows\":"+File.ReadAllText(Path.Combine(Application.dataPath,"../Notes.json"))+"}");
  if(notes.rows.Length!=7)throw new Exception("Notes count");
  var inscription=Open("Inscription/Back");
  foreach(var n in notes.rows){
   if(n.id==7)River(23);
   Word(inscription,"Hint",n.id%2==1?"A 或 B  合上":"E 或 Esc  合上");
   Word(inscription,"Site",n.site);Word(inscription,"Heading",n.title);Word(inscription,"Body",n.body);
   Capture("Note"+n.id,true);checks.Add("NOTE "+n.id+" "+n.title);
  }
  River(12);
  var h=Open("HUD");Toggle(h,"Step");Toggle(h,"Objective");
  Word(h,"Objective/Label","击败摆渡人，打开水闸");Word(h,"Step/Label","墓河即将涨水");
  Land(h,"Low","低滩 · 当心步震");Capture("Ford",true);
  River(14);Toggle(h,"Elite");
  Land(h,"High","高台 · 稳固");Word(h,"Step/Label","石台庇护");Capture("Platform",true);
  River(18);
  Toggle(h,"Step",false);Toggle(h,"Elite",false);Land(h,"Dry","墓河已退水");
  Word(h,"Objective/Label","穿过河床，前往日棺");Toggle(h,"Toast");Word(h,"Toast/Label","水闸已开，石路重现");Capture("Drained",true);
  River(21);foreach(string n in new[]{"Terrain","Toast","Objective","Gear/Sword"})Toggle(h,n,false);
  foreach(string n in new[]{"Step","Boss","Lock","Gear/Staff","Star","Boss/EnemyStar"})Toggle(h,n);
  Word(h,"Gear/Weapon","法杖");Word(h,"Gear/Art","挽星");Word(h,"Boss/Name","守誓者·无昼");
  Word(h,"Step/Label","巨人即将落足");h.Find("Boss/HP").GetComponent<Image>().fillAmount=.41f;
  Capture("Stars",true);Toggle(h,"Follow");
  foreach(string k in new[]{"Borrow","Boss/Borrow","Boss/Break"})Toggle(h,k);
  Word(h,"Boss/Break","破势");Capture("Simultaneous",true);Toggle(h,"Follow",false);Toggle(h,"Boss/EnemyStar",false);
  foreach(string k in new[]{"Borrow","Boss/Borrow","Boss/Break"})Toggle(h,k);
  Word(h,"Boss/Break","重砸");Capture("Both720",true);
  Size(960,540);Capture("Both540",true);
  Toggle(h,"Borrow",false);Capture("Opponent",true);Toggle(h,"Borrow");Toggle(h,"Boss/Borrow",false);Toggle(h,"Boss/Break",false);Capture("Player",true);
  River(23);Size(1280,960);im.uvRect=new Rect(.125f,0,.75f,1);Open("BellChoice/Sea");Capture("Choice43",true);
  Size(2520,1080);im.uvRect=new Rect(0,5f/42f,1,16f/21f);Open("BellConfirm/Cancel");Capture("ConfirmWide",true);im.uvRect=new Rect(0,0,1,1);
  Size(1280,720);
  for(int j=0;j<2;j++){
   var b=Open("BellConfirm/Cancel");Fate(b,j);var mark=(R)b.Find(fates[j]);
   foreach(float t in new[]{.045f,.159f,.251f,.341f}){
    Sample(b,"Enter",t);Vector2 pos=mark.anchoredPosition;float sc=mark.localScale.x;
    Sample(b,"Enter",t+.03f);Sample(b,"Enter",t);
    if(Vector2.Distance(mark.anchoredPosition,pos)>.01f||Mathf.Abs(sc-mark.localScale.x)>.001f)throw new Exception("Interrupted");
    Sample(b,"Enter",.42f);if(Vector2.Distance(mark.anchoredPosition,new Vector2(0,291))>.05f)throw new Exception("Handoff");
    Sample(b,"Return",.27f);if(Vector2.Distance(mark.anchoredPosition,new Vector2((j*2-1)*411,79))>.05f)throw new Exception("Return");
    checks.Add("REVERSE "+j+" "+t+" ok");
   }
   var under=(R)root.Find("BellChoice");under.gameObject.SetActive(true);
   under.GetComponent<CanvasGroup>().blocksRaycasts=false;
   under.GetComponent<CanvasGroup>().interactable=false;
   Toggle(under,fates[j]+"/Icon",false);
   Sample(b,"Enter",.155f);Capture("Transfer"+j);
   Toggle(b,fates[j],false);Capture("Absent"+j);Toggle(b,fates[j]);
   Sample(b,"Enter",.42f);
   var pd=new PointerEventData(es){position=lens.WorldToScreenPoint(b.Find("Confirm").position)};
   var hits=new System.Collections.Generic.List<RaycastResult>();
   root.GetComponent<GraphicRaycaster>().Raycast(pd,hits);
   if(!hits.Any()||hits[0].gameObject!=b.Find("Confirm").gameObject||hits.Any(x=>x.gameObject.transform.IsChildOf(under)))throw new Exception("Modal click through");
   checks.Add("MODAL "+fates[j]+" blocked underlying choice");
   Toggle(under,fates[j]+"/Icon");
   under.GetComponent<CanvasGroup>().blocksRaycasts=true;
   under.GetComponent<CanvasGroup>().interactable=true;
   under.gameObject.SetActive(false);
  }
  if(Environment.GetEnvironmentVariable("PALL_REEL")=="1")TollReel();
  File.WriteAllLines(Path.Combine(output,"Checks.txt"),checks);
  if(checks.Count(q=>q.StartsWith("HIT "))!=56||checks.Any(q=>new[]{"MISS ","BAD ","CLIP ","MISSING "}.Any(e=>q.StartsWith(e))))throw new Exception("Read Checks.txt");
  Debug.Log("TOLL COMPLETE");
 }
 static void TollReel(){
  string still=output;output=Directory.GetParent(Application.dataPath).Parent.FullName+"/BellReel";
  Directory.CreateDirectory(output);
  var choice=Open("BellChoice/Stay");var card=(R)root.Find("BellConfirm");
  var film=(R)root.Find("Ending");var after=(R)root.Find("Afterword");var clear=(R)root.Find("Confirm");
  var down=new PointerEventData(es){button=PointerEventData.InputButton.Left};
  Word(choice,"Hint","← →  比较       E  查看后果       Esc  暂不决定");
  Word(card,"Hint","← →  选择       E  确定       Esc  取消");
  Word(film,"Hint","E");Word(film,"Label","丧钟随日棺入海。活人留在城里。");
  Fate(after,1);
  Button last=null;
  for(int i=0;i<420;i++){
   bool first=i>=63&&i<125,second=i>=159&&i<232,modal=first||second;
   bool ending=i>=232&&i<297,post=i>=297,overwrite=i>=362&&i<405;
   bool exit=first&&i>=116,ret=overwrite&&i>=400;
   bool press=(i>=59&&i<63)||(i>=112&&i<116)||(i>=155&&i<159)||(i>=226&&i<232)||(i>=287&&i<291)||(i>=358&&i<362)||(i>=396&&i<400);
   if(i==232)River(27);
   if(last!=null&&!press){last.OnPointerUp(down);last=null;}
   choice.gameObject.SetActive(i<232);card.gameObject.SetActive(modal);
   film.gameObject.SetActive(ending);after.gameObject.SetActive(post);clear.gameObject.SetActive(overwrite);
   choice.GetComponent<CanvasGroup>().blocksRaycasts=!modal;
   after.GetComponent<CanvasGroup>().blocksRaycasts=!overwrite;
   Toggle(choice,"Stay/Icon",!first);Toggle(choice,"Sea/Icon",!second);
   if(i<232)Sample(choice,"Enter",Mathf.Min(.33f,i/30f));
   if(modal){
    if(i==63||i==159)Fate(card,first?0:1);
    Sample(card,exit?"Return":"Enter",exit?(i-116)/30f:Mathf.Min(.42f,(i-(first?63:159))/30f));
   }
   if(ending)Sample(film,i<291?"Enter":"Return",i<291?Mathf.Min(.56f,(i-232)/30f):(i-291)/30f);
   if(post)Sample(after,"Enter",Mathf.Min(.45f,(i-297)/30f));
   if(overwrite)Sample(clear,ret?"Return":"Enter",ret?(i-400)/30f:Mathf.Min(.23f,(i-362)/30f));
   var page=overwrite?clear:post?after:ending?film:modal?card:choice;
   var key=overwrite?"Cancel":post?(i<327?"Roam":i<345?"Replay":"NewGame"):ending?"Skip":modal?(i<205?"Cancel":"Confirm"):i>=136||i>=29&&i<45?"Sea":"Stay";
   var focus=page.Find(key).GetComponent<Button>();
   es.SetSelectedGameObject(focus.gameObject);
   if(press&&last==null){focus.OnPointerDown(down);last=focus;}
   int count=root.GetComponentsInChildren<Button>().Count(o=>o.image.overrideSprite==o.spriteState.selectedSprite||o.image.overrideSprite==o.spriteState.pressedSprite);
   if(count!=1)throw new Exception("Focus count "+count+" frame "+i);
   Capture("B"+i.ToString("000"));
  }
  checks.Add("REEL 420 samples at 30 fps, single focus or press per frame");
  output=still;
 }
}
