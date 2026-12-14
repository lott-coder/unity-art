 static int serial;
 static float floor(string label, bool verbose=false){
  float lowest=100;string hits="";string lowestName="";
  foreach(var r in inst.GetComponentsInChildren<SkinnedMeshRenderer>()){
   r.BakeMesh(baked);baked.GetVertices(vertices);var m=r.transform.localToWorldMatrix;
   float h=10;
   foreach(var v in vertices)h=Math.Min(h,m.m10*v.x+m.m11*v.y+m.m12*v.z+m.m13);
   if(h<lowest){lowest=h;lowestName=r.name;}
   if(h<.045f)hits+=" "+r.name+"="+(h*1000).ToString("F4");
  }
  if(verbose)Say(label+" floor_mm "+(lowest*1000).ToString("F4")+" "+lowestName+" /"+hits);
  return lowest;
 }
 static Mesh baked=new Mesh();static List<Vector3> vertices=new List<Vector3>(48000);
 static void Make(string n){
  var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(P+n+".prefab");
  inst=Obj.Instantiate(prefab);SceneManager.MoveGameObjectToScene(inst,sc);
  actor=inst.GetComponent<Animator>();actor.cullingMode=AnimatorCullingMode.AlwaysAnimate;actor.Rebind();actor.speed=0;actor.Update(0);
  var bones=inst.GetComponentsInChildren<Transform>(true);
  var idle=new Vector3[bones.Length];var run=new Vector3[bones.Length];
  pose("Idle",0);for(int i=0;i<bones.Length;i++)idle[i]=bones[i].position;
  pose("Run",0);for(int i=0;i<bones.Length;i++)run[i]=bones[i].position;
  var a=AssetDatabase.LoadAssetAtPath<AnimationClip>(D+"Motions/Qinghe_Down.anim");
  Say("Down asset "+a.name+" length="+a.length+" fps="+a.frameRate+" loop="+a.isLooping);
  var ctrl=actor.runtimeAnimatorController as AnimatorController;
  Assert(ctrl.layers[0].stateMachine.states.Any(s=>s.state.name=="Down"&&s.state.motion==a),"Wrong motion");
  SceneManager.SetActiveScene(SceneManager.GetActiveScene());
  float all=1,tail=1,held=1;int idx=0;
  for(int f=0;f<=350;f++){
   pose("Down",f/350f);
   float h=floor("frame "+(f*.1f).ToString("F1"),f%10==0||f>338||f<50);
   Assert(Vector3.Distance(inst.transform.position,Vector3.zero)<.000001f,"root drift");
   if(h<all){all=h;idx=f;}
   if(f>=200)tail=Math.Min(h,tail);
   if(f>=280)held=Math.Min(h,held);
  }
  Say("350 intervals min_mm "+(all*1000).ToString("F5")+" at frame "+(idx*.1f)+" | last 15 min_mm "+(tail*1000).ToString("F5")+" | settled min_mm "+(held*1000).ToString("F5"));
  pose("Down",.99f);float live=floor("live 0.99",true);
  Pic("side",90,0,1.68f,new Vector3(0,.311f,0));
  Pic("three",135,24,1.92f,new Vector3(0,.26f,0));
  pose("Down",1);float end=floor("end 1",true);
  if(Application.dataPath.Contains("TSAtelier")){Assert(all>=-.00001f&&live>=0&&end>=0&&held>=0,"Intersection");}
  foreach(var back in new[]{"Idle","Run"}){
   pose("Hit",.45f);pose("Down",.99f);inst.SetActive(false);inst.SetActive(true);
   actor.speed=0;pose(back,0);
   var targetPose=back=="Idle"?idle:run;
   var error=bones.Select((t,i)=>(t.position-targetPose[i]).magnitude).Max();
   Say("Hit -> Down .99 -> disable/enable -> "+back+" max position delta mm="+(1000*error).ToString("F5")+" root="+inst.transform.position);
   Assert(error<.0001f,"reset residue");
  }
  if(!Application.dataPath.Contains("TSAtelier")){
   for(int f=0;f<96;f++){
    string state=f<36?"Down":f<66?"Idle":"Run";float progress=f<36?f/35f:f<66?(f-36)/90f:((f-66)%14)/14f;
    pose(state,progress);Pic("",108,10,2.19f,new Vector3(0,.92f,0));
   }
   Assert(all>=-.00001f&&live>=0&&end>=0&&held>=0,"Intersection");
  }
  Obj.DestroyImmediate(inst);
 }


