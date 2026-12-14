// For import verification in an empty 2021.3.53f1 studio project only. Never copied to the game.
using UnityEngine;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Text;
public static class Studio {
    public static void Print(){
        var b=new StringBuilder("key,frames,channels,frequency,load,preload,compression,quality,guid\n");
        var paths=Directory.GetFiles("Assets/Resources","*.wav",SearchOption.AllDirectories).Select(p=>p.Replace('\\','/')).OrderBy(p=>p);
        foreach(var p in paths){
            var key=p.Substring("Assets/Resources/".Length,p.Length-"Assets/Resources/".Length-4);
            var a=AssetImporter.GetAtPath(p) as AudioImporter;
            bool stream=key.StartsWith("Ambience/") || new string[]{"Winter","Stage1","Stage2","Stage3","Battle","Boss","BossHalf","Return","Spring","Ending"}.Contains(key.Split('/')[1]);
            var settings=a.defaultSampleSettings;
            settings.loadType=stream? AudioClipLoadType.Streaming: AudioClipLoadType.DecompressOnLoad;
            settings.compressionFormat=stream? AudioCompressionFormat.Vorbis: AudioCompressionFormat.PCM;
            settings.sampleRateSetting=AudioSampleRateSetting.PreserveSampleRate;
            settings.quality=stream?.86f:1f;
            a.defaultSampleSettings=settings;
            a.forceToMono=false;
            a.ambisonic=false;
            a.loadInBackground=false;
            a.preloadAudioData=!stream;
            a.SaveAndReimport();
            var clip=Resources.Load<AudioClip>(key);
            if (clip==null || clip.frequency!=48000 || clip.channels!=2 || clip.loadType!=settings.loadType) throw new Exception("Failed to load "+key);
            if(!stream){
                var samples=new float[clip.channels*clip.samples];
                if(!clip.GetData(samples,0) || samples.Max()<.0001f) throw new Exception("No PCM data "+key);
            }
            b.AppendLine(String.Join(",",key,clip.samples,clip.channels,clip.frequency,clip.loadType,clip.preloadAudioData,a.defaultSampleSettings.compressionFormat,a.defaultSampleSettings.quality.ToString("0.00",System.Globalization.CultureInfo.InvariantCulture),AssetDatabase.AssetPathToGUID(p)));
            Resources.UnloadAsset(clip);
        }
        File.WriteAllText("UnityAudio.csv",b.ToString());
        Debug.Log("Spring audio verified");
    }
}

