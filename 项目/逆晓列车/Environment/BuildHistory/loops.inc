    static void Turn(GameObject rootObj,string part,Vector3 axis,float seconds){
        string file="NX_"+rootObj.name+"_"+part;
        var node=rootObj.transform.Find(part);
        Check(node,file);
        var path=root+"Motion/"+file+".anim";
        var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(path);
        if(!clip){clip=new AnimationClip{legacy=true,name=file};AssetDatabase.CreateAsset(clip,path);}
        clip.ClearCurves();clip.frameRate=30;clip.wrapMode=WrapMode.Loop;
        for(int c=0;c<4;c++){
            var keys=new Keyframe[17];
            for(int j=0;j<=16;j++){
                float a=j*Mathf.PI/16f;
                float v=c==3?Mathf.Cos(a):axis[c]*Mathf.Sin(a);
                float dv=(c==3?-Mathf.Sin(a):axis[c]*Mathf.Cos(a))*Mathf.PI/seconds;
                keys[j]=new Keyframe(seconds*j/16f,v,dv,dv);
            }
            clip.SetCurve("",typeof(Transform),"localRotation."+"xyzw"[c],new AnimationCurve(keys));
        }
        clip.EnsureQuaternionContinuity();EditorUtility.SetDirty(clip);
        var a0=node.gameObject.AddComponent<Animation>();
        a0.AddClip(clip,file);a0.clip=clip;a0.playAutomatically=true;a0.wrapMode=WrapMode.Loop;
    }
    static void Motion(GameObject go){
        switch(go.name){
            case "WindVane":Turn(go,"Rotor",Vector3.back,4.8f);break;
            case "WindPad":Turn(go,"Rotor",Vector3.up,3.2f);break;
            case "ReverseDial":Turn(go,"Hands",Vector3.back,13);Turn(go,"Escapement",Vector3.forward,52);break;
            case "SolarFurnace":Turn(go,"Heliostats",Vector3.forward,32);break;
        }
    }
    static void TestMotion(){
        int count=0;
        foreach(string id in new[]{"ReverseDial","SolarFurnace","WindVane","WindPad"}){
            var obj=(GameObject)PrefabUtility.InstantiatePrefab(Prefab(id));
            foreach(var anim in obj.GetComponentsInChildren<Animation>()){
                var clip=anim.clip;
                Check(clip&&clip.legacy&&clip.wrapMode==WrapMode.Loop&&anim.playAutomatically,id+" autoplay");
                var axis=id=="WindPad"?Vector3.up:(anim.name=="Rotor"||anim.name=="Hands"?Vector3.back:Vector3.forward);
                for(int q=0;q<8;q++){
                    clip.SampleAnimation(anim.gameObject,q*clip.length/8);
                    Check(Quaternion.Angle(anim.transform.localRotation,Quaternion.AngleAxis(q*45,axis))<.15f,id+" phase "+q);
                }
                count++;
            }
            Object.DestroyImmediate(obj);
        }
        Check(count==5,"loops "+count);
    }
