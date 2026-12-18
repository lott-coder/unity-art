string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/RoleAtelier_01a279af/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/Assemble.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
var mat=AssetDatabase.LoadAssetAtPath<Material>(dir+"Processional.mat");
foreach(string role in new[]{"Knight","Keeper","Guard","Odo"}){
 string src=dir+role+".fbx";
 var root=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(src));root.name=role;
 try {
 var anim=root.GetComponent<Animation>();anim.playAutomatically=false;anim.cullingType=AnimationCullingType.AlwaysAnimate;
 var clips=AssetDatabase.LoadAllAssetsAtPath(src).OfType<AnimationClip>().Where(x=>!x.name.StartsWith("__")).ToArray();
 anim.clip=clips.First(x=>x.name=="Idle");anim.clip.SampleAnimation(root,0f);
 var grip=root.GetComponentsInChildren<Transform>().First(t=>t.name=="Grip");
 foreach(var skin in root.GetComponentsInChildren<SkinnedMeshRenderer>(true)){
  skin.sharedMaterial=mat;skin.localBounds=new Bounds(Vector3.zero,Vector3.one*(role=="Odo"?9f:7f));
  skin.updateWhenOffscreen=false;skin.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.On;skin.receiveShadows=true;
  string n=skin.name;
  if (n!="Regalia" && n!="Flask" && n!="Pavise"){
   var m=new Mesh();skin.BakeMesh(m);
   var end=m.vertices.Select(v=>skin.transform.TransformPoint(v)).OrderByDescending(v=>(v-grip.position).sqrMagnitude).First();
   var tr=new GameObject(n+"Tip").transform;tr.SetParent(grip,false);tr.position=end;
   UnityEngine.Object.DestroyImmediate(m);
  }
  if(role=="Knight" && n!="Regalia" && n!="Greatsword")skin.gameObject.SetActive(false);
 }
 var asset=PrefabUtility.SaveAsPrefabAsset(root,dest+role+".prefab",out bool ok);
 System.IO.File.AppendAllText(status,role+" "+ok+" T "+anim.GetClipCount()+"\n");
 }finally{UnityEngine.Object.DestroyImmediate(root);}
}
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
