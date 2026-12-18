using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
using UnityEngine.EventSystems;
using T=UnityEngine.RectTransform;
using O=UnityEngine.Object;
public partial class Booth{
 static Camera cam;static RenderTexture rt;static EventSystem ev;
 static string result;static int rays,fields,frames;static List<string> errors=new List<string>();
 static void Check(bool x,string msg){if(!x)errors.Add("FAIL "+msg);}
 static void Open(){
 Tables();root=O.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(U+"BackbeatUI.prefab"));root.GetComponent<CanvasScaler>().enabled=false;
 cam=new GameObject("Booth camera").AddComponent<Camera>();cam.orthographic=true;cam.cullingMask=1<<5;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Col("22253C");
 ev=new GameObject("Proof EventSystem").AddComponent<EventSystem>();result=dir;Size(1280,720);}
 static void Size(int w,int h){
 if(rt){cam.targetTexture=null;O.DestroyImmediate(rt);}
 rt=new RenderTexture(w,h,24);rt.antiAliasing=2;cam.targetTexture=rt;
 var canvas=root.GetComponent<Canvas>();canvas.renderMode=RenderMode.ScreenSpaceCamera;canvas.worldCamera=cam;canvas.planeDistance=10;canvas.scaleFactor=Mathf.Min(w/1920f,h/1080f);Canvas.ForceUpdateCanvases();}
 static void On(string p,bool v=true)=>F(p).gameObject.SetActive(v);
 static void Set(string p,string value)=>F(p).GetComponent<Text>().text=value;
 static void Dye(string p,string color)=>F(p).GetComponent<Graphic>().color=Col(color);
 static void Icon(string p,string key)=>F(p).GetComponent<Image>().sprite=S(key);
 static void Show(string p){foreach(T r in root.transform)r.gameObject.SetActive(r.name==p);}
 static Dictionary<string,AnimationClip> animation=new Dictionary<string,AnimationClip>();
 static void Play(string p,string clip,float t=8){
 if(!animation.TryGetValue(clip,out var c))animation[clip]=c=C(clip);
 c.SampleAnimation(F(p).gameObject,Mathf.Clamp(t,0,c.length));}
 static void Frame(string key,bool audit=true,bool write=true){
 Canvas.ForceUpdateCanvases();cam.Render();Canvas.ForceUpdateCanvases();cam.Render();frames++;
 if(audit){
 foreach(var t in root.GetComponentsInChildren<Text>()){
 if(t.text.Length==0)continue;fields++;
 var gen=t.cachedTextGenerator;
 string where=key+" "+AnimationUtility.CalculateTransformPath(t.transform,root.transform)+" "+t.text;
 Check(gen.characterCountVisible>=t.text.Count(c=>!char.IsWhiteSpace(c)),where+" chars "+gen.characterCountVisible);
 Check(gen.vertexCount>=4,where+" empty");
 foreach(var c in t.text.Where(c=>!char.IsWhiteSpace(c)))Check(t.font.HasCharacter(c),where+" glyph "+c);
 var vs=gen.verts;for(int i=0;i<vs.Count-4;i++){
 var pt=cam.WorldToScreenPoint(t.transform.TransformPoint(vs[i].position/t.pixelsPerUnit));
 if(pt.x< -1||pt.y< -1||pt.x>rt.width+1||pt.y>rt.height+1){Check(false,where+" clipped "+pt);break;}}
 }
 var ray=root.GetComponent<GraphicRaycaster>();
 foreach(var b in root.GetComponentsInChildren<Button>()){
 if(!b.IsInteractable())continue;
 var pos=RectTransformUtility.WorldToScreenPoint(cam,b.transform.position);
 var hits=new List<RaycastResult>();ray.Raycast(new PointerEventData(ev){position=pos},hits);
 Check(hits.Count>0&&hits[0].gameObject==b.gameObject,key+" ray "+b.name+" "+pos+" "+(hits.Count>0?hits[0].gameObject.name:"none"));rays++;}
 }
 if(!write)return;
 RenderTexture.active=rt;var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
 tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();RenderTexture.active=null;
 File.WriteAllBytes(result+"/"+key+".jpg",tex.EncodeToJPG(94));O.DestroyImmediate(tex);}
 static void Close(){cam.targetTexture=null;O.DestroyImmediate(rt);O.DestroyImmediate(cam.gameObject);O.DestroyImmediate(root);O.DestroyImmediate(ev.gameObject);
 File.WriteAllLines(dir+"/audit.txt",errors.Concat(new[]{"frames="+frames+" texts="+fields+" rays="+rays+" fails="+errors.Count}));
 Debug.Log("DONE Proof "+frames+" "+errors.Count);}
 static void TreeCase(int h,int sel,int mode,float time=1,float focus=.4f,float punch=-1){
 Show("MasterTree");Set("MasterTree/Tickets","票根   328");string p="MasterTree/"+artists[h];
 for(int z=0;z<3;z++)On("MasterTree/"+artists[z],h==z);On(p+"/Portrait/Locked",mode==0);if(mode==3||mode==4||mode==6)Set("MasterTree/Tickets","票根   88");
 int[] lv=mode==5?new[]{0,1,0,0,0,0,0,0,0,0,0,0,0,0,0}:mode==0?new int[15]:mode==1?new[]{2,1,1,1,0,3,1,0,0,0,1,2,1,1,0}:new[]{3,1,2,1,1,3,1,1,2,1,1,2,1,2,mode>=3?1:0};
 int[] worn=mode==5?new[]{1}:mode==0?new int[0]:mode==1?new[]{1,12}:new[]{1,3,4,7,9,mode==3?14:mode==4?-1:12};
 for(int z=0;z<6;z++){
 string a=p+"/Rack/Slot"+z;int slot=z==5&&sel==14?14:equip[z];bool mark=slot==sel;
 On(a+"/Mark",mark);Dye(a+"/Key",mark?dark:paper);if(mark)Play(a+"/Mark","MTSwitch",focus);
 int q=worn.Contains(equip[z])?equip[z]:z==5&&worn.Contains(14)?14:-1;
 Set(a+"/Name",q>=0?talent[15*h+q].name:z==5?"原招  "+supers[h]:"原招");
 Dye(a+"/Name",q>=0?colors[h]:"AAB6D4");}
 for(int j=0;j<3;j++)On(p+"/Gate"+(j+1)+"/On",lv[j*5+2]>0);
 for(int i=0;i<15;i++){
 string n=p+"/Node"+i;var t=talent[15*h+i];bool chosen=sel==i,move=t.slot!="None",own=lv[i]>0,active=worn.Contains(i);
 bool blocked=mode==0||(!own&&(i%5>0&&lv[i-1]==0||i==14&&(lv[2]*lv[7]*lv[12]==0)));
 bool max=move?own:lv[i]==3;int cost=lv[i]==0?t.cost1:lv[i]==1?t.cost2:t.cost3;
 On(n+"/Mark",chosen);if(chosen)Play(n+"/Mark","MTCut",focus);
 Dye(n+"/Label",chosen?dark:blocked?"A5B3CA":paper);
 string phase=active?"已装配":move&&own?"已学会":max?"满级":blocked?"未解锁":own?lv[i]+" / 3":cost+" 票";
 Set(n+"/State",phase);Dye(n+"/State",active?colors[h]:blocked?"A5B3CA":max?amber:cyan);
 On(n+"/Lock",blocked);On(n+"/Have",own);On(n+"/Equipped",active);
 if(i%5>0)On(n+"/Link/On",lv[i-1]>0);
 if(!move)for(int l=1;l<=3;l++)Dye(n+"/Pip"+l,l<=lv[i]?amber:"526782");
 On(n+"/Punch",chosen&&punch>=0);if(chosen&&punch>=0)Play(n+"/Punch","MTPunch",punch);
 if(!chosen)continue;
 string d=p+"/Detail/";Set(d+"Name",t.name);
 Set(d+"Kind",new[]{"连段","压场","终场"}[i/5]+"    /    "+(i==14?"全屏 O":move?"替招":"强化"));Set(d+"Effect",t.effect);
 int slot=Array.IndexOf(equip,sel==14?12:sel);
 string current=move?F(p+"/Rack/Slot"+slot+"/Name").GetComponent<Text>().text:lv[i]+" / 3     +"+lv[i]*t.amount+(i==5?"":"%");
 Set(d+"Current","当前    "+current);
 Set(d+"Next",move?(active?"恢复    "+(slot==5?supers[h]:"原招"):"换入    "+t.name):max?"已达上限":"下级    +"+(lv[i]+1)*t.amount+(i==5?"":"%"));
 Set(d+"Require",mode==5?"旧工坊已学会  ·  无需再付票":mode==0?"首通第一档后可学习":blocked?(i==14?"压场线需先学「"+talent[15*h+7].name+"」":"先学「"+talent[h*15+i-1].name+"」"):i==14?"三线第三点已齐  ·  压轴已学":move?"同槽只能选一招":"学到一级即可向下");
 Set(d+"Cost",max?(move?"免费":"满级"):cost+" 票");Set(d+"Action",blocked?"未开放":active?"J   恢复":move&&own?"J   装配":max?"已达上限":own?"J   升级":"J   学习");
 if(punch>=0)Set(d+"Receipt",active?"已装配  ·  新局生效":"已学会  ·  可直接装配");else Set(d+"Receipt","新局生效    /    续玩保持原配置");}
 Play("MasterTree","MTEnter"+artists[h],time);}
 public static void Quick(){Open();TreeCase(0,14,1);Frame("test1");TreeCase(2,14,3);Frame("test2");Show("MasterSound");Frame("test3");Close();}
}
