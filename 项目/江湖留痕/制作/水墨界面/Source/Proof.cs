using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEngine.UI;
using UnityEngine.EventSystems;
using Object=UnityEngine.Object;
public static partial class RiverMount{
 static Camera cam;static RenderTexture rt;static Canvas canvas;static GraphicRaycaster ray;static EventSystem es;
 static Texture2D frame;static string evidence="";static int w,h;
 static void Init(int width,int height){
   w=width;h=height;cam=new GameObject("QA",typeof(Camera)).GetComponent<Camera>();cam.orthographic=true;
   cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=C("a0bdb8");cam.cullingMask=1<<5;
   rt=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);
   cam.targetTexture=rt;frame=new Texture2D(w,h,TextureFormat.RGB24,false);
   canvas=Box(null,"Canvas",0,0,1600,900).gameObject.AddComponent<Canvas>();canvas.renderMode=RenderMode.ScreenSpaceCamera;canvas.worldCamera=cam;canvas.planeDistance=10;
   canvas.scaleFactor=Mathf.Min(w/1600f,h/900f);
   ray=canvas.gameObject.AddComponent<GraphicRaycaster>();es=new GameObject("Input",typeof(EventSystem)).GetComponent<EventSystem>();
   var bg=Art(canvas.transform,"Example","Crossing",0,0,1600,900);Full(bg.rectTransform);
   Canvas.ForceUpdateCanvases();
 }
 static void Clear(){
    cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);
    Object.DestroyImmediate(frame);Object.DestroyImmediate(canvas.gameObject);Object.DestroyImmediate(cam.gameObject);Object.DestroyImmediate(es.gameObject);
 }
 static void Draw(){Canvas.ForceUpdateCanvases();cam.Render();RenderTexture.active=rt;frame.ReadPixels(new Rect(0,0,w,h),0,0);frame.Apply();RenderTexture.active=null;}
 static void Shot(string name){Draw();File.WriteAllBytes(folder+name+".jpg",frame.EncodeToJPG(94));}
 static void CheckPage(string name,bool full){
    var pf=AssetDatabase.LoadAssetAtPath<GameObject>(R+name+".prefab");
    var go=Object.Instantiate(pf,canvas.transform,false);
    var buttons=go.GetComponentsInChildren<Button>();
    var tx=go.GetComponentsInChildren<Text>();
    var imgs=go.GetComponentsInChildren<Image>();
    foreach(var comp in go.GetComponentsInChildren<Component>(true))if(!comp)throw new Exception("null "+name);
    foreach(var im in imgs)if(!im.sprite&&im.name!="Veil"&&im.name!="Spine"&&im.name!="Line"&&im.name!="Tide")evidence+="Null sprite "+im.name+"\n";
    var pe=new PointerEventData(es){button=PointerEventData.InputButton.Left};
    if(buttons.Length>0){
        if(name=="Title")buttons[0].interactable=false;
        es.SetSelectedGameObject(buttons[name=="Title"?1:0].gameObject);
    }
    var an=go.GetComponent<Animator>();
    AnimationClip c=null;
    if(an){
       c=an.runtimeAnimatorController.animationClips[0];
       c.SampleAnimation(go,.8f);
       evidence+="clip="+c.name+" length="+c.length+" loop="+c.isLooping+"\n";
    }
    Draw();
    string key=name+(full?"":"_"+w+"x"+h);
    Shot(key);
    evidence+=key+" children="+go.GetComponentsInChildren<RectTransform>().Length+" buttons="+buttons.Length+" texts="+tx.Length+" images="+imgs.Length+"\n";
    foreach(var t in tx){
      if(!t.font)throw new Exception(name);
      foreach(char ch in t.text.Distinct())if(!char.IsWhiteSpace(ch)&&!t.font.HasCharacter(ch))evidence+="missing glyph "+t.font.name+" "+ch+" "+t.name+"\n";
      if(t.cachedTextGenerator.characterCountVisible<t.text.Length)evidence+="Clipped? "+key+"."+t.name+" "+t.cachedTextGenerator.characterCountVisible+"/"+t.text.Length+" "+t.text+"\n";
    }
    foreach(var b in buttons){
      var hits=new List<RaycastResult>();pe.position=RectTransformUtility.WorldToScreenPoint(cam,b.transform.position);
      ray.Raycast(pe,hits);
      evidence+="  "+b.name+" "+pe.position+" hit="+(hits.Count>0?hits[0].gameObject.name:"none")+" sprite="+b.image.overrideSprite.name+"\n";
    }
    if(name=="Title"&&full){
      var b=buttons[2];es.SetSelectedGameObject(null);b.OnPointerEnter(pe);Shot("TitleHover");
      evidence+="over="+b.image.overrideSprite.name;
      b.OnPointerDown(pe);Shot("TitlePress");evidence+=" down="+b.image.overrideSprite.name;
      b.OnPointerUp(pe);b.OnPointerExit(pe);es.SetSelectedGameObject(null);evidence+=" exit="+b.image.overrideSprite.name+"\n";
      for(int k=0;k<15;k++){
        es.SetSelectedGameObject(buttons[k%3+1].gameObject);
        if(buttons.Count(v=>v.image.overrideSprite.name=="Focus")!=1)throw new Exception("not one selection");
      }
      b.interactable=false;evidence+="disabled="+b.image.overrideSprite.name+"\n";
    }
    if(name=="HUD"&&full){
      void TextValue(string id,string v){tx.First(t=>t.name==id).text=v;}
      TextValue("Location","残船 · 夺回渡册");TextValue("TimeName","天明");TextValue("WeaponName","长枪");TextValue("TimeKey","LS");
      TextValue("FlyKey","B");TextValue("SaberKey","Y");TextValue("SwordKey","X");TextValue("UltimateKey","RB");TextValue("AssistKey","LB");
      TextValue("Hint","左摇杆  移动      A  交谈      View  游记      Menu  暂停");TextValue("AssistTime","聚敌");
      TextValue("HealthValue","1/100");TextValue("EnergyValue","100/100");TextValue("Action","阿芦  ·  一桨助阵");TextValue("Objective","轻重换招接势，满势出绝招");
      imgs.First(i=>i.name=="Health").fillAmount=.01f;imgs.First(i=>i.name=="Energy").fillAmount=1;
      imgs.First(i=>i.name=="Clock").sprite=S("Sun");imgs.First(i=>i.name=="Weapon").sprite=S("Spear");imgs.First(i=>i.name=="Cooldown").fillAmount=0;
      go.transform.Find("PromptBand").gameObject.SetActive(false);
      canvas.transform.GetChild(0).gameObject.SetActive(false);cam.backgroundColor=C("ededde");Shot("HUDPad");canvas.transform.GetChild(0).gameObject.SetActive(true);
    }
    if(name=="Journal"&&full){
      tx.First(t=>t.name=="Record").text="沈照亲悬招魂灯，灯上是她的真名。\n浅滩解围，阿芦带路并持桨助阵。\n看清灯路，轻功可在空中转向两次。\n燕九指路，绝招已化为回风卷江。\n击退封七，取回藏有生还者的渡册。\n灯市传讯，母女重聚，得春水回息。\n次日已回访。旧友仍在，奇遇可补。\n后续去向    雁回岭   /   听潮埠";
      Shot("LongJournal");var t1=tx.First(t=>t.name=="Record");evidence+="Journal long="+t1.cachedTextGenerator.characterCountVisible+"/"+t1.text.Length+"\n";
    }
    if(name=="Dialogue"&&full){
      var t=tx.First(o=>o.name=="Body");t.text=string.Concat(Enumerable.Repeat("她点起最后一盏招魂灯，告诉娘亲自己还活着。",6));
      Shot("LongDialogue");evidence+="Dialogue long="+t.cachedTextGenerator.characterCountVisible+"/"+t.text.Length+"\n";
    }
    if(name=="Learn"&&full){
       foreach(int k in new[]{0,9,14,19,25,32,60,92,102}){c.SampleAnimation(go,k/60f);Shot("Ink"+k);}
    }
    es.SetSelectedGameObject(null);Object.DestroyImmediate(go);
 }
 public static void Preview(){
    Directory.CreateDirectory(folder);
    Init(1920,1080);foreach(string n in names)CheckPage(n,true);Clear();
    Init(1280,720);foreach(string n in names)CheckPage(n,false);Clear();
    Init(2560,1080);foreach(string n in new[]{"Title","Choice","HUD","Journal"})CheckPage(n,false);Clear();
    Init(1280,960);foreach(string n in new[]{"Title","HUD","Journal"})CheckPage(n,false);Clear();
    File.WriteAllText(folder+"Checks.txt",evidence);
    Debug.Log("RIVER PROOF DONE");
 }
}

