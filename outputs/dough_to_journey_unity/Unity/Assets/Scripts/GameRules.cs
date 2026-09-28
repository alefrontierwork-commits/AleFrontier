using System;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

namespace DoughJourney {
[Serializable] public class Stats {
    public int hp, atk, mag, spd, luk;
    public Stats() {}
    public Stats(int h,int a,int m,int s,int l) {hp=h;atk=a;mag=m;spd=s;luk=l;}
    public Stats Copy()=>new Stats(hp,atk,mag,spd,luk);
    public int Get(int i)=>i==0?hp:i==1?atk:i==2?mag:i==3?spd:luk;
    public void Set(int i,int v) {switch(i){case 0:hp=v;break;case 1:atk=v;break;case 2:mag=v;break;case 3:spd=v;break;default:luk=v;break;}}
}
[Serializable] public class Topping {public string id,name,kind,taste,form; public int weight;}
[Serializable] public class Effect {public string kind; public int turns; public double value;}
[Serializable] public class Skill {public string id,taste,name,kind,target; public int mp,hits; public double power,drain,healRatio; public Effect inflict;}
[Serializable] public class Dice {public int face,temp,ferment,topTier; public string name,desc,favors; public Stats stats;}
[Serializable] public class Portion {public string id,label,desc; public int grams,cm,slots; public Stats gain;}
[Serializable] public class Stretch {public string id,label,desc; public Stats gain;}
[Serializable] public class GameData {public Topping[] toppings;public Skill[] skills;public Dice[] dice;public Portion[] portions;public Stretch[] stretches;public string[] pizzaNames;}
[Serializable] public class Pizza {public string main,sub,grade,name;public int clashes;}
[Serializable] public class Run {
    public string name,portion,stretch;public int face,tension,hp,mp,stage,topTierLeft,potions;
    public Stats max;public int[] rewardStages; public List<Topping> toppings=new List<Topping>();public List<string> met=new List<string>();public Pizza pizza;
}
[Serializable] public class Enemy {public string name,taste;public int hp,atk,spd;public Topping topping;}
[Serializable] public class Encounter {public string kind;public Enemy[] enemies;}
[Serializable] public class Card {public string slot,tier,name,desc;public Stats stats,gain,cost;public bool heal;}
[Serializable] public class Offer {public Card[] cards;public bool usedTopTier;}
public class Bonus {public Stats stats=new Stats();public double damageMul,critAdd,healMul;public string trait;}
public sealed class SeedRandom {
    uint state;public SeedRandom(int seed){state=(uint)seed;}
    public double Next(){state=unchecked(state*1664525u+1013904223u);return state/4294967296.0;}
}
public static class Rules {
    public static GameData Data;
    public static readonly string[] Tastes={"mild","spicy","tangy","herbal","rich"};
    public static readonly string[] Labels={"담백","매콤","새콤","향긋","진한"};
    public static readonly string[] StatLabels={"신선도","반죽 탄력","반죽 두께","신축성","촉감"};
    public static readonly string[] TierNames={"bronze","silver","gold","platinum"};
    public static readonly string[] TierLabels={"수련","숙련","장인","명장"};
    static readonly int[] TasteStat={0,1,4,3,2};
    public static int Round(double x)=>(int)Math.Floor(x+.5);
    public static string Label(string t){int i=Array.IndexOf(Tastes,t);return i<0?"없음":Labels[i];}
    public static string Clash(string t)=>t=="spicy"?"tangy":t=="tangy"?"spicy":t=="rich"?"herbal":t=="herbal"?"rich":null;
    public static T Copy<T>(T v)=>JsonUtility.FromJson<T>(JsonUtility.ToJson(v));
    public static void Load(){Data=JsonUtility.FromJson<GameData>(Resources.Load<TextAsset>("GameData").text);}
    public static string Ball(int t)=>t>=92?"torn":t>=62?"good":"weak";
    public static string StretchFromHits(int hits,int t){int n=Ball(t)=="good"?0:1;return hits>=7-n?"thick":hits>=5-n?"even":hits>=3-n?"thin":"torn";}
    public static Stats BallGain(int t)=>Ball(t)=="torn"?new Stats(0,1,-8,0,0):Ball(t)=="weak"?new Stats(0,Round(t/34.0),0,0,0):new Stats(0,1+Round((t-62)/14.0),1,0,0);
    public static Run Create(string name,int face,string portion,int tension,string stretch,Func<double> rng) {
        var max=new Stats(100,20,20,10,10); var dice=Data.dice[face-1];
        foreach(var g in new[]{dice.stats,Data.portions.First(p=>p.id==portion).gain,BallGain(tension),Data.stretches.First(s=>s.id==stretch).gain})
            if(g!=null)for(int i=0;i<5;i++)max.Set(i,max.Get(i)+g.Get(i));
        for(int i=0;i<5;i++)max.Set(i,Math.Max(i==0?30:1,max.Get(i)));
        return new Run{name=name,face=face,portion=portion,tension=tension,stretch=stretch,max=max,hp=max.hp,mp=max.mag,stage=1,potions=2,topTierLeft=dice.topTier,rewardStages=rng()<.5?new[]{1,3,9}:new[]{2,4,8}};
    }
    public static int Slots(Run r)=>Data.portions.First(p=>p.id==r.portion).slots;
    public static Stats ToppingGain(Topping t) {var g=new Stats();int i=TasteStat[Array.IndexOf(Tastes,t.taste)];g.Set(i,new[]{18,5,5,3,3}[i]*(t.kind=="veg"?1:t.kind=="meat"?2:3));return g;}
    public static bool AddTopping(Run r,Topping t) {
        if(r.toppings.Count>=Slots(r))return false;
        var g=ToppingGain(t);for(int i=0;i<5;i++)r.max.Set(i,r.max.Get(i)+g.Get(i));
        r.max.spd=Math.Max(1,r.max.spd-t.weight);r.hp+=g.hp;r.mp=Math.Min(r.max.mag,r.mp+g.mag);r.toppings.Add(t);return true;
    }
    public static int Clashes(List<Topping> list)=>((list.Any(t=>t.taste=="spicy")&&list.Any(t=>t.taste=="tangy"))?1:0)+((list.Any(t=>t.taste=="rich")&&list.Any(t=>t.taste=="herbal"))?1:0);
    public static Pizza Decide(List<Topping> list,Stats s) {
        var rank=Tastes.OrderByDescending(t=>list.Count(x=>x.taste==t)).ThenByDescending(t=>s.Get(TasteStat[Array.IndexOf(Tastes,t)])).ThenBy(t=>Array.IndexOf(Tastes,t)).ToArray();
        string main=rank[0],sub=rank.FirstOrDefault(t=>t!=main&&list.Any(x=>x.taste==t));int n=list.Count(t=>t.taste==main),cl=Clashes(list);
        return new Pizza{main=main,sub=sub,grade=n>=3||(n==2&&sub!=null)?"full":n==2?"partial":"thin",clashes=cl,name=(list.Count==0?"맨 ":cl>=2?"뒤죽박죽 ":"")+Data.pizzaNames[Array.IndexOf(Tastes,main)*5+Array.IndexOf(Tastes,sub??main)]};
    }
    public static Bonus PizzaBonus(Pizza p) {
        var b=new Bonus();if(p==null||String.IsNullOrEmpty(p.main))return b;
        double ratio=(p.grade=="full"?1:p.grade=="partial"?.7:.4)*Math.Max(.2,1-.3*p.clashes);
        int i=Array.IndexOf(Tastes,p.main);b.stats.Set(TasteStat[i],Round(new[]{30,15,8,8,15}[i]*ratio));
        b.damageMul=(i==1||i==4?.15:i==3?.1:0)*ratio;b.critAdd=(i==2?.1:0)*ratio;b.healMul=(i==0?.3:0)*ratio;b.trait=p.grade=="thin"?null:(p.sub??p.main);return b;
    }
    public static void Bake(Run r){if(r.pizza!=null&&!String.IsNullOrEmpty(r.pizza.main))return;r.pizza=Decide(r.toppings,r.max);var b=PizzaBonus(r.pizza);double keep=Math.Max(.4,1-.14*Clashes(r.toppings));for(int i=0;i<5;i++)r.max.Set(i,Math.Max(i==0?30:1,Round((r.max.Get(i)+b.stats.Get(i))*keep)));r.hp=Math.Min(r.max.hp,r.hp+b.stats.hp);r.mp=Math.Min(r.max.mag,r.mp+b.stats.mag);}
    public static string FullName(Run r){if(r.toppings.Count==0)return "맨 도우";var p=r.pizza;string prefix=p.clashes>=2?"뒤죽박죽":p.clashes==1?(p.grade=="full"?"대담한":"어수선한"):p.grade=="full"?"완벽한":p.grade=="partial"?"그럭저럭":"밋밋한";var sauce=r.toppings.FirstOrDefault(t=>t.kind=="sauce");var sig=r.toppings.FirstOrDefault(t=>t.kind=="meat")??r.toppings.FirstOrDefault(t=>t.kind=="veg"&&t.taste==p.main)??r.toppings.FirstOrDefault(t=>t.kind=="veg");return String.Join(" ",new[]{prefix,sauce==null?null:System.Text.RegularExpressions.Regex.Replace(sauce.name,@"\s*(소스|오일|페스토)$",""),sig?.name,"피자"}.Where(x=>!String.IsNullOrEmpty(x)));}
    static readonly int[][] HP={new[]{108},new[]{132},new[]{78,78},new[]{93,93},new[]{264},new[]{96,90},new[]{115,112},new[]{140,127},new[]{161,140},new[]{542}};
    static readonly int[][] SPD={new[]{9},new[]{10},new[]{9,9},new[]{11,11},new[]{12},new[]{12,14},new[]{10,12},new[]{13,13},new[]{15,16},new[]{16}};
    static readonly int[] ATK={9,10,7,9,14,9,10,12,13,20};
    public static Encounter Draw(Run r,Func<double> rng){int k=Math.Min(9,Math.Max(0,r.stage-1));string kind=k==4?"meat":k==9?"sauce":"veg";var all=Data.toppings.Where(t=>t.kind==kind).ToList();var pool=all.Where(t=>!r.met.Contains(t.id)).ToList();if(pool.Count<HP[k].Length)pool=all;var tastes=new HashSet<string>();var enemies=new List<Enemy>();for(int i=0;i<HP[k].Length;i++){var choices=pool.Where(t=>!tastes.Contains(t.taste)).ToList();if(choices.Count==0)choices=pool;var t=choices[(int)(rng()*choices.Count)];pool.Remove(t);tastes.Add(t.taste);r.met.Add(t.id);enemies.Add(new Enemy{name=t.name,taste=t.taste,topping=t,hp=HP[k][i],atk=ATK[k],spd=SPD[k][i]});}return new Encounter{kind=k==4?"midboss":k==9?"boss":"normal",enemies=enemies.ToArray()};}
    static readonly int[][] CardValues={new[]{45,75,120,180},new[]{15,24,39,60},new[]{15,24,39,60},new[]{9,15,24,36},new[]{9,15,24,36}};
    static int Tier(Run r,Func<double> rng){if(r.topTierLeft>0)return 3;double shift=Math.Max(0,(r.max.luk-10)*.012),b=Math.Min(.4,shift),s=Math.Min(.35,shift*.5),v=rng();var odds=new[]{.4-b,.35-s+b,.2+s,.05};for(int i=0;i<4;i++){v-=odds[i];if(v<=0)return i;}return 3;}
    public static Offer MakeOffer(Run r,Func<double> rng){
        var cards=new List<Card>();int tier=Tier(r,rng),key=(int)(rng()*5);var c=new Card{slot="craft",tier=TierNames[tier],name=new[]{"장인의 손길","불꽃 조절","반죽 치대기","화덕 예열"}[(int)(rng()*4)],stats=new Stats()};c.stats.Set(key,CardValues[key][tier]);cards.Add(c);
        tier=Tier(r,rng);c=new Card{slot="age",tier=TierNames[tier],stats=new Stats()};if(r.hp<r.max.hp*.6&&rng()<.5){c.name="하룻밤 휴지";c.heal=true;}else{c.name=new[]{"완벽한 숙성","저온 발효","하룻밤 휴지"}[(int)(rng()*3)];for(int i=0;i<5;i++)c.stats.Set(i,Round(CardValues[i][tier]*.22));}cards.Add(c);
        tier=Tier(r,rng);key=(int)(rng()*5);var gains=new[]{1,2,3,4,0};var costs=new[]{0,0,1,2,3};c=new Card{slot="gamble",tier=TierNames[tier],name=new[]{"과한 불길","과발효","얇게 밀기","즉흥 배합","두툼한 도우"}[key],gain=new Stats(),cost=new Stats()};c.gain.Set(gains[key],Round(CardValues[gains[key]][tier]*1.8));c.cost.Set(costs[key],Round(CardValues[costs[key]][tier]*.7));cards.Add(c);return new Offer{cards=cards.ToArray(),usedTopTier=r.topTierLeft>0};
    }
    public static void ApplyCard(Run r,Card c){if(c.heal){r.hp=r.max.hp;r.mp=r.max.mag;}else if(c.slot=="gamble"){AddStats(r,c.gain,1);AddStats(r,c.cost,-1);}else AddStats(r,c.stats,1);r.hp=Math.Min(r.hp,r.max.hp);r.mp=Math.Min(r.mp,r.max.mag);}
    static void AddStats(Run r,Stats g,int sign){if(g==null)return;for(int i=0;i<5;i++){r.max.Set(i,Math.Max(i==0?30:1,r.max.Get(i)+g.Get(i)*sign));if(i==0&&sign>0)r.hp+=g.hp;}}
}
}
