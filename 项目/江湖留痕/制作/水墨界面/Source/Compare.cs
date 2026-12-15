// Validation only: read the art packet in an isolated temporary copy with recorded Stage sources.
using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using River;
using Object=UnityEngine.Object;
public static partial class RiverMount{
 static Camera view;
 static Stage town;
 static Chapter chapter;
 static RawImage preview;
 static RenderTexture townRT;
 static void World(Page p,bool night){
    chapter.j.night=night;chapter.page=p;chapter.clock=2.62f;chapter.age=2.62f;
    chapter.fight=p==Page.Fight?new Battle(Encounter.Deck,chapter.j,Town.Deck,c=>{}):null;
    if(chapter.fight!=null){chapter.fight.stroke=.092f;chapter.fight.move=Move.Sword;}
    town.Draw(chapter,1f);view.Render();
    Graphics.Blit(townRT,preview.texture as RenderTexture,view.GetComponent<Lens>().wash);
 }
 static GameObject Put(string name){
   var o=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(R+name+".prefab"),canvas.transform,false);
   var b=o.GetComponentInChildren<Button>();if(b)es.SetSelectedGameObject(b.gameObject);
   return o;
 }
 static void Change(GameObject o,string n,string v){o.GetComponentsInChildren<Text>(true).First(t=>t.name==n).text=v;}
 static void SetupWorld(){
   Init(1600,900);
   canvas.transform.GetChild(0).gameObject.SetActive(false);
   var plate=Box(canvas.transform,"Rehearsal",0,0,1600,900);Full(plate);
   preview=plate.gameObject.AddComponent<RawImage>();preview.raycastTarget=false;
   view=new GameObject("Background",typeof(Camera),typeof(Lens)).GetComponent<Camera>();view.cullingMask=1;view.enabled=false;
   view.targetTexture=townRT=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32);
   preview.texture=RenderTexture.GetTemporary(w,h,0,RenderTextureFormat.ARGB32);
   var rootTown=new GameObject("Snapshot");
   town=new Stage(rootTown.transform,view);chapter=new Chapter(new Archive("no_save_qa"),x=>{});
 }
 static void FieldProof(){
   SetupWorld();
   World(Page.Walk,true);
   var o=Put("HUD");
   o.transform.Find("ActionBand").gameObject.SetActive(false);
   Change(o,"AssistTime","聚敌");o.GetComponentsInChildren<Image>().First(i=>i.name=="Cooldown").fillAmount=0;
   var mark=Put("Waymark");var m=(RectTransform)mark.transform;
   m.anchoredPosition=new Vector2(333,140);Change(mark,"Label","燕九  ·  擂台");
   Shot("QidengNight");
   World(Page.Walk,false);Change(o,"TimeName","昼");Change(o,"Objective","往西去浅滩救人，或换夜探访");
   o.GetComponentsInChildren<Image>().First(i=>i.name=="Clock").sprite=S("Sun");
   Change(mark,"Label","浅滩  ·  阿芦");m.anchoredPosition=new Vector2(-554,127);Shot("QidengDay");
   Object.DestroyImmediate(mark);
   Object.DestroyImmediate(o);
   World(Page.Fight,true);o=Put("HUD");o.GetComponentsInChildren<Image>().First(i=>i.name=="Weapon").sprite=S("Saber");Change(o,"WeaponName","刀");
   o.transform.Find("PromptBand").gameObject.SetActive(false);o.transform.Find("Route").gameObject.SetActive(false);
   Change(o,"Action","横澜    ·    5 连击");Change(o,"Location","残船  ·  夺回渡册");Change(o,"Hint","左键  剑追击        右键  刀横扫        换招接势，满势出绝招");
   foreach(string n in new[]{"TimeLabel","TimeKey","KeyCap"})o.transform.Find("Time/"+n).gameObject.SetActive(false);
   var e=Put("EnemyPlate");
   var actor=chapter.fight.enemies.First(f=>f.boss);
   Vector3 pt=view.WorldToViewportPoint(Town.World(actor.pos,3.38f));
   ((RectTransform)e.transform).anchoredPosition=new Vector2((pt.x-.5f)*1600,(pt.y-.5f)*900);
   Shot("DeckFight");Object.DestroyImmediate(e);Object.DestroyImmediate(o);
   World(Page.Tale,true);o=Put("Dialogue");Shot("DeckDialogue");Object.DestroyImmediate(o);
   World(Page.Decision,true);o=Put("Choice");Shot("DeckChoice");Object.DestroyImmediate(o);
   World(Page.Walk,true);o=Put("Learn");
   var c=o.GetComponent<Animator>().runtimeAnimatorController.animationClips[0];
   string frames=Path.GetFullPath("frames");Directory.CreateDirectory(frames);
   for(int k=0;k<=51;k++){
      c.SampleAnimation(o,k/30f);
      Draw();File.WriteAllBytes(Path.Combine(frames,k.ToString("000")+".jpg"),frame.EncodeToJPG(96));
   }
   Object.DestroyImmediate(o);
   o=Put("Title");var b=o.GetComponentsInChildren<Button>();
   es.SetSelectedGameObject(b[2].gameObject);Shot("ReturnSettings");
   var rt0=b[2].transform.position;
   // One variable: same event and label, with a plain background on Selected.
   var state=b[2].spriteState;var simple=state;simple.selectedSprite=AssetDatabase.LoadAssetAtPath<Sprite>(A+"Rest.png");
   es.SetSelectedGameObject(null);b[2].spriteState=simple;es.SetSelectedGameObject(b[2].gameObject);
   Shot("SelectionPlain");es.SetSelectedGameObject(null);b[2].spriteState=state;es.SetSelectedGameObject(b[2].gameObject);
   Shot("SelectionLamp");
   for(int k=0;k<8;k++){
      o.SetActive(false);var settings=Put("Settings");Draw();
      es.SetSelectedGameObject(null);Object.DestroyImmediate(settings);o.SetActive(true);
      es.SetSelectedGameObject(b[2].gameObject);Draw();
      if(b[2].image.overrideSprite.name!="Focus"||rt0!=b[2].transform.position||b.Count(v=>v.image.overrideSprite.name=="Focus")!=1)throw new Exception("Return "+k);
   }
   File.WriteAllText(folder+"Return.txt","Unity 2021.3.53f1 1600x900. Synchronous harness: Title.Settings -> Settings.Volume -> Title.Settings. 8 returns, one Focus and position unchanged. No game driver.");
   c=o.GetComponent<Animator>().runtimeAnimatorController.animationClips[0];
   for(int k=0;k<=96;k++){
      c.SampleAnimation(o,k/20f);
      Draw();File.WriteAllBytes(Path.Combine(frames,"river"+k.ToString("000")+".jpg"),frame.EncodeToJPG(95));
   }
   RenderTexture.ReleaseTemporary((RenderTexture)preview.texture);view.targetTexture=null;RenderTexture.ReleaseTemporary(townRT);Clear();
 }
 public static void Verify(){Build();Preview();FieldProof();Debug.Log("RIVER SCENE DONE");}
}

