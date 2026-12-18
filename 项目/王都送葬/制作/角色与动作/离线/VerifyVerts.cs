string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"D:/やりたい放題/类魂游戏_clone_0/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/VerifyVerts.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
var names=new[]{"Knight","Keeper","Guard","Odo"};
var txt=new System.Text.StringBuilder();var report=new System.Text.StringBuilder("Role,Name,Seconds,Loop,SampleCount,HeadMin,HeadMax,GripTravel,LoopError,FloorMin,FloorMax\n");
var scene=UnityEditor.SceneManagement.EditorSceneManager.NewPreviewScene();
try{
foreach(string n in names){
 var src=AssetDatabase.LoadAssetAtPath<GameObject>(dest+n+".prefab");
 var go=(GameObject)PrefabUtility.InstantiatePrefab(src,scene);var ani=go.GetComponent<Animation>();
 var nodes=go.GetComponentsInChildren<Transform>(true);var skins=go.GetComponentsInChildren<SkinnedMeshRenderer>(true);
 var found=nodes.ToDictionary(t=>t.name,t=>t);var grip=found["Grip"];var head=found["Head"];
 int tris=0;
 foreach(string nm in n=="Knight"?new[]{"GreatswordTip","DaggerTip","StaffTip"}:new[]{n=="Keeper"?"Dagger.001Tip":n=="Guard"?"VowTip":"TollTip"})
 if(!grip.Find(nm))throw new Exception("tip missing "+nm);
 foreach(var sk in skins){
 if(!sk.sharedMesh || !sk.sharedMaterial || !sk.sharedMaterial.mainTexture || !sk.sharedMaterial.GetTexture("_BumpMap") || !sk.sharedMaterial.GetTexture("_MetallicGlossMap") || sk.bones.Any(x=>!x))throw new Exception(n+" missing dependency "+sk.name);
 if(sk.gameObject.activeSelf)tris+=(int)sk.sharedMesh.GetIndexCount(0)/3;
 }
 var clips=AnimationUtility.GetAnimationClips(go).Distinct().ToList();
 var mesh=new Mesh();var body=go.transform.Find("Regalia").GetComponent<SkinnedMeshRenderer>();
 ani.clip.SampleAnimation(go,0);body.BakeMesh(mesh);mesh.RecalculateBounds();var box=mesh.bounds;
 txt.AppendLine(n+" "+clips.Count+" clips, "+tris+" tris, rest "+box.min.ToString("F3")+".."+box.max.ToString("F3")+" arm "+grip.position.ToString("F3"));
 foreach(var clip in clips){
 if(!clip.legacy||clip.length<=0||ani.GetClip(clip.name)!=clip)throw new Exception("bad clip "+clip.name);
 var missing=AnimationUtility.GetCurveBindings(clip).Where(b=>b.path!=""&&!go.transform.Find(b.path)).ToArray();
 if (missing.Length>0)throw new Exception(missing[0].path+" missing");
 int samples=Mathf.CeilToInt(clip.length*60);
 var verts=new List<Vector3>();float minFloor=10, maxFloor=-10;
 float min=99,max=-99,path=0;Vector3 last=default;Vector3[] zero=null;
 for(int i=0;i<=samples;i++){
  clip.SampleAnimation(go,clip.length*i/samples);var p=grip.position;
 if (new[]{"Roll","Rise","Death","Idle","Run","Walk","Break","Art","Heavy","Sweep","Delay","Stumble"}.Contains(clip.name)){
  body.BakeMesh(mesh);
  mesh.GetVertices(verts);int idV=0;
  for(int v=1;v<verts.Count;v++) if(verts[v].z<verts[idV].z)idV=v;
  float low=body.transform.TransformPoint(verts[idV]).y;
  if(i==0){minFloor=999;maxFloor=-999;}
  minFloor=Mathf.Min(low,minFloor);maxFloor=Mathf.Max(low,maxFloor);
 }
  if(i==0)zero=nodes.Select(x=>x.position).ToArray();
  if(i>0)path+=Vector3.Distance(p,last);last=p;
  if(float.IsNaN(p.sqrMagnitude)||p.sqrMagnitude>25)throw new Exception("bad pose "+clip.name);
  min=Mathf.Min(min,head.position.y);max=Mathf.Max(max,head.position.y);
 }
 bool loop=clip.wrapMode==WrapMode.Loop;float err=loop?nodes.Select((q,i)=>Vector3.Distance(q.position,zero[i])).Max():0;
 report.AppendLine($"{n},{clip.name},{clip.length:F4},{loop},{samples+1},{min:F3},{max:F3},{path:F3},{err:F5},{(minFloor>9?"":minFloor.ToString("F4"))},{(maxFloor< -9?"":maxFloor.ToString("F4"))}");
 }
 UnityEngine.Object.DestroyImmediate(mesh);
}
foreach(string key in new[]{"Chisel","Livery","MetalGloss"}){var tex=AssetDatabase.LoadAssetAtPath<Texture2D>(dir+key+".png");txt.AppendLine(key+" "+tex.width+" "+tex.format+" "+UnityEngine.Profiling.Profiler.GetRuntimeMemorySizeLong(tex));}
}finally{UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);}
System.IO.File.WriteAllText(@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/Clips.csv",report.ToString());System.IO.File.AppendAllText(status,txt.ToString());
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
