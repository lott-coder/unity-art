using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEditor;
using V=UnityEngine.Vector3;
using U=UnityEngine.Object;
public static partial class Chimes{
    static GameObject Man(string id,V feet,float yaw){
        var g=U.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Procession/Resources/Characters/"+id+".prefab"),feet,Quaternion.Euler(0,yaw,0));
        g.name=id;
        if(id=="Knight"){
            g.transform.Find("Greatsword").gameObject.SetActive(true);
            foreach(var part in new[]{"Dagger","Flask","Staff"})g.transform.Find(part).gameObject.SetActive(false);
        }
        return g;
    }
    static void Pose(GameObject g,string clip,float p){
        var anim=g.GetComponent<Animation>();
        var c=anim.GetClip(clip);
        if(!c)throw new Exception("Missing "+clip+" on "+g.name);
        var pos=g.transform.position;var rot=g.transform.rotation;
        c.SampleAnimation(g,c.length*p);
        g.transform.SetPositionAndRotation(pos,rot);
    }
    static void Match(){
        V feet=new V(1.28f,8,-9.59f);
        var enemy=feet+new V(.69f,0,2.34f);
        var knight=Man("Knight",feet,15);
        var odo=Man("Odo",enemy,195);
        BattleCam();cam.transform.position+=feet;
        Pose(knight,"Light",.44f);Pose(odo,"Heavy",.37f);
        var spot=enemy+new V(-.08f,1.27f,-.46f);
        var a=War("Warning",feet+new V(-.4f,0,.36f),1.96f);
        var b=War("Star",feet+new V(-1.21f,.86f,1.91f),1.49f);
        var baseImg=Shot("Parish/Base");
        var hit=War("Armor",spot,.058f);var mixed=Shot("Parish/Duel");
        var checks=new List<string>{"case,changed10,white,maxdiff,xmin,ymin,xmax,ymax","Armor,"+Diff(mixed,baseImg)};
        Remove(hit);
        Pose(knight,"Guard",.65f);Pose(odo,"Heavy",.55f);
        var contact=feet+new V(.31f,1.36f,.69f);
        var blank=Shot();
        hit=War("Parry",contact,.105f);checks.Add("Parry,"+Diff(Shot("Parish/Parry"),blank));Remove(hit);
        hit=War("Block",contact,.081f);checks.Add("Block,"+Diff(Shot("Parish/Block"),blank));Remove(hit);
        Remove(b);Remove(a);
        Pose(odo,"Brace",.71f);Pose(knight,"Stumble",.26f);
        var q=War("Quake",feet+V.forward*.36f,.17f);
        Shot("Parish/Stagger");Pose(knight,"Borrow",.26f);
        hit=War("Borrow",feet+new V(-.12f,0,-.31f),.155f);Shot("Parish/Catch");Remove(hit);
        Remove(q);U.DestroyImmediate(odo);
        Free(feet);Pose(knight,"Heal",.63f);
        knight.transform.Find("Flask").gameObject.SetActive(true);
        hit=War("Drink",feet+new V(-.18f,1.14f,-.23f),.35f);Shot("Parish/Heal");Remove(hit);
        knight.transform.Find("Flask").gameObject.SetActive(false);
        Pose(knight,"Idle",.25f);hit=War("Reclaim",feet,.46f);Shot("Parish/Reclaim");Remove(hit);
        U.DestroyImmediate(knight);
        File.WriteAllLines(dir+"Parish/duel.csv",checks);
    }
    public static void Stage(){
        City(1920,1080);
        var seam=AssetDatabase.LoadAssetAtPath<Material>(root+"Materials/Seam.mat");
        if(seam.GetFloat("_InvFade")!=28f)throw new Exception("seam depth");
        Steps();Match();
        Debug.Log("PassFX duel");
    }
}
