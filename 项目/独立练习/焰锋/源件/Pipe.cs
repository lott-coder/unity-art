using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;
public class Pipe
{
    public static void Configure()
    {
        var path="Assets/StudyPipeline.asset";
        var p=AssetDatabase.LoadAssetAtPath<UniversalRenderPipelineAsset>(path);
        if (!p) {
            var r=ScriptableObject.CreateInstance<UniversalRendererData>();
            r.postProcessData=AssetDatabase.LoadAssetAtPath<PostProcessData>("Packages/com.unity.render-pipelines.universal/Runtime/Data/PostProcessData.asset");
            AssetDatabase.CreateAsset(r,"Assets/StudyRenderer.asset");
            p=UniversalRenderPipelineAsset.Create(r);
            AssetDatabase.CreateAsset(p,path);
        }
        p.supportsHDR=true; p.msaaSampleCount=1;
        GraphicsSettings.renderPipelineAsset=p;
        QualitySettings.renderPipeline=p;
        PlayerSettings.colorSpace=ColorSpace.Linear;
        AssetDatabase.SaveAssets();
        Debug.Log("Study setup "+p+" "+SystemInfo.graphicsDeviceName+" compute "+SystemInfo.supportsComputeShaders);
    }
}