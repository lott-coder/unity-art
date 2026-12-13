using System.Collections;
using System.Linq;
using UnityEngine;
using UnityEngine.TestTools;
using NUnit.Framework;
namespace DawnRail.Enemies.Tests {
public partial class EnemyBattleTests {
 [UnityTest] public IEnumerator NightStagFrames(){yield return CheckModel(EnemyKind.Stag,"BeaconR");}
 [UnityTest] public IEnumerator NightRayFrames(){yield return CheckModel(EnemyKind.Ray,"FanR");}
 [UnityTest] public IEnumerator NightConductorFrames(){yield return CheckModel(EnemyKind.Conductor,"MantleR");}
 [UnityTest] public IEnumerator NightPuppetFrames(){yield return CheckModel(EnemyKind.Puppet,"ArmR");}
 [UnityTest] public IEnumerator NightCrowFrames(){yield return CheckModel(EnemyKind.Crow,"WingR");}
 IEnumerator CheckModel(EnemyKind kind,string joint){
    var view=Child("Frame camera",new Vector3(0,2,-4)).AddComponent<Camera>();
    view.enabled=false; battle.Configure(player,view);
    var e=Spawn(kind,3f);battle.enabled=false;
    var anim=Art(e,kind.ToString());
    var bn=anim.GetComponentsInChildren<Transform>().First(t=>t.name==joint);
    Until(()=>e.Locked);
    var rot=bn.localRotation;var scale=bn.localScale;
    yield return null;yield return null;
    Capture(e,view,"First");
    if(e.IsBoss){
       CrossHalf(e); Until(()=>e.State==EnemyState.Transition);
       Until(()=>e.State==EnemyState.Windup);
       battle.Advance(.12f);
       Assert.That(e.Phase,Is.EqualTo(2));
    }else{
       player.transform.rotation=Quaternion.LookRotation(e.Root.position);
       Input("Parry");Until(()=>e.State==EnemyState.Parried);
       battle.Advance(.155f);
    }
    yield return null;yield return null;
    var angle=Quaternion.Angle(rot,bn.localRotation);var size=Vector3.Distance(scale,bn.localScale);
    Debug.Log("CUE "+kind+" "+joint+" angle "+angle+" scale change "+size);
    Capture(e,view,"Second");
    Assert.IsTrue(angle>12f || size>.8f);
 }
}
}

