string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"D:/やりたい放題/类魂游戏_clone_0/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
var scene=UnityEditor.SceneManagement.EditorSceneManager.NewPreviewScene();var report=new List<string>();
try{
 var go=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(dest+"Knight.prefab"),scene);
 var sk=go.transform.Find("Regalia").GetComponent<SkinnedMeshRenderer>();var mesh=new Mesh();var a=go.GetComponent<Animation>();var ts=go.GetComponentsInChildren<Transform>().ToDictionary(x=>x.name);
 foreach(var name in new[]{"Roll","Death","Heavy","Run"}){
 var clip=a.GetClip(name);var pos=new List<Vector3>();
 for(int j=0;j<=16;j++){
 clip.SampleAnimation(go,clip.length*j/16);
 sk.BakeMesh(mesh);mesh.GetVertices(pos);int k=0;for(int i=1;i<pos.Count;i++)if(pos[i].z<pos[k].z)k=i;
 if(name!="Roll"&&pos[k].z>-.021)continue;
 report.Add(name+j+" "+k+" "+sk.transform.TransformPoint(pos[k]).y.ToString("F3")+" hips "+ts["Hips"].position.y.ToString("F3")+" head "+ts["Head"].position.y.ToString("F3")+" boot "+ts["BootR"].position.y.ToString("F3"));
 }}
 UnityEngine.Object.DestroyImmediate(mesh);
}finally{UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);}
return report;
