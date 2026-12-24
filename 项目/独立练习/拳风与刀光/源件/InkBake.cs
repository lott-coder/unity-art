// Run only in a blank, isolated Unity 2021.3 authoring project. No runtime scripts.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using Obj=UnityEngine.Object;

public static class InkBake {
    const string D="Assets/InkArc/";
    const int N=120;
    static float[][] keys;
    static Dictionary<string,Sprite> sprites=new Dictionary<string,Sprite>();
    static Material ink;
    static float T(int f)=>f/60f;
    static Vector3 point(float x,float y)=>new Vector3((x-480)*.01f,(540-y)*.01f);
    static GameObject Node(string name,GameObject parent=null){
        var g=new GameObject(name); if(parent)g.transform.SetParent(parent.transform,false);return g;
    }
    static GameObject Save(GameObject g){
        var p=PrefabUtility.SaveAsPrefabAsset(g,D+g.name+".prefab");Obj.DestroyImmediate(g);return p;
    }
    static GameObject Use(GameObject asset,GameObject parent=null){
        return (GameObject)PrefabUtility.InstantiatePrefab(asset,parent?parent.transform:null);
    }
    static GameObject SpriteNode(string id,GameObject parent,int order){
        var g=Node(id,parent);var r=g.AddComponent<SpriteRenderer>();
        if(sprites.ContainsKey(id))r.sprite=sprites[id];r.sortingOrder=order;return g;
    }
    static void Step(AnimationClip clip,string path,Type tp,string prop,Func<int,float> eval,bool interp=false){
        var vals=Enumerable.Range(0,N+1).Select(i=>new Keyframe(T(i),eval(i))).ToArray();
        var c=new AnimationCurve(vals);
        var mode=interp?AnimationUtility.TangentMode.Linear:AnimationUtility.TangentMode.Constant;
        for(int i=0;i<=N;i++){
            AnimationUtility.SetKeyLeftTangentMode(c,i,mode);
            AnimationUtility.SetKeyRightTangentMode(c,i,mode);
        }
        AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(path,tp,prop),c);
    }
    static void Motion(AnimationClip clip,GameObject root,string node,int j,bool free=false){
        GameObject g=SpriteNode(node,root,10);
        g.transform.localPosition=point(keys[0][j],keys[0][j+1]);
        g.transform.localRotation=Quaternion.Euler(0,0,-keys[0][j+2]);
        Step(clip,node,typeof(Transform),"m_LocalPosition.x",i=>(keys[i][j]-480)*.01f,free);
        Step(clip,node,typeof(Transform),"m_LocalPosition.y",i=>(540-keys[i][j+1])*.01f,free);
        Step(clip,node,typeof(Transform),"localEulerAnglesRaw.z",i=>-keys[i][j+2],free);
    }
    static void Anim(GameObject g,AnimationClip clip){
        var settings=AnimationUtility.GetAnimationClipSettings(clip);settings.loopTime=true;settings.stopTime=2f;
        AnimationUtility.SetAnimationClipSettings(clip,settings);
        AssetDatabase.CreateAsset(clip,D+clip.name+".anim");
        var ctrl=AnimatorController.CreateAnimatorControllerAtPath(D+clip.name+".controller");ctrl.AddMotion(clip);
        var anim=g.AddComponent<Animator>();anim.runtimeAnimatorController=ctrl;anim.cullingMode=AnimatorCullingMode.AlwaysAnimate;
    }
    static void Layer(AnimationClip clip,GameObject root,string name,int order){
        SpriteNode(name,root,order);
        var all=new List<ObjectReferenceKeyframe>();Sprite last=null;
        for(int i=0;i<=N;i++){
            Sprite s;sprites.TryGetValue(name+i.ToString("000"),out s);
            if(s==last && i>0 && i!=N)continue;
            all.Add(new ObjectReferenceKeyframe{time=T(i),value=s});last=s;
        }
        AnimationUtility.SetObjectReferenceCurve(clip,EditorCurveBinding.PPtrCurve(name,typeof(SpriteRenderer),"m_Sprite"),all.ToArray());
    }
    static GameObject Fist(){
        var root=Node("Gale");var clip=new AnimationClip{name="DoublePunch",frameRate=60};
        Layer(clip,root,"Air",0);Motion(clip,root,"Fist",1);Layer(clip,root,"Curl",20);
        Anim(root,clip);return Save(root);
    }
    static TrailRenderer Trail(GameObject obj,bool thin){
        var trail=obj.AddComponent<TrailRenderer>();
        trail.sharedMaterial=ink;trail.time=thin?.165f:.122f;trail.sortingOrder=thin?3:1;
        trail.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;trail.receiveShadows=false;
        trail.alignment=LineAlignment.View;trail.textureMode=LineTextureMode.Stretch;
        trail.widthCurve=new AnimationCurve(new Keyframe(0,1),new Keyframe(.32f,.84f,-1,-1),new Keyframe(1,0));
        trail.widthMultiplier=thin?.39f:1.13f;trail.minVertexDistance=.024f;trail.numCornerVertices=4;
        trail.autodestruct=false;trail.emitting=true;
        var grad=new Gradient();
        var col=thin?Color.white:new Color(.1f,.72f,1f);
        grad.SetKeys(new[]{new GradientColorKey(col,0),new GradientColorKey(new Color(.09f,.35f,1f),1)},
                     new[]{new GradientAlphaKey(thin?1:.68f,0),new GradientAlphaKey(thin?.89f:.51f,.39f),new GradientAlphaKey(0,1)});
        trail.colorGradient=grad;
        return trail;
    }
    static GameObject Tip(){
        var g=Node("TipWake");Trail(g,true);
        var body=Node("Wash",g);body.transform.localPosition=new Vector3(-.56f,-.048f);Trail(body,false);
        SpriteNode("Glint",g,20);return Save(g);
    }
    static GameObject Cut(GameObject tip=null){
        bool free=tip!=null;
        var root=Node(free?"FreeCut":"MoonCut");
        var clip=new AnimationClip{name=free?"LiveSwing":"TwinSlash",frameRate=60};
        if(!free)Layer(clip,root,"Arc",1);
        Motion(clip,root,"Saber",4,free);
        var sword=root.transform.Find("Saber").gameObject;
        var h=Node("Heel",sword);h.transform.localPosition=Vector3.right*.55f;
        var pt=Node("Tip",sword);pt.transform.localPosition=new Vector3(3.38f,.24f);
        string path="Saber/Tip/";
        if(free){
            var live=Use(tip,pt);
            path+="TipWake/";
            foreach(var pair in new[]{"Saber/Tip/TipWake","Saber/Tip/TipWake/Wash"}){
                root.transform.Find(pair).GetComponent<TrailRenderer>().emitting=false;
                Step(clip,pair,typeof(TrailRenderer),"m_Emitting",i=>(i>=19&&i<=34)||(i>=69&&i<=84)?1:0);
            }
        }else SpriteNode("Glint",pt,20);
        path+="Glint";
        root.transform.Find(path).localScale=Vector3.zero;
        foreach(var ax in "xyz") Step(clip,path,typeof(Transform),"m_LocalScale."+ax,i=>keys[i][11],free);
        Anim(root,clip);return Save(root);
    }
    static void SetupCamera(){
        var cam=Node("Camera").AddComponent<Camera>();cam.tag="MainCamera";cam.transform.position=new Vector3(0,0,-10);
        cam.orthographic=true;cam.orthographicSize=5.4f;cam.nearClipPlane=.1f;cam.farClipPlane=25;
        cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.04f,.065f,.11f);cam.allowHDR=false;cam.allowMSAA=false;
        SpriteNode("Stage",null,-100);
    }
    public static void Build(){
        var scene=EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        keys=File.ReadAllLines("../Poses.csv").Skip(1).Select(s=>s.Split(',').Select(float.Parse).ToArray()).ToArray();
        foreach(var line in File.ReadLines("../Sprites.csv").Skip(1)){
            var r=line.Split(',');var id=r[0];var file=id+".png";if(Char.IsDigit(id.Last()))file=id.Substring(0,id.Length-3)+"/"+file;
            var s=AssetDatabase.LoadAssetAtPath<Sprite>(D+"Art/"+file);
            if(!s || Vector2.Distance(s.pivot,new Vector2(int.Parse(r[5]),int.Parse(r[6])))>.02f)throw new Exception("Sprite "+id);
            sprites[id]=s;
        }
        ink=new Material(Shader.Find("Sprites/Default"));ink.name="InkStreak";
        ink.mainTexture=AssetDatabase.LoadAssetAtPath<Texture>(D+"Art/Brush.png");
        AssetDatabase.CreateAsset(ink,D+"InkStreak.mat");
        var a=Fist();var b=Cut();var live=Cut(Tip());
        SetupCamera();
        Use(a).transform.localPosition=Vector3.left*4.8f;
        Use(b).transform.localPosition=Vector3.right*4.8f;
        EditorSceneManager.SaveScene(scene,D+"Showcase.unity");
        scene=EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        SetupCamera();
        Use(a).transform.localPosition=Vector3.left*4.8f;
        Use(live).transform.localPosition=Vector3.right*4.8f;
        EditorSceneManager.SaveScene(scene,D+"LiveTip.unity");
        AssetDatabase.SaveAssets();
        AssetDatabase.ExportPackage("Assets/InkArc",Path.GetFullPath("../InkArc.unitypackage"),ExportPackageOptions.Recurse);
        Debug.Log("INK package "+sprites.Count);
    }
}
