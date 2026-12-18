string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"D:/やりたい放題/类魂游戏_clone_0/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/Reel.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
var scene=UnityEditor.SceneManagement.EditorSceneManager.NewPreviewScene();
string frames=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/motion";System.IO.Directory.CreateDirectory(frames);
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
var cam=Spawn("review").AddComponent<Camera>();cam.scene=scene;cam.fieldOfView=59;cam.nearClipPlane=.085f;cam.farClipPlane=240;cam.backgroundColor=new Color(.135f,.153f,.189f);cam.clearFlags=CameraClearFlags.SolidColor;cam.targetTexture=target;cam.enabled=false;
void Shoot(string name,Vector3 eye,Vector3 focus,float fov=59f){
 cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(focus-eye));cam.fieldOfView=fov;
 var dup=new List<GameObject>();
 foreach(var o in scene.GetRootGameObjects()){
 if(!o.activeSelf||!o.GetComponent<Animation>())continue;var fresh=UnityEngine.Object.Instantiate(o);UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(fresh,scene);o.SetActive(false);dup.Add(o);dup.Add(fresh);
 }
 cam.Render();
 for(int i=0;i<dup.Count;i+=2){UnityEngine.Object.DestroyImmediate(dup[i+1]);dup[i].SetActive(true);}RenderTexture.active=target;tex.ReadPixels(new Rect(0,0,1280,720),0,0);tex.Apply();
 System.IO.File.WriteAllBytes(frames+"/"+name+".jpg",tex.EncodeToJPG(95));
}
void Pose(GameObject go,string n,float u){
 var a=go.GetComponent<Animation>().GetClip(n);
 a.SampleAnimation(go,u*a.length);
 foreach(var s in go.GetComponentsInChildren<SkinnedMeshRenderer>())s.updateWhenOffscreen=true;
}

int frame=0;
void Take(string role,string clip,float seconds,float rotate=155f,int gear=0,int repeats=1){
 var hero=Model(role,Vector3.zero,rotate);
 if(role=="Knight"){
 int x=0;foreach(var n in new[]{"Greatsword","Dagger","Staff"})hero.transform.Find(n).gameObject.SetActive(x++==gear && clip!="Rise");
 hero.transform.Find("Flask").gameObject.SetActive(clip=="Heal");
 }
 float tall=role=="Odo"?1.39f:1;
 int count=Mathf.RoundToInt(seconds*30);
 System.IO.File.AppendAllText(status,$"{frame} {role} {clip} {seconds}\n");
 for(int i=0;i<count*repeats;i++){
  Pose(hero,clip,(float)(i%count)/count);
  bool attack=new[]{"Art","Heavy","Delay","Sweep","StaffArt","Follow","Light","Detonate"}.Contains(clip);
  Shoot(frame.ToString("D5"),new Vector3(.14f,1.37f,-(attack?4.6f:3.36f))*tall,new Vector3(0,attack?1.41f:1.02f,0)*tall,40.5f);
  frame++;
 }
 UnityEngine.Object.DestroyImmediate(hero);
}
Take("Knight","Idle",2.1f,19);
Take("Knight","Run",.6f,-39,0,3);
Take("Knight","Stop",.23f,-39);
Take("Knight","Roll",.54f,57);
Take("Knight","Parry",.19f,139);
Take("Knight","Borrow",.5f,139);
Take("Knight","Stumble",.43f,139);
Take("Knight","Art",1.32f,128);
Take("Knight","DaggerArt",.66f,116,1);
Take("Knight","Follow",.59f,116,1);
Take("Knight","StaffArt",.72f,145,2);
Take("Knight","Detonate",.36f,145,2);
Take("Keeper","Light",1.30f,144);
Take("Guard","Guard",1.3f,198);
Take("Guard","Heavy",1.63f,198);
Take("Odo","Delay",2.06f,158);
Take("Odo","Sweep",1.82f,158);
Take("Odo","Recover",.59f,158);
Take("Odo","Brace",.84f,188);
Take("Odo","Follow",.99f,188);
Take("Odo","Recover",.59f,188);
}finally{RenderTexture.active=old;RenderTexture.ReleaseTemporary(target);UnityEngine.Object.DestroyImmediate(tex);UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);}
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
