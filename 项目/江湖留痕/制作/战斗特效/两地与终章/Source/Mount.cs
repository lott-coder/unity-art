// Only for the isolated authoring copy. Never place in the game.
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Object=UnityEngine.Object;
public static class Mount
{
    [Serializable] public class Item
    {
        public string name,kind;
        public float duration,ppu;
        public int count,width,height,order,cols;
        public bool Loop => kind.EndsWith("loop",StringComparison.OrdinalIgnoreCase);
    }
    [Serializable] class Book {public Item[] items;}
    public static Item[] All => JsonUtility.FromJson<Book>(File.ReadAllText("Index.json")).items;
    public const string Base="Assets/RiverPassVFX/";
    public static string Root(string name)=>Base+"Resources/VFX/"+name+".prefab";
    static Sprite[] Sheet(Item d,string suffix,int div)
    {
        string path=Base+"Ink/"+d.name+"_"+suffix+".png";
        var ti=(TextureImporter)AssetImporter.GetAtPath(path);
        ti.textureType=TextureImporterType.Sprite;
        ti.spriteImportMode=SpriteImportMode.Multiple;
        ti.spritePixelsPerUnit=d.ppu/div;
        ti.maxTextureSize=2048;
        ti.textureCompression=TextureImporterCompression.Uncompressed;
        ti.mipmapEnabled=false;
        ti.alphaIsTransparency=true;
        ti.npotScale=TextureImporterNPOTScale.None;
        ti.isReadable=false;
        ti.sRGBTexture=true;
        ti.wrapMode=TextureWrapMode.Clamp;
        ti.filterMode=FilterMode.Bilinear;
        var st=new TextureImporterSettings();
        ti.ReadTextureSettings(st);
        st.spriteMeshType=SpriteMeshType.FullRect;
        st.spriteExtrude=0;
        st.spriteGenerateFallbackPhysicsShape=false;
        ti.SetTextureSettings(st);
        int w=d.width/div,h=d.height/div,rows=(d.count+d.cols-1)/d.cols;
        var sm=new SpriteMetaData[d.count];
        for(int i=0;i<d.count;i++)
        {
            sm[i]=new SpriteMetaData {
             rect=new Rect((i%d.cols)*(w+4)+2,(rows-1-i/d.cols)*(h+4)+2,w,h),
             name=d.name+"_"+suffix+"_"+i.ToString("D2"), alignment=0,pivot=new Vector2(.5f,.5f)};
        }
        ti.spritesheet=sm;
        ti.SaveAndReimport();
        var sprites=AssetDatabase.LoadAllAssetsAtPath(path).OfType<Sprite>().OrderBy(s=>s.name).ToArray();
        if(sprites.Length!=d.count) throw new Exception(path+" count "+sprites.Length);
        return sprites;
    }
    static void MountItem(Item d)
    {
        var root=new GameObject(d.name);
        var clip=new AnimationClip{name=d.name,legacy=false,frameRate=d.Loop||d.kind=="hold"?d.count/d.duration:120f,wrapMode=d.Loop?WrapMode.Loop:WrapMode.ClampForever};
        foreach(var key in new[]{"Light","Ink"}){
            bool light=key=="Light";
            var ss=Sheet(d,key,light?2:1);
            var child=new GameObject(key,typeof(SpriteRenderer));
            child.transform.SetParent(root.transform,false);
            if(!d.kind.StartsWith("face"))child.transform.localRotation=Quaternion.Euler(90,0,0);
            child.transform.localPosition=Vector3.right*(d.kind=="trail"?-2:d.kind=="start"?2:d.kind=="short"?(d.name=="Dagger"?1.48f:1.21f):d.kind=="hold"?4:d.kind=="rush"?-.37f:0);
            if(d.kind=="short")child.transform.localScale=new Vector3(d.name=="Dagger"?.89f:1,d.name=="Dagger"?.76f:.80f,1);
            if(d.name=="SpearTouch")child.transform.localScale=new Vector3(.79f,.79f,1);
            var sr=child.GetComponent<SpriteRenderer>(); sr.sprite=ss[0];
            sr.sortingOrder=light?Mathf.Min(d.order-1,6):d.order;
            sr.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
            sr.receiveShadows=false;
            var keys=new List<ObjectReferenceKeyframe>();
            for(int i=0;i<d.count;i++)
              keys.Add(new ObjectReferenceKeyframe{time=d.duration*i/d.count,value=ss[i]});
            if(d.kind!="hold"&&!d.Loop)keys.Add(new ObjectReferenceKeyframe{time=d.duration-1f/clip.frameRate,value=null});
            AnimationUtility.SetObjectReferenceCurve(clip,EditorCurveBinding.PPtrCurve(key,typeof(SpriteRenderer),"m_Sprite"),keys.ToArray());
        }
        var settings=AnimationUtility.GetAnimationClipSettings(clip);
        settings.loopTime=d.Loop;
        AnimationUtility.SetAnimationClipSettings(clip,settings);
        string path=Base+"Clips/"+d.name+".anim";
        var old=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
        if(old){EditorUtility.CopySerialized(clip,old); Object.DestroyImmediate(clip);clip=old;EditorUtility.SetDirty(clip);}
        else AssetDatabase.CreateAsset(clip,path);
        string controllerPath=Base+"Clips/"+d.name+".controller";
        var controller=AssetDatabase.LoadAssetAtPath<AnimatorController>(controllerPath);
        if(!controller) controller=AnimatorController.CreateAnimatorControllerAtPath(controllerPath);
        var sm=controller.layers[0].stateMachine;
        var state=sm.defaultState==null?sm.AddState(d.name):sm.defaultState;
        state.motion=clip;
        sm.defaultState=state;
        var anim=root.AddComponent<Animator>();
        anim.runtimeAnimatorController=controller;
        anim.cullingMode=AnimatorCullingMode.AlwaysAnimate;
        anim.applyRootMotion=false;
        PrefabUtility.SaveAsPrefabAsset(root,Root(d.name));
        Object.DestroyImmediate(root);
    }
    public static void Build(){
        foreach(var d in All)MountItem(d);
        AssetDatabase.SaveAssets();
        AssetDatabase.Refresh();
        Verify();
    }
    public static void Verify()
    {
        var sb=new System.Text.StringBuilder();
        sb.AppendLine(Application.unityVersion+" "+SystemInfo.graphicsDeviceName+" "+QualitySettings.activeColorSpace);
        sb.AppendLine("name,seconds,mode,frames,RGBA_bytes,renderers,triangles");
        foreach(var d in All)
        {
            var prefab=Resources.Load<GameObject>("VFX/"+d.name);
            var o=Object.Instantiate(prefab);
            var clip=o.GetComponent<Animator>().runtimeAnimatorController.animationClips.Single();
            if(clip==null||clip.legacy||Mathf.Abs(clip.length-d.duration)>.0001f)throw new Exception("duration "+d.name+" "+clip?.length);
            var sr=o.GetComponentsInChildren<SpriteRenderer>();
            if(sr.Length!=2||sr.Any(r=>r.sharedMaterial==null||!r.sharedMaterial.shader.isSupported))throw new Exception("material "+d.name);
            int bytes=sr.Sum(r=>r.sprite.texture.width*r.sprite.texture.height*4);
            int faces=sr.Sum(r=>r.sprite.triangles.Length/3);
            for(int i=0;i<d.count;i++)
            {
                float t=d.duration*(i+.25f)/d.count;
                clip.SampleAnimation(o,Mathf.Min(d.duration,t));
                foreach(var r in sr) if(!r.sprite||!r.sprite.name.EndsWith("_"+i.ToString("D2")))throw new Exception("sample "+d.name+" "+i+" "+r.sprite?.name);
            }
            clip.SampleAnimation(o,d.duration);
            if(sr.Any(r=>(r.sprite!=null)!=(d.Loop||d.kind=="hold")))throw new Exception("last "+d.name);
            clip.SampleAnimation(o,0);
            if(sr.Any(r=>!r.sprite.name.EndsWith("_00")))throw new Exception("reset "+d.name);
            var animator=o.GetComponent<Animator>();
            animator.Rebind();
            animator.Update(0);
            animator.Play(d.name,0,.566f);
            animator.Update(0);
            int which=Mathf.FloorToInt(.566f*d.count);
            foreach(var r in sr)if(!r.sprite||!r.sprite.name.EndsWith("_"+which.ToString("D2")))throw new Exception("controller "+d.name+" "+r.sprite?.name);
            animator.speed=0;
            animator.Update(.2f);
            if(sr.Any(r=>!r.sprite.name.EndsWith("_"+which.ToString("D2"))))throw new Exception("pause "+d.name);
            animator.speed=1;
            animator.Play(d.name,0,0);animator.Update(0);
            if(sr.Any(r=>!r.sprite.name.EndsWith("_00")))throw new Exception("resume "+d.name);
            animator.Update(d.duration+.0001f);
            if(d.Loop&&sr.Any(r=>!r.sprite||!r.sprite.name.EndsWith("_00")))throw new Exception("seam "+d.name);
            if(!d.Loop&&sr.Any(r=>(r.sprite!=null)!=(d.kind=="hold")))throw new Exception("tail "+d.name);
            o.SetActive(false);o.SetActive(true);
            animator.Play(d.name,0,0);animator.Update(0);
            if(sr.Any(r=>!r.sprite||!r.sprite.name.EndsWith("_00")))throw new Exception("reactivation "+d.name);
            sb.AppendLine($"{d.name},{clip.length:F3},{clip.isLooping},{d.count},{bytes},{sr.Length},{faces}");
            Object.DestroyImmediate(o);
        }
        File.WriteAllText("../Proof/Checked.csv",sb.ToString());
        Debug.Log("Verified RiverPassVFX "+All.Length);
    }
}
