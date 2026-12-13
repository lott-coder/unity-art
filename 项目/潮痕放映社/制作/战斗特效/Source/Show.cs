// Shot list for the review reel. In the art station, one instance per still to avoid
// reusing a stale skinned draw in a single Editor update. Nothing here ships.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using C=UnityEngine.Color;
using Obj=UnityEngine.Object;
public static partial class Splice{
    static readonly V hero=new V(0,0,-2.5f);
    static V arm=>hero+Quaternion.Euler(0,20,0)*new V(-.27f,1.13f,.44f);
    static V chest=>hero+Quaternion.Euler(0,20,0)*new V(0,1.23f,.14f);
    static V hand=>hero+Quaternion.Euler(0,20,0)*new V(.32f,1.15f,.34f);
    static V foe(float side,float height,float inset=.18f){
        V p=new V(side,0,2.5f);
        return p+(hero-p).normalized*inset+Y*height;
    }
    static readonly Dictionary<string,Job> cuts=Jobs().ToDictionary(j=>j.id);
    static readonly List<GameObject> instances=new List<GameObject>();
    static bool dim;
    static GameObject place(string id,float ms,V at,V forward=default,float size=1){
        if(ms<0||ms>=cuts[id].ms)return null;
        var go=make(id);instances.Add(go);
        go.transform.SetPositionAndRotation(at,Quaternion.LookRotation(forward==O?Z:forward));
        go.transform.localScale=V.one*size;
        go.transform.Find("Glint").gameObject.SetActive(!dim);
        go.GetComponent<Animation>().enabled=false;
        seek(go,ms);return go;
    }
    static void clear(){
        foreach(var go in instances) Obj.DestroyImmediate(go);
        instances.Clear();
    }
    static void travel(string id,float ms,V start,V end){
        var go=place(id,ms,start,end-start);if(!go)return;
        go.transform.localScale=new V(1,1,(end-start).magnitude/5);
        var error=(go.transform.TransformPoint(0,0,5)-end).magnitude;
        ok(error<.0001f,"Span failed "+id);
    }
    static void attack(float local,float lead,V mouth,V reel,bool wave=false){
        if(local>0&&!wave)return;
        float length=wave?500:420;
        float ms=local<0?length*(1+local/lead):length+local;
        travel(wave?"EnemySweep":"EnemyTicket",ms,mouth+Z*Max(local,0)*(-.015f),reel+Z*Max(local,0)*(-.015f));
    }
    static void parry(float ms,V point,bool take){
        place("Parry",ms+28,arm,point-arm);
        travel("Rebound",ms+12,arm,point);
        if(take)place("Capture",ms-27,arm,new V(-.7f,0,.65f));
    }
    static void main(bool boss=false){
        camera(new V(5.46f,1.56f,-5.52f),new V(.19f,boss?1.12f:.84f,-.43f),boss?38:34.5f);
    }
    static void side()=>camera(new V(8.6f,1.4f,-.2f),Y,32);
    static void near(V centre,float dist=4.23f){
        camera(centre+new V(.39f,.18f,-.9f)*dist,centre,30);
    }
    // Real-time strips and close-up inserts. Stamps correspond to the stage's event offsets.
    static int[] frames={100,72,79,55,84,74,65,72,77,88,81,84};
    static void shot(int n,float t){
        V left=foe(-1.5f,1.06f),right=foe(1.5f,.84f),boss=foe(0,1.65f);
        V centre=Z*2.5f+Y;
        main();
        switch(n){
          case 0:
            main(true);
            attack(t-500,375,foe(0,1.68f,.45f),arm);
            parry(t-500,boss,true);
            attack(t-1050,206.25f,foe(0,1.68f,.45f),arm);
            parry(t-1050,boss,false);
            place("Break",t-1050+28,boss,-Z);
            break;
          case 1:
            near(arm+Y*.17f,3.71f);
            t=t*.5f-210;
            attack(t,375,foe(0,1.68f,.45f),arm);
            parry(t,boss,true);
            break;
          case 2:
            attack(t-690,506.25f,foe(1.5f,1.47f,.45f),arm,true);
            place("Dodge",t-690+28,hero);
            place("Capture",t-690-27,arm,new V(-.7f,0,.65f));
            break;
          case 3:
            camera(hero+new V(.82f,1.31f,-2.15f),hero+Y*.16f,32);
            place("Dodge",(t-130)*.5f,hero);
            break;
          case 4:
            side();
            travel("Whip",t-105,hand,left);place("Hit",t-315+28,left);
            travel("HeavyWhip",t-683,hand,right);place("HeavyHit",t-998+28,right);
            break;
          case 5:
            near(arm,4.52f);
            place("Guard",t-106,arm);
            place("Hit",t-427,arm);
            place("HeavyHit",t-756,arm);
            break;
          case 6:
            near(arm,4.88f);
            place("Break",(t-100)*.5f,arm);
            break;
          case 7:
            near(hero+Y*.91f,4.74f);
            place("Heal",t-187,hero);
            break;
          case 8:
            travel("RedCast",t-188,arm,right);place("RedMark",t-488+28,right);
            break;
          case 9:
            travel("BlueCast",t-130,arm,left);
            place("Hit",t-430+28,left);
            travel("BlueReturn",t-430+12,left,chest);place("BlueShield",t-665+28,chest);
            break;
          case 10:
            travel("YellowSweep",t-166,arm,centre);
            place("YellowHit",t-516+28,right);place("YellowHit",t-516+28,left);
            break;
          case 11:
            camera(new V(2.1f,.48f,-4.7f),new V(0,1.63f,2.5f),43);
            place("EnemyWard",t-40,boss,-Z,1.33f);
            place("BossChange",t-405,boss,-Z,1.32f);break;
        }
    }
    // Matte and rails mark depth on the isolated test bench.
    static GameObject partition(){
        b=new Plate();
        V pt(float a,float r,float h)=>xz(a)*r+Y*h;
        for(int i=0;i<40;i++){
            float a=Tau*i/40,c=Tau*(i+1)/40;
            b.put(pt(a,29,22),col(0x102238));b.put(pt(a,29,.1f),col(0x29486a));
            b.put(pt(c,29,22),col(0x102238));b.put(pt(c,29,.1f),col(0x29486a));b.join();
            b.put(pt(a,29,.1f),col(0x1e3a55));b.put(O,col(0x14293f));
            b.put(pt(c,29,.1f),col(0x1e3a55));b.put(O,col(0x14293f));b.join();
        }
        for(int i=-15;i<=15;i++){
            card(X*i+Y*.002f,X*.003f,Z*14,col(0x48648a,.28f));
            card(Z*i+Y*.002f,Z*.003f,X*14,col(0x48648a,.28f));
        }
        for(int j=0;j<=3;j++){
            V p=j==0?hero:foe((j-2)*1.5f,0,0);
            for(int i=0;i<4;i++){
                V x=xz(PI*.5f*i),y=xz(PI*.5f*(i+1));
                V h=p+(x+y)*.49f+Y*.006f;
                card(h-x*.116f,x*.128f,y*.014f,col(0x82c7d0,.62f));
                card(h-y*.116f,y*.128f,x*.014f,col(0x82c7d0,.62f));
            }
        }
        var go=new GameObject("Matte");
        var m=new Mesh();m.SetVertices(b.p);m.SetUVs(0,b.uv);m.SetColors(b.colors);m.SetTriangles(b.tri,0);
        go.AddComponent<MeshFilter>().sharedMesh=m;
        var r=go.AddComponent<MeshRenderer>();r.sharedMaterial=AssetDatabase.LoadAssetAtPath<Material>(Root+"Print/SilverSalt.mat");r.sortingOrder=-20;
        return go;
    }
    static void verifyOrigin(){
        ok((hero-new V(0,0,-2.5f)).sqrMagnitude<.00001f,"Hero lane");
        ok(Abs((foe(0,0,0)-hero).magnitude-5)<.0001f,"Stage length");
        Debug.Log("STAGE HERO "+hero+" REEL "+arm+" FOE "+foe(0,0,0));
    }
    public static void Evidence(){
        verifyOrigin();Bench();Project();Match();
    }
    public static void Project(){
        Directory.CreateDirectory("Frames");
        setup(1280,720);var matte=partition();
        for(int n=0;n<frames.Length;n++){
            for(int j=0;j<frames[n];j++){
                shot(n,1000f*j/60f);
                cam.Render();RenderTexture.active=rt;cap.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);cap.Apply(false);
                RenderTexture.active=null;
                File.WriteAllBytes("Frames/"+n.ToString("D2")+"_"+j.ToString("D3")+".jpg",cap.EncodeToJPG(96));
                clear();
            }
            Debug.Log("FILMED "+n+" "+frames[n]);
        }
        Obj.DestroyImmediate(matte);finish();
    }
    public static void Bench(){
        setup(1920,1080);
        foreach(string id in new[]{"main","side","low","light","stage","boss"}){
            cam.backgroundColor=id=="light"?col(0xf3ddbe):col(0x192b43);
            if(id=="main"||id=="light")main();
            if(id=="side")side();
            if(id=="stage")camera(new V(5.46f,1.25f,-5.52f),new V(.19f,.73f,-.43f),35);
            if(id=="boss")camera(new V(5.46f,1.08f,-5.52f),new V(.19f,1.03f,-.43f),43.5f);
            if(id=="low")camera(new V(2.1f,.48f,-4.7f),new V(0,1.63f,2.5f),43);
            foreach(int step in new[]{-84,0,56,152,342,385,505,550,580}){
                V target=foe(-1.5f,1.76f),outlet=foe(-1.5f,1.82f,.45f);
                for(int mode=0;mode<4;mode++){
                    dim=mode%2==1;
                    attack(step,375,outlet,arm);
                    attack(step-550,206.25f,outlet,arm);
                    if(mode<2){
                        parry(step,target,true);
                        parry(step-550,target,false);
                    }
                    snap("pair_"+id+"_"+step+"_"+mode);
                    clear();
                }
            }
        }
        dim=false;main();
        foreach(float x in new[]{-1.5f,0,1.5f})foreach(float y in new[]{.58f,1.13f,2.42f}){
            V src=foe(x,y,.45f);
            foreach(string id in new[]{"EnemyTicket","EnemySweep","Whip","HeavyWhip","RedCast","BlueCast","YellowSweep","BlueReturn","Rebound"}){
                travel(id,cuts[id].contact,src,arm);
                clear();
            }
            attack(-112,506.25f,src,arm,true);snap("wave_"+x+"_"+y);clear();
        }
        finish();Debug.Log("BENCH PASS 81 spans, 216 paired captures, 9 wave views");
    }
}
