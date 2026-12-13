// Copy into the Editor folder of a disposable, isolated import project only.
// No asset generation. Check baked PCM clips and export an importer report.
using System;
using System.IO;
using System.Linq;
using System.Text;
using UnityEngine;
using UnityEditor;

public static class AudioCheck
{
    public static void Run()
    {
        const string basePath = "Assets/Resources/TideAudio/";
        var files = Directory.GetFiles(basePath,"*.wav",SearchOption.AllDirectories);
        Array.Sort(files, StringComparer.Ordinal);
        var report = new StringBuilder("Key,GUID,Frames,Rate,Channels,LoadType,Format,Preload,Verified\n");
        var fail = 0;
        foreach (var source in files)
        {
            var path = source.Replace('\\','/');
            var importer = (AudioImporter)AssetImporter.GetAtPath(path);
            var sample = importer.defaultSampleSettings;
            bool stream = (path.Contains("/Music/") && new FileInfo(path).Length > 10 * 192000) || path.Contains("/Ambience/");
            sample.loadType = stream ? AudioClipLoadType.Streaming : AudioClipLoadType.DecompressOnLoad;
            sample.compressionFormat = AudioCompressionFormat.PCM;
            sample.sampleRateSetting = AudioSampleRateSetting.PreserveSampleRate;
            importer.forceToMono = false;
            importer.preloadAudioData = !stream;
            importer.loadInBackground = false;
            importer.ambisonic = false;
            importer.defaultSampleSettings = sample;
            importer.SaveAndReimport();
            var key = path.Substring(basePath.Length, path.Length-basePath.Length-4);
            var clip = Resources.Load<AudioClip>("TideAudio/" + key);
            importer = (AudioImporter)AssetImporter.GetAtPath(path);
            sample = importer.defaultSampleSettings;
            int frames = (int)(new FileInfo(path).Length-44)/4;
            bool match = clip && clip.samples == frames && clip.frequency == 48000 && clip.channels == 2
                && clip.loadType == (stream ? AudioClipLoadType.Streaming : AudioClipLoadType.DecompressOnLoad)
                && sample.compressionFormat == AudioCompressionFormat.PCM && importer.preloadAudioData != stream;
            if (!match) ++fail;
            report.AppendLine($"{key},{AssetDatabase.AssetPathToGUID(path)},{clip?.samples},{clip?.frequency},{clip?.channels},{sample.loadType},{sample.compressionFormat},{importer.preloadAudioData},{match}");
        }
        AssetDatabase.SaveAssets();
        File.WriteAllText("UnityAudio.csv", report.ToString());
        Debug.Log("Tide audio verified " + (files.Length-fail) + " / " + files.Length);
        if(fail > 0 || files.Length != 38) EditorApplication.Exit(2);
    }
}
