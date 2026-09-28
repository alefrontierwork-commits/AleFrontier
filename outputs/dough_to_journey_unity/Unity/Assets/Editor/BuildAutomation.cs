using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEditor.Build.Reporting;
using DoughJourney;

[Serializable] public class Fixture {public int index;public Run created;public Encounter enc;public Offer offer;public Run[] cardRuns;public Battle[] turns;public Command[] commands;}
[Serializable] public class FixtureSet {public Fixture[] cases;}
public static class BuildAutomation {
    static int assertions;
    static void Require(bool pass,string label){assertions++;if(!pass)throw new Exception(label);}
    static void StatsEqual(Stats a,Stats b,string label){for(int i=0;i<5;i++)Require(a.Get(i)==b.Get(i),label+" stat "+i+": "+a.Get(i)+" != "+b.Get(i));}
    static void UnitEqual(Unit a,Unit b,string label){Require(a.hp==b.hp,label+" hp "+a.hp+" != "+b.hp);Require(a.statuses.Count==b.statuses.Count,label+" status count");for(int i=0;i<a.statuses.Count;i++){var x=a.statuses[i];var y=b.statuses[i];Require(x.kind==y.kind&&x.turns==y.turns&&Math.Abs(x.value-y.value)<.00001&&x.pending==y.pending,label+" status "+x.kind);}}
    public static void Tests(){
        Rules.Load();assertions=0;Require(Rules.Data.toppings.Length==95,"95 ingredients");Require(Rules.Data.skills.Length==11,"11 skills");
        var fixtures=JsonUtility.FromJson<FixtureSet>(Resources.Load<TextAsset>("ParityFixtures").text);
        foreach(var f in fixtures.cases){int i=f.index;string label="Fixture "+i;var rng=new SeedRandom(i+200);var r=Rules.Create("테스트",i%6+1,Rules.Data.portions[i%4].id,new[]{20,70,95}[i%3],Rules.Data.stretches[i%4].id,rng.Next);for(int k=0;k<i%8;k++)Rules.AddTopping(r,Rules.Data.toppings[(i*7+k*13)%95]);if(i%2==1)Rules.Bake(r);
            StatsEqual(r.max,f.created.max,label+" create");Require(r.hp==f.created.hp&&r.mp==f.created.mp&&r.toppings.Count==f.created.toppings.Count,label+" resources");Require(r.rewardStages.SequenceEqual(f.created.rewardStages),label+" reward schedule");
            if(i%2==1)Require(r.pizza.main==f.created.pizza.main&&(r.pizza.sub??"")== (f.created.pizza.sub??"")&&r.pizza.grade==f.created.pizza.grade,label+" bake");
            var offer=Rules.MakeOffer(r,new SeedRandom(i+900).Next);for(int k=0;k<3;k++){var c=offer.cards[k];Require(c.name==f.offer.cards[k].name&&c.tier==f.offer.cards[k].tier,label+" card "+k);var copy=Rules.Copy(r);Rules.ApplyCard(copy,c);StatsEqual(copy.max,f.cardRuns[k].max,label+" apply card "+k);Require(copy.hp==f.cardRuns[k].hp&&copy.mp==f.cardRuns[k].mp,label+" card resources");}
            r.stage=i%10+1;var enc=Rules.Draw(r,new SeedRandom(i+900).Next);Require(enc.enemies.Select(e=>e.topping.id).SequenceEqual(f.enc.enemies.Select(e=>e.topping.id)),label+" draw");r.mp=r.max.mag;var battle=Combat.Start(r,enc);
            for(int k=0;k<f.commands.Length;k++){Combat.TakeTurn(battle,f.commands[k],new SeedRandom(i+900+k).Next);var expected=f.turns[k];UnitEqual(battle.player,expected.player,label+" turn "+k+" player");for(int e=0;e<battle.enemies.Length;e++)UnitEqual(battle.enemies[e],expected.enemies[e],label+" turn "+k+" enemy "+e);Require(battle.mp==expected.mp&&battle.potions==expected.potions&&battle.turn==expected.turn&&(battle.over??"")==(expected.over??""),label+" turn "+k+" state");}
        }
        var basic=Rules.Create("test",1,"small",70,"even",()=>.5);for(int i=0;i<10;i++)Rules.AddTopping(basic,Rules.Data.toppings[i]);Require(basic.toppings.Count==4,"core slot cap");
        var empty=Rules.Create("test",1,"medium",70,"even",()=>.5);var enc2=Rules.Draw(empty,()=>.5);var timed=Combat.Start(empty,enc2);Require(Combat.Tick(timed,10000),"turn timeout signaled");Require(String.IsNullOrEmpty(timed.over),"turn timeout distinct from stage timeout");Combat.Tick(timed,90000);Require(timed.over=="timeout","stage timeout");
        var seen=Rules.Create("test",1,"medium",70,"even",()=>.5);for(int s=1;s<=10;s++){seen.stage=s;Rules.Draw(seen,new SeedRandom(s).Next);}Require(seen.met.Distinct().Count()==16,"16 distinct source encounters");
        string path=Path.GetFullPath("../verification/codex-unit-test.json");var store=new CodexStore(path);store.Data=new CodexData();Rules.Bake(basic);store.Record(basic);store.Record(basic);var loaded=new CodexStore(path);Require(loaded.Data.entries.Count==1&&loaded.Data.entries[0].count==2,"codex persistence and repeat count");
        Directory.CreateDirectory("../verification");File.WriteAllText("../verification/core-tests.json","{\"status\":\"PASS\",\"sourceCommit\":\"8bcb5bd\",\"fixtures\":72,\"assertions\":"+assertions+"}");Debug.Log("DOUGH_TESTS_PASS "+assertions);
    }
    public static void Build(){
        try{
            Tests();
            var scene=EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
            var camera=new GameObject("Camera").AddComponent<Camera>();camera.clearFlags=CameraClearFlags.SolidColor;camera.backgroundColor=Color.black;camera.orthographic=true;camera.gameObject.AddComponent<AudioListener>();
            new GameObject("Dough to Journey").AddComponent<DoughGame>();Directory.CreateDirectory("Assets/Scenes");EditorSceneManager.SaveScene(scene,"Assets/Scenes/DoughJourney.unity");
            EditorBuildSettings.scenes=new[]{new EditorBuildSettingsScene("Assets/Scenes/DoughJourney.unity",true)};
            PlayerSettings.companyName="AleFrontier";PlayerSettings.productName="Dough to Journey";PlayerSettings.defaultScreenWidth=1440;PlayerSettings.defaultScreenHeight=900;PlayerSettings.fullScreenMode=FullScreenMode.Windowed;PlayerSettings.resizableWindow=true;PlayerSettings.runInBackground=true;
            PlayerSettings.SetScriptingBackend(BuildTargetGroup.Standalone,ScriptingImplementation.Mono2x);PlayerSettings.colorSpace=ColorSpace.Gamma;
            var options=new BuildPlayerOptions{scenes=new[]{"Assets/Scenes/DoughJourney.unity"},locationPathName="Builds/Windows/DoughToJourney.exe",target=BuildTarget.StandaloneWindows64,options=BuildOptions.None};
            var report=BuildPipeline.BuildPlayer(options);Require(report.summary.result==BuildResult.Succeeded,"Windows build "+report.summary.result);
            File.WriteAllText("../verification/build.json","{\"status\":\"PASS\",\"errors\":"+report.summary.totalErrors+",\"bytes\":"+report.summary.totalSize+"}");AssetDatabase.SaveAssets();EditorApplication.Exit(0);
        }catch(Exception e){Directory.CreateDirectory("../verification");File.WriteAllText("../verification/failure.txt",e.ToString());Debug.LogException(e);EditorApplication.Exit(1);}
    }
}
