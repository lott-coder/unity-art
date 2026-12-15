// Offline art authoring. No custom MonoBehaviours or scripts in the asset packet.
using System;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using Object=UnityEngine.Object;
public static partial class RiverMount{
 const string F="Assets/Resources/RiverMotion/", Cl=F+"Clips/";
 static AnimationClip working;
 static string index;
 static void StartClip(string name,string host){
    string path=Cl+name+".anim";working=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
    if(!working){working=new AnimationClip();AssetDatabase.CreateAsset(working,path);}
    working.ClearCurves();working.frameRate=60;
    index+=name+"\t"+host+"\t";
 }
 static void Key(string path,Type kind,string attribute,params float[] keys){
    var curve=new AnimationCurve();
    for(int i=0;i<keys.Length;i+=2)curve.AddKey(keys[i],keys[i+1]);
    for(int i=0;i<curve.length;i++){
      AnimationUtility.SetKeyLeftTangentMode(curve,i,AnimationUtility.TangentMode.ClampedAuto);
      AnimationUtility.SetKeyRightTangentMode(curve,i,AnimationUtility.TangentMode.ClampedAuto);
    }
    AnimationUtility.SetEditorCurve(working,EditorCurveBinding.FloatCurve(path,kind,attribute),curve);
 }
 static void Finish(){
    var s=AnimationUtility.GetAnimationClipSettings(working);s.loopTime=false;s.stopTime=working.length;
    AnimationUtility.SetAnimationClipSettings(working,s);EditorUtility.SetDirty(working);
    index+=working.length.ToString("0.000")+"\t"+AnimationUtility.GetCurveBindings(working).Length+"\n";
 }
 static void X(string p,params float[] v){Key(p,typeof(RectTransform),"m_AnchoredPosition.x",v);}
 static void Y(string p,params float[] v){Key(p,typeof(RectTransform),"m_AnchoredPosition.y",v);}
 static void SX(string p,params float[] v){Key(p,typeof(RectTransform),"m_LocalScale.x",v);}
 static void SY(string p,params float[] v){Key(p,typeof(RectTransform),"m_LocalScale.y",v);}
 static void Zoom(string p,params float[] v){SX(p,v);SY(p,v);}
 static void Alpha(string p,params float[] v){Key(p,typeof(Image),"m_Color.a",v);}
 static void Txt(string p,params float[] v){Key(p,typeof(Text),"m_Color.a",v);}
 static void Fade(params float[] v){Key("",typeof(CanvasGroup),"m_Alpha",v);}
 static void Amount(string p,params float[] v){Key(p,typeof(Image),"m_FillAmount",v);}
 static void Fx(string n,float width,float height){
    root=Box(null,n,960,540,width,height);
    var cg=root.gameObject.AddComponent<CanvasGroup>();cg.interactable=false;cg.blocksRaycasts=false;
 }
 static void Pack(bool stretch=true){
    if(stretch)Full(root);
    if(!PrefabUtility.SaveAsPrefabAsset(root.gameObject,F+root.name+".prefab"))throw new Exception("FX "+root.name);
    Object.DestroyImmediate(root.gameObject);
 }
 static void Pin(RectTransform t,float x,float y,float dx=0,float dy=0){
    t.anchorMin=t.anchorMax=new Vector2(x,y);t.anchoredPosition=new Vector2(dx,dy);
 }
 static void CoreMotion(){
    Fx("FocusBrush",312,66);
    var swipe=Art(root,"Stroke","Nib",156,59,122,36);
    Pin(swipe.rectTransform,.5f,.08f);
    var cut=Art(root,"Trace","Rule",156,59,240,7);
    cut.rectTransform.anchorMin=new Vector2(.12f,.08f);cut.rectTransform.anchorMax=new Vector2(.88f,.08f);
    cut.rectTransform.sizeDelta=new Vector2(0,8);cut.rectTransform.anchoredPosition=Vector2.zero;
    Pack();
    StartClip("Focus","FocusBrush");
    X("Stroke",0,-57,.10f,12,.19f,56);SX("Trace",0,.05f,.12f,1,.23f,.99f);
    Fade(0,.7f,.07f,1,.16f,.86f,.23f,0);Finish();
    StartClip("Press","Button");SX("Label",0,1,.05f,.91f,.1167f,1.035f,.17f,1);
    SY("Label",0,1,.05f,.81f,.1167f,1.054f,.17f,1);Finish();
    StartClip("OpenPanel","Pause, Settings, Defeat, Load, Confirm");
    SX("Panel",0,.18f,.10f,.88f,.175f,1.025f,.23f,1);
    SY("Panel",0,.04f,.07f,.46f,.15f,.99f,.23f,1);
    SX("Panel/HeadingLine",0,.01f,.084f,.01f,.22f,1);Alpha("Veil",0,0,.19f,173f/255);Finish();
    StartClip("OpenFolio","Journal, Martial, Loadout, TravelMap");
    SY("Folio",0,.91f,.12f,1.01f,.19f,1);SX("Folio",0,.78f,.12f,.993f,.19f,1);
    Alpha("Veil",0,0,.15f,173f/255);Finish();
    StartClip("EnterSpeech","Dialogue, Choice");
    Y("Speech",0,-114,.11f,153,.148f,159,.19f,155.83333f);SX("Speech/Ground",0,.54f,.16f,1);Finish();
    StartClip("ChangeVoice","Dialogue, Choice");
    X("Speech/Speaker",0,-257,.115f,-240);Txt("Speech/Speaker",0,.2f,.08333f,1);
    Zoom("Speech/Lamp",0,.73f,.09f,1.16f,.18f,1);Txt("Speech/Body",0,.62f,.08333f,1);Finish();
    StartClip("ContinueLine","Dialogue, Choice");Y("Speech/Body",0,-27,.09f,-21.66667f);Txt("Speech/Body",0,.7f,.075f,1);Finish();
    StartClip("OpenChoice","Choice");
    X("Choices",0,-231,.12f,-294,.18f,-290.83333f);
    SX("Choices",0,.8f,.18f,1);Finish();
    StartClip("Lift","Loadout option");
    Y("Icon",0,1.25f,.1f,6.25f,.16f,5.25f);Zoom("Icon",0,1,.1f,1.12f,.16f,1.08f);Finish();
    StartClip("Marker","Waymark or EnemyPlate");
    SY("",0,.62f,.0833f,1.04f,.15f,1);SX("",0,.76f,.15f,1);Finish();
    Fx("DecisionSeal",500,100);
    var mark=Art(root,"Seal","Imprint",417,50,54,54);
    mark.rectTransform.localRotation=Quaternion.Euler(0,0,-9);
    Pin(mark.rectTransform,.916f,.71f);
    var ink=Art(root,"Print","Crest",417,50,64,64,"ffb858");
    Pin(ink.rectTransform,.916f,.71f);
    Pack();StartClip("Verdict","DecisionSeal");
    Fade(0,0,.05f,1,.29f,1);Zoom("Seal",0,1.47f,.1f,.87f,.15f,1.05f,.22f,1);
    Alpha("Print",0,0,.082f,0,.117f,1,.29f,0);Zoom("Print",0,.5f,.092f,.5f,.29f,1.45f);Finish();
 }
 static void StatusMotion(){
    Fx("DayNight",58,58);
    Art(root,"Dark","Disc",29,29,72,72);
    Art(root,"Glow","Glow",29,29,124,124);
    Art(root,"Sun","Sun",29,29,54,54);
    Art(root,"Moon","Moon",29,29,57,57);
    Art(root,"Lamp","Lantern",54,40,28,36);Pack();
    StartClip("Dusk","DayNight");
    Alpha("Sun",0,1,.18f,.8f,.32f,0,.62f,0);Y("Sun",0,0,.35f,-18);X("Sun",0,0,.35f,-12);
    Alpha("Moon",0,0,.19f,0,.39f,.86f,.62f,1);Y("Moon",0,-16,.19f,-16,.52f,0);X("Moon",0,13,.19f,13,.52f,0);
    Alpha("Lamp",0,0,.22f,0,.52f,1,.62f,1);Y("Lamp",0,5,.22f,4,.51f,-11,.62f,-10);
    Alpha("Glow",0,0,.16f,0,.45f,1,.62f,.23f);Fade(0,0,.035f,1,.575f,1,.62f,0);Finish();
    Fx("DamageTrail",156,20);
    var rem=Art(root,"Loss","Blood",78,10,156,20,"ffe8a6");Full(rem.rectTransform);
    rem.type=Image.Type.Filled;rem.fillMethod=Image.FillMethod.Horizontal;rem.fillOrigin=0;
    var shine=Art(root,"Ember",null,78,10,156,12,"ffd998");Full(shine.rectTransform);
    Pack();StartClip("Drain","DamageTrail");Amount("Loss",0,1,.1f,1,.385f,0);
    Alpha("Ember",0,.96f,.12f,.45f,.26f,0);Fade(0,1,.22f,.95f,.385f,0);Finish();
    Fx("Readiness",100,100);
    Art(root,"Pulse","Glow",50,50,165,165);
    var ring=Art(root,"Ring","Crest",50,50,111,111);
    ring.type=Image.Type.Filled;ring.fillMethod=Image.FillMethod.Radial360;ring.fillOrigin=2;
    Art(root,"Spark","GoldLeaf",85,20,27,27);
    Pack();
    StartClip("Charged","Readiness");Amount("Ring",0,.04f,.20f,1,.42f,1);
    Zoom("Ring",0,1.47f,.23f,1.12f,.31f,1.15f,.42f,1.12f);
    Alpha("Pulse",0,0,.22f,.43f,.42f,0);Zoom("Spark",0,0,.16f,0,.235f,1.22f,.42f,0);
    Fade(0,.3f,.09f,1,.31f,1,.42f,0);Finish();
    StartClip("Ready","Readiness");Amount("Ring",0,1,.32f,1);
    Alpha("Pulse",0,0,.08f,1,.33f,0);Zoom("Ring",0,.77f,.3f,1.11f);
    Zoom("Spark",0,.2f,.08f,1.27f,.25f,0);Fade(0,0,.08f,1,.32f,0);Finish();
 }

 static void JournalMotion(){
    Fx("Bookmark",60,90);
    var ribbon=Box(root,"Ribbon",30,45,60,90);
    Pin(ribbon,.88f,1,0,-26);
    Art(ribbon,"Tab","Cinnabar",30,42,54,88);
    Art(ribbon,"Head","GoldLeaf",30,14,21,21);
    T(ribbon,"New","新",30,47,39,40,29,milk,4,true);
    Art(ribbon,"End","Needle",30,75,22,12);Pack();
    StartClip("Unread","Bookmark");
    Y("Ribbon",0,28,.14f,-34,.22f,-25,.27f,-26);Fade(0,0,.06f,1,.27f,1);Finish();
    StartClip("Read","Bookmark");Y("Ribbon",0,-26,.048f,-30,.164f,18);
    Fade(0,1,.06f,.94f,.17f,0);Finish();
    Fx("TurningPage",1313,728);
    var mid=Box(root,"Fold",656.5f,364,608,661);
    mid.pivot=new Vector2(0,.5f);mid.anchoredPosition=Vector2.zero;
    Art(mid,"Face","Paper",304,330,608,661);
    Art(mid,"Edge","Frame",304,330,570,617,"9e714689");
    Art(mid,"River","Scroll",304,511,551,183,"ffffff9e");
    Art(mid,"Binding",null,10,330,12,635,"6c391956");
    for(int i=0;i<6;i++)Art(mid,"Ruling"+i,null,304,99+51*i,472,1.8f,"99583339");
    var sh=Art(mid,"Shadow",null,304,330,602,649,"281f12");
    Art(mid,"Rim",null,595,330,4,631,"fff0c9");
    Pack();StartClip("Turn","TurningPage");
    SX("Fold",0,1,.045f,.81f,.12f,.02f,.2f,-.86f,.27f,-1);SY("Fold",0,1,.12f,1.04f,.27f,1);
    Alpha("Fold/Shadow",0,.07f,.118f,.4f,.24f,0);
    Fade(0,.96f,.19f,1,.29f,0);Finish();
 }
 static void Voyage(){
    Fx("RouteProbe",230,64);
    Art(root,"Wave","Wake",-18,48,109,52,"9d381e");
    Art(root,"Pin","Compass",-18,25,36,36,"62371b");
    Pack();StartClip("Scout","RouteProbe");
    Zoom("Wave",0,.24f,.34f,1.27f);Y("Pin",0,-9,.12f,9,.34f,2);
    Fade(0,.44f,.09f,1,.20f,.83f,.34f,0);Finish();
    Fx("Voyage",940,627);
    var sk=Box(root,"Hull",470,314,100,90);
    Art(sk,"Foam","Wake",49,68,105,32);
    Art(sk,"Halo","Glow",75,35,98,98);
    Art(sk,"Boat","Skiff",50,46,91,91);Pack();
    Vector2[] qy={new Vector2(610,945),new Vector2(554,921),new Vector2(503,891),new Vector2(482,853),new Vector2(478,813)};
    Vector2[] qt={new Vector2(610,945),new Vector2(666,859),new Vector2(817,823),new Vector2(1026,776),new Vector2(1222,717),new Vector2(1197,650),new Vector2(1302,618)};
    Boat("SailQY",qy,.43f);Boat("SailQT",qt,.56f);
    Boat("SailYT",qy.Reverse().Concat(qt.Skip(1)).ToArray(),.84f);
    Fx("EquipToken",422,657);
    var tok=Box(root,"Token",211,328,86,86);
    Art(tok,"Trail","Glow",43,43,176,176);
    Art(tok,"Plate","Disc",43,43,73,73);Art(tok,"Stroke","Ring",43,43,75,75);
    Art(tok,"Icon","Spear",43,43,59,59);Pack();
    for(int i=0;i<4;i++){
       StartClip("Set"+new[]{"A","B","Ultimate","Mind"}[i],"EquipToken");
       float target=(394.5f-190-63*i)*5f/6;
       X("Token",0,48,.113f,-47,.23f,64,.32f,79);
       Y("Token",0,-105,.15f,(target-105)*.65f+33,.26f,target,.32f,target);
       Zoom("Token",0,.56f,.10f,1,.24f,.72f,.32f,.18f);
       Fade(0,.8f,.065f,1,.22f,1,.32f,0);Finish();
    }
 }
 static void Boat(string n,Vector2[] positions,float duration){
    StartClip(n,"Voyage");
    var x=new List<float>();var y=new List<float>();
    for(int i=0;i<positions.Length;i++){
       float t=i*duration/(positions.Length-1);
       x.Add(t);x.Add((positions[i].x-768)*940f/1536f);
       y.Add(t);y.Add((512-positions[i].y)*940f/1536f);
    }
    X("Hull",x.ToArray());Y("Hull",y.ToArray());
    Fade(0,0,.055f,1,duration-.07f,1,duration,0);
    SX("Hull/Foam",0,.5f,duration*.35f,1.24f,duration*.6f,.84f,duration*.9f,1.2f,duration,1);
    Finish();
 }
 static void EndMotion(){
    StartClip("Echoes","Epilogue");
    for(int i=0;i<3;i++){
       string path="Letters/"+new[]{"FerryEcho","RidgeEcho","PortEcho"}[i];
       float t=.04f+.175f*i, y=(540-467-130*i)*5f/6;
       Y(path,0,y-22,t,y-22,t+.25f,y);
       Txt(path+"/Body",0,0,t,0,t+.22f,1);
       Txt(path+"/Place",0,0,t,0,t+.15f,1);
       Alpha(path+"/EchoIcon",0,0,t,0,t+.155f,1);
       Alpha(path+"/Line",0,0,t,0,t+.21f,127f/255);
    }
    SX("Letters/Ripple",0,.2f,.44f,1);Finish();
    StartClip("TitleWave","Title");
    X("Front/Water",0,-17.5f,.66f,-12.5f,1.51f,-18.5f,2.4f,-17.5f);
    SX("Front/Water",0,1,1.05f,1.055f,2.4f,1);
    Y("River/Light",0,0,.81f,3,1.74f,-1,2.4f,0);
    SY("River/Reflection",0,1,1.17f,1.07f,2.4f,1);Finish();
 }
 public static void FinalMotion(){MotionAssets();PlaySamples();}
 public static void MotionAssets(){
    Assets();index="clip\ttarget\tseconds\tcurves\n";CoreMotion();StatusMotion();JournalMotion();Voyage();EndMotion();
    AssetDatabase.SaveAssets();AssetDatabase.Refresh();File.WriteAllText(folder+"Clips.tsv",index);Debug.Log("MOTION READY");
 }
}

