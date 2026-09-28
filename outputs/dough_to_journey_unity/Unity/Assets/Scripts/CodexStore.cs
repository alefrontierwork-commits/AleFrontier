using System;
using System.IO;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace DoughJourney {
[Serializable] public class CodexEntry {public string key,title,lastName,bestGrade;public int count;public string[] lastToppings;}
[Serializable] public class CodexData {public int version=1;public bool hasPlayed;public List<CodexEntry> entries=new List<CodexEntry>();}
public sealed class CodexStore {
    public CodexData Data=new CodexData();public string Error="";public readonly string Path;
    public CodexStore(string path){Path=path;try{if(File.Exists(path)){var d=JsonUtility.FromJson<CodexData>(File.ReadAllText(path));if(d==null||d.version!=1||d.entries==null)throw new FormatException("Invalid save format");Data=d;}}catch(Exception e){Error="도감 저장 파일을 읽을 수 없습니다. 기존 파일은 보존됩니다.";Debug.LogWarning(e.Message);}}
    public void Save(){try{if(!String.IsNullOrEmpty(Error))return;Directory.CreateDirectory(System.IO.Path.GetDirectoryName(Path));File.WriteAllText(Path+".tmp",JsonUtility.ToJson(Data,true));if(File.Exists(Path))File.Replace(Path+".tmp",Path,Path+".bak");else File.Move(Path+".tmp",Path);}catch(Exception e){Error="도감을 저장하지 못했습니다. 저장 공간을 확인하세요.";Debug.LogWarning(e.Message);}}
    static int Rank(string grade)=>grade=="full"?2:grade=="partial"?1:0;
    public void Record(Run r){if(r.pizza==null)return;var p=r.pizza;string key=p.main+"-"+(p.sub??p.main);var entry=Data.entries.FirstOrDefault(x=>x.key==key);if(entry==null){entry=new CodexEntry{key=key,bestGrade=p.grade};Data.entries.Add(entry);}entry.count++;entry.title=Rules.Data.pizzaNames[Array.IndexOf(Rules.Tastes,p.main)*5+Array.IndexOf(Rules.Tastes,p.sub??p.main)];entry.lastName=Rules.FullName(r);entry.lastToppings=r.toppings.Select(t=>t.name).ToArray();if(Rank(p.grade)>Rank(entry.bestGrade))entry.bestGrade=p.grade;Data.hasPlayed=true;Save();}
}
}
