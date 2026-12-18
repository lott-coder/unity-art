// Offline import check. Preserve the actual renderer, GUIDs, clip and UV clock.
using System;
using System.Collections.Generic;
using System.Linq;
using System.IO;
using System.Text;
using UnityEditor;
using UnityEngine;
using U=UnityEngine.Object;
public static class Cold{
 public static void Verify(){
  var home=Path.GetFullPath(Path.Combine(Application.dataPath,"../.."));
  if(File.ReadAllText(home+"/owner-BBFX-M10-01a27ce3").Trim()!=Path.Combine(home,"Studio"))throw new Exception("owner");
  var mode=File.ReadAllText(home+"/checkMode").Trim();
  var data=JsonUtility.FromJson<Press.Run>(File.ReadAllText(home+"/Check.json"));
  var summary=new StringBuilder("Key\tPlanned\tSliceList\tLoaded\tUniqueIDs\tIDZero\tRootID\tRoot\tClockSamples\tWrongUV\tWrongRoot\tUniqueNames\tMissing\n");
  var map=new StringBuilder("Key\tSlice\tLocalId\tGuid\tRegion\n");
  const string at="Assets/Backbeat/Resources/Backbeat/VFX/Art/";
  foreach(var row in data.items){
   string k=row.key,path=at+k+".png";
   if(mode=="reload"||mode=="fresh") AssetDatabase.ImportAsset(path,ImportAssetOptions.ForceUpdate|ImportAssetOptions.ForceSynchronousImport);
   var slices=((TextureImporter)AssetImporter.GetAtPath(path)).spritesheet.OrderBy(c=>c.name).ToArray();
   var list=Resources.LoadAll<Sprite>("Backbeat/VFX/Art/"+k);
   var ids=new HashSet<long>();int zero=0;
   foreach(var asset in list){
    AssetDatabase.TryGetGUIDAndLocalFileIdentifier(asset,out string guid,out long id);ids.Add(id);if(id==0)zero++;
    map.AppendLine(string.Join("\t",k,asset.name,id,guid,asset.rect.ToString("F0")));
   }
   var obj=U.Instantiate(Resources.Load<GameObject>("Backbeat/VFX/"+k));var sr=obj.GetComponent<SpriteRenderer>();
   if(!sr.sprite)throw new Exception(k+" no root");
   AssetDatabase.TryGetGUIDAndLocalFileIdentifier(sr.sprite,out string baseGuid,out long rootId);
   var clip=obj.GetComponent<Animation>().clip;var texture=sr.sprite.texture;
   int count=0,error=0,root=0,len=row.steps.Sum();int i=0,mark=0;
   for(int tick=0;tick<=len;tick++){
    while(i<row.steps.Length-1&&mark+row.steps[i]<=tick)mark+=row.steps[i++];
    clip.SampleAnimation(obj,row.controlled?(float)tick/len*(clip.length-.0001f):tick/60f);
    var block=new MaterialPropertyBlock();sr.GetPropertyBlock(block);
    var xy=sr.sprite.rect.position+new Vector2(block.GetFloat("_CelX")*texture.width,block.GetFloat("_CelY")*texture.height);
    if(Vector2.Distance(xy,slices[i].rect.position)>.02f||block.GetFloat("_Exposure")!=(tick<len||row.controlled?1:0))error++;
    if(sr.sprite.name!=slices[0].name||sr.sprite.texture!=texture||baseGuid!=AssetDatabase.AssetPathToGUID(path))root++;
    count++;
   }
   var missing=slices.Where(a=>!list.Any(c=>c.name==a.name&&a.rect==c.rect)).Select(a=>a.name);
   summary.AppendLine(string.Join("\t",k,row.steps.Length,slices.Length,list.Length,ids.Count,zero,rootId,sr.sprite.name,count,error,root,list.Select(c=>c.name).Distinct().Count(),string.Join(",",missing)));
   U.DestroyImmediate(obj);
  }
  File.WriteAllText(home+"/Review/"+mode+".tsv",summary.ToString());
  File.WriteAllText(home+"/Review/"+mode+"IDs.tsv",map.ToString());
  if(mode=="fresh")Press.Verify();
  Debug.Log("M10-IMPORT "+mode+" "+data.items.Length);
 }
}

