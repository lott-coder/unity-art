string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"D:/やりたい放題/类魂游戏_clone_0/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/FinalIds.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
var scene=UnityEditor.SceneManagement.EditorSceneManager.NewPreviewScene();
var target=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
var old=RenderTexture.active;
var tex=new Texture2D(1280,720,TextureFormat.RGB24,false);
try {
GameObject Spawn(string n){var go=new GameObject(n);UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(go,scene);return go;}
GameObject Model(string n,Vector3 pos,float turn){
 var go=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(dest+n+".prefab"),scene);
 go.transform.SetPositionAndRotation(pos,Quaternion.Euler(0,turn,0));
 return go;
}
void LightAt(Vector3 pos,Color color,float power){
 var l=Spawn("studio").AddComponent<Light>();l.type=LightType.Directional;l.color=color;l.intensity=power;l.transform.rotation=Quaternion.LookRotation(-pos);
}
LightAt(new Vector3(3,4,-2),new Color(1,.8f,.61f),1.09f);
LightAt(new Vector3(-4,2,-1),new Color(.5f,.67f,.93f),.86f);
LightAt(new Vector3(1,3,4),new Color(1,.89f,.74f),1.15f);
var cam=Spawn("review").AddComponent<Camera>();cam.scene=scene;cam.fieldOfView=59;cam.nearClipPlane=.085f;cam.farClipPlane=240;cam.backgroundColor=new Color(.098f,.115f,.155f);cam.clearFlags=CameraClearFlags.SolidColor;cam.targetTexture=target;cam.enabled=false;
void Shoot(string name,Vector3 eye,Vector3 focus,float fov=59f){
 cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(focus-eye));cam.fieldOfView=fov;
 var dup=new List<GameObject>();
 foreach(var o in scene.GetRootGameObjects()){
 if(!o.activeSelf||!o.GetComponent<Animation>())continue;var fresh=UnityEngine.Object.Instantiate(o);UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(fresh,scene);o.SetActive(false);dup.Add(o);dup.Add(fresh);
 }
 cam.Render();
 for(int i=0;i<dup.Count;i+=2){UnityEngine.Object.DestroyImmediate(dup[i+1]);dup[i].SetActive(true);}RenderTexture.active=target;tex.ReadPixels(new Rect(0,0,1280,720),0,0);tex.Apply();
 System.IO.File.WriteAllBytes(@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/"+name+".png",tex.EncodeToPNG());
}
void Pose(GameObject go,string n,float u){
 var a=go.GetComponent<Animation>().GetClip(n);
 a.SampleAnimation(go,u*a.length);
 foreach(var s in go.GetComponentsInChildren<SkinnedMeshRenderer>())s.updateWhenOffscreen=true;
}

void Equip(GameObject h,int gear,bool loan=false){
 int i=0;foreach(var g in new[]{"Greatsword","Dagger","Staff"})h.transform.Find(g).gameObject.SetActive(gear==i++);
 if(h.transform.Find("Borrowed"))h.transform.Find("Borrowed").gameObject.SetActive(loan);
}
var k=Model("Knight",Vector3.zero,35);
var f=Model("Ferryman",new Vector3(-.91f,0,0),150);
var o=Model("Oath",new Vector3(.93f,0,0),206);

k.SetActive(false);
Pose(f,"Idle",.14f);Pose(o,"StaffIdle",.1f);Equip(o,2);
void Pair(string name,float yaw){
 f.transform.SetPositionAndRotation(new Vector3(-.81f,0,0),Quaternion.Euler(0,yaw,0));o.transform.SetPositionAndRotation(new Vector3(1.19f,0,0),Quaternion.Euler(0,yaw,0));
 Shoot(name,new Vector3(0,1.22f,-5.57f),new Vector3(0,1.35f,0),32);
}
Pair("RiverFace",176);Pair("RiverProfile",91);Pair("RiverBack",8);
f.SetActive(false);
var b=Model("Oath",new Vector3(1.93f,0,0),206);
var a=Model("Oath",new Vector3(-1.8f,0,0),169);
o.transform.SetPositionAndRotation(Vector3.zero,Quaternion.Euler(0,142,0));
Equip(a,2);Pose(a,"StaffIdle",.1f);
Equip(o,1);Pose(o,"DaggerIdle",.32f);
Equip(b,0,true);Pose(b,"Held",.32f);
Shoot("RiverPhases",new Vector3(.04f,1.25f,-6.15f),new Vector3(0,1.49f,0),32);
Equip(a,0);Pose(a,"Brace",.84f);Equip(o,0,true);Pose(o,"Borrow",.88f);Equip(b,0,true);Pose(b,"Crash",.325f);
Shoot("RiverPower",new Vector3(.04f,1.25f,-6.15f),new Vector3(0,1.49f,0),32);
Equip(a,0);Pose(a,"Light",.25f);Equip(o,0);Pose(o,"Heavy",.38f);Equip(b,0);Pose(b,"Crash",.62f);
Shoot("RiverWeight",new Vector3(.04f,1.25f,-6.15f),new Vector3(0,1.49f,0),32);
}finally{RenderTexture.active=old;RenderTexture.ReleaseTemporary(target);UnityEngine.Object.DestroyImmediate(tex);UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);}
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
