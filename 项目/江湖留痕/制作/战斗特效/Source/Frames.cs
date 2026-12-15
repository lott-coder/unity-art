using System.Collections.Generic;
using UnityEngine;
using River;
using System.Linq;
public static partial class StageTest
{
    static Dictionary<string,Sprite> sprites=new Dictionary<string,Sprite>();
    static void Actor(string id,Vector2 p,float h,string action,string dir,int number,int order,bool flip=false){
        string name=id+"_"+action+"_"+dir+"_"+number.ToString("D2");
        if(!sprites.ContainsKey(name))foreach(var s in Resources.LoadAll<Sprite>("QiduActors/"+id))sprites[s.name]=s;
        if(!sprites.ContainsKey(name))throw new System.Exception(name);
        var o=new GameObject(name,typeof(SpriteRenderer));
        active.Add(o);
        var srd=o.GetComponent<SpriteRenderer>();
        srd.sprite=sprites[name];
        srd.sortingOrder=order==17?42:order==19?43:order==12?40:41;
        srd.flipX=flip;
        o.transform.position=Town.World(p,h);
        o.transform.rotation=cam.transform.rotation;
    }
    static int AtFrame(float p,int count,int start=0)=>Mathf.Clamp(start+Mathf.FloorToInt(p*(count-start)),start,count-1);
    static void Composite(int shot){
        int idle=AtFrame(t/1.5f,8);
        string act="ReadySword";int f=idle;
        if(shot==0){
            act=t<.26f?"Jump":t<.46f?"Turn":t<.59f?"Dash":"Idle";
            f=t<.26f?AtFrame(t/.39f,8):t<.46f?AtFrame((t-.26f)/.2f,5):t<.59f?AtFrame((t-.46f)/.13f,6):idle;
        }
        if(shot==1){
            if(t>=.16f&&t<.4f){act="Sword1";f=AtFrame((t-.16f)/.21f,7,2);}
            if(t>=.4f&&t<.6f){act="Sword2";f=AtFrame((t-.4f)/.21f,7,2);}
            if(t>=.6f&&t<.96f){act="ToSaber";f=AtFrame((t-.63f)/.33f,9,3);}
            if(t>=.96f){act="ReadySaber";f=idle;}
        }
        if(shot==2&&t>=.42f&&t<.75f){act="Saber1";f=AtFrame((t-.42f)/.33f,9,3);}
        if(shot>=3&&t>.1f&&t<.78f){act="Ultimate";f=AtFrame((t-.1f)/.58f,14,5);}
        Actor("Hero",H,g.Lift,act,"E",f,17);
        bool gather=shot==2&&t>=.05f&&t<=.65f;
        var xm=shot==0?H+new Vector2(-1.8f,.21f):centre+new Vector2(-1.84f,2.12f);
        Actor("XiaoMan",xm,g.Lift*.67f,gather?"Gather":"Idle","SE",gather?AtFrame((t-.05f)/.6f,10):idle,13);
        if(g.fight!=null)
        for(int j=0;j<g.fight.enemies.Count;j++){
            var e=g.fight.enemies[j];string id=e.boxer?"Yan":e.boss?"Feng":"Black";
            float broken=shot==1?.65f:shot==2&&j==2?.42f:shot>=3&&j<=1?.12f:10;
            bool charging=shot==1||shot==2&&(j==0||j==4&&t>=.22f||j==3&&t>=.38f)||shot==4&&j==4;
            act=charging?"Wind":"Idle";
            f=charging?AtFrame(t/e.Charge,7):idle;
            if(t>=broken){act="Break";f=AtFrame((t-broken)/.48f,8);}
            Actor(id,e.pos,0,act,e.pos.y<H.y?"NE":"SE",f,e.pos.y>H.y?12:19,e.pos.x>H.x);
        }
    }
}
