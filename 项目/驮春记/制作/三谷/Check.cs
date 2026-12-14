var temp=System.IO.Path.GetTempPath()+"tcValleyBuild/";
var path="D:/DevelopTools/Unity资深美术/项目/驮春记/制作/三谷/预览/副本检查.txt";
var log=new List<string>();var issues=new List<string>();var used=new HashSet<string>();
Vector3 V(Newtonsoft.Json.Linq.JToken a)=>new Vector3((float)a[0],(float)a[1],(float)a[2]);
log.Add(Application.dataPath+" | "+Application.unityVersion+" | "+SystemInfo.graphicsDeviceName);
var scene=UnityEditor.SceneManagement.EditorSceneManager.NewPreviewScene();
try{
foreach(var file in new[]{"Xingxibu","Fengzhengya","Dongxingtai"}){
 var pf="Assets/Resources/Valleys/"+file+".prefab";
 var pref=AssetDatabase.LoadAssetAtPath<GameObject>(pf);
 if(pref==null)throw new Exception(pf);
 foreach(var s in AssetDatabase.GetDependencies(pf,true))used.Add(s);
 var root=((GameObject)PrefabUtility.InstantiatePrefab(pref,scene)).transform;
 var mf=root.GetComponentsInChildren<MeshFilter>(true);var mr=root.GetComponentsInChildren<MeshRenderer>(true);
 var tiles=root.GetComponentsInChildren<MeshCollider>(true).Where(a=>a.name=="Deck"||a.transform.parent.name=="Terrain").ToArray();
 log.Add(file+" | meshes "+mf.Length+" | slots "+mr.Length+" | triangles incl. inactive "+mf.Sum(m=>m.sharedMesh.triangles.Length/3)+" | walk surfaces "+string.Join(",",tiles.Select(a=>a.name)));
 if(mr.Any(a=>!a.sharedMaterial||!a.sharedMaterial.mainTexture||!a.sharedMaterial.shader.isSupported))issues.Add(file+" material");
 if(tiles.Any(a=>!a.sharedMesh))issues.Add(file+" collision");
 if(root.GetComponentsInChildren<Transform>(true).Any(a=>GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(a.gameObject)>0))issues.Add(file+" scripts");
 foreach(var name in new[]{"Spawn","Fork","Encounter1","Encounter2","Tea","Boss","Token","Retry1","Retry2","Retry3","SideExit"}){
  var t=root.Find("Anchors/"+name);
  if(!t)issues.Add(file+" missing "+name);
 }
 foreach(var n in new[]{"Main","Side"}){
  var bridge=root.Find(n+"Bridge");
  if(!bridge)continue;
  var mid=bridge.TransformPoint(new Vector3(0,0,3.5f));
  bool HitAny()=>tiles.Any(a=>a.enabled&&a.gameObject.activeInHierarchy&&a.Raycast(new Ray(mid+Vector3.up*2,Vector3.down),out var h,2.5f));
  bool before=HitAny();
  bridge.gameObject.SetActive(true);root.Find(n+"Root").gameObject.SetActive(false);Physics.SyncTransforms();
  bool after=HitAny();if(before||!after)issues.Add(file+" "+n+" bridge");
  log.Add(n+" midpoint "+mid+" closed="+before+" open="+after);
 }
 var data=Newtonsoft.Json.Linq.JObject.Parse(System.IO.File.ReadAllText(temp+file+"-points.json"));
 foreach(var line in data){
  int holes=0,total=0;float maxdiff=0,dymax=0,drop=0;Vector3 bad=Vector3.zero;
  var v=V(line.Value[0]);float y=v.y+.03f;
  foreach(var point in line.Value){
   var p=V(point);total++;if(line.Key.StartsWith("Field"))y=p.y+.03f;
   var ray=new Ray(new Vector3(p.x,y+1.1f,p.z),Vector3.down);
   float nearest=2.25f;bool found=false;float next=y;
   foreach(var floor in tiles){
    if(!floor.enabled||!floor.gameObject.activeInHierarchy||!floor.Raycast(ray,out var hit,3.35f))continue;
    var dy=hit.point.y-y;if(dy>.52f||Mathf.Abs(dy)>=nearest)continue;
    nearest=Mathf.Abs(dy);next=hit.point.y+.03f;found=true;
   }
   if(!found){if(holes==0)bad=p;holes++;y=p.y+.03f;continue;}
   dymax=Mathf.Max(dymax,next-y);drop=Mathf.Max(drop,y-next);y=next;
   maxdiff=Mathf.Max(maxdiff,Mathf.Abs(y-p.y-.03f));
  }
  if(holes>0)issues.Add(file+" "+line.Key+" missing "+holes+"/"+total+" at "+bad);
  log.Add(line.Key+" samples="+total+" holes="+holes+" maxUp="+dymax.ToString("F3")+" maxDown="+drop.ToString("F3")+" deltaPlan="+maxdiff.ToString("F3"));
 }
 foreach(var t in root.GetComponentsInChildren<Transform>(true)){
  if(t.name=="Winter"||t.name=="WinterRill"||t.name=="Frozen")t.gameObject.SetActive(false);
  if(t.name=="Spring"||t.name=="Thawed"||t.name=="SpringRill"||t.name=="SpringFont")t.gameObject.SetActive(true);
 }
 foreach(var a in root.GetComponentsInChildren<Animation>()){
  var t=a.transform;var clip=a.clip;
  if(!clip){issues.Add("Missing clip "+a.name);continue;}
  clip.SampleAnimation(a.gameObject,0);var q=t.localRotation;var p=t.localPosition;
  float reach=0,angle=0;
  for(int k=1;k<=96;k++){
   clip.SampleAnimation(a.gameObject,clip.length*k/96f);
   reach=Mathf.Max(reach,Vector3.Distance(p,t.localPosition));angle=Mathf.Max(angle,Quaternion.Angle(q,t.localRotation));
  }
  float err=Vector3.Distance(p,t.localPosition)+Quaternion.Angle(q,t.localRotation);
  if(err>.1f||reach+angle<.015f)issues.Add(file+" "+clip.name+" max="+(reach+angle)+" error="+err);
  log.Add("loop "+clip.name+" "+clip.length.ToString("F2")+"s maxMotion="+reach.ToString("F3")+"m "+angle.ToString("F1")+"deg seam="+err.ToString("F4"));
 }
 UnityEngine.Object.DestroyImmediate(root.gameObject);
}
}finally{UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);}
foreach(var p in AssetDatabase.FindAssets("t:Mesh", new[]{"Assets/ApricotValleys/Forms"}).Select(k=>AssetDatabase.GUIDToAssetPath(k)).Where(p=>!used.Contains(p)))log.Add("unused "+p);
log.Add("Issues="+issues.Count);log.AddRange(issues);System.IO.File.WriteAllLines(path,log);return issues;
