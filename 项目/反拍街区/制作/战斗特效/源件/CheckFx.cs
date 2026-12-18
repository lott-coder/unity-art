using UnityEngine;
using UnityEditor;
using System.Linq;
public class CheckFx {
    public static void Probe() {
      for(int i=0;i<8;i++){
        var go=new GameObject("Test");
        var target=go;
        if((i&4)!=0){target=new GameObject("Child");target.transform.SetParent(go.transform);}
        var sr=target.AddComponent<SpriteRenderer>();
        if((i&2)!=0)go.AddComponent<Animator>();
        var frames=AssetDatabase.LoadAllAssetsAtPath("Assets/Backbeat/Resources/Backbeat/VFX/Art/Hit.png").OfType<Sprite>().OrderBy(s=>s.name).ToArray();
        var path=target==go?"":"Child";
        var b=EditorCurveBinding.PPtrCurve(path, typeof(SpriteRenderer), "m_Sprite");
        var c=new AnimationClip{name="check"+i,legacy=(i%2==0),frameRate=60};
        AnimationUtility.SetObjectReferenceCurve(c,b,new[] {
            new ObjectReferenceKeyframe {time=0, value=frames[0]},
            new ObjectReferenceKeyframe {time=.05f, value=frames[1]},
            new ObjectReferenceKeyframe {time=.10f, value=frames[2]}});
        foreach(string prop in new string[]{})
            AnimationUtility.SetEditorCurve(c,EditorCurveBinding.FloatCurve(path,typeof(SpriteRenderer),prop),AnimationCurve.Linear(0,0,.10f,1));
        sr.sprite=frames.First();
        c.SampleAnimation(go,.07f);
        var block=new MaterialPropertyBlock();sr.GetPropertyBlock(block);
        Debug.Log("TEST "+i+" legacy="+c.legacy+" first="+sr.sprite+" red="+sr.color+" color="+block.GetColor("_Color")+" mat="+sr.sharedMaterial.color);
      }
    }
}

