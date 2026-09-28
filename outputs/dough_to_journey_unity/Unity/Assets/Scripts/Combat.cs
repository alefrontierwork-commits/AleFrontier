using System;
using System.Collections.Generic;
using System.Linq;

namespace DoughJourney {
[Serializable] public class Status {public string kind;public int turns;public double value;public bool pending;}
[Serializable] public class Unit {public string id,name,taste,form,trait;public int hp,maxHp,atk,mag,spd,luk;public double damageMul,critAdd,healMul;public List<Status> statuses=new List<Status>();}
[Serializable] public class Command {public string type,id;public int target;public Command(string type,string id=null,int target=0){this.type=type;this.id=id;this.target=target;}}
[Serializable] public class Acted {public bool player,enemies;}
[Serializable] public class Battle {
    public int stage,mp,turn,potions;public string kind,over;public Unit player;public Unit[] enemies;
    public Acted acted=new Acted();public double timeLeftMs,turnLeftMs;
    public List<string> log=new List<string>();public List<string> specialUsers=new List<string>();
}
public static class Combat {
    static bool Active(Battle b)=>String.IsNullOrEmpty(b.over);
    public static Battle Start(Run r,Encounter e){var bonus=Rules.PizzaBonus(r.pizza);return new Battle{stage=r.stage,kind=e.kind,player=new Unit{id="p",name=r.name,hp=r.hp,maxHp=r.max.hp,atk=r.max.atk,mag=r.max.mag,spd=r.max.spd,luk=r.max.luk,damageMul=bonus.damageMul,critAdd=bonus.critAdd,healMul=bonus.healMul,trait=bonus.trait},enemies=e.enemies.Select((x,i)=>new Unit{id="e"+i,name=x.name,hp=x.hp,maxHp=x.hp,atk=x.atk,mag=x.atk,spd=x.spd,luk=10,taste=x.taste,form=x.topping.form}).ToArray(),mp=r.mp,potions=r.potions,turn=1,timeLeftMs=e.kind=="normal"?100000:150000,turnLeftMs=10000};}
    public static Status Has(Unit u,string k)=>u.statuses.FirstOrDefault(s=>s.kind==k);
    public static int Speed(Unit u)=>Has(u,"slow")!=null?u.spd/2:u.spd;
    static int Attack(Unit u)=>Rules.Round(u.atk*(1-(Has(u,"atkDown")?.value??0)));
    public static bool PlayerFirst(Battle b)=>Speed(b.player)>=b.enemies.Where(e=>e.hp>0).Select(Speed).DefaultIfEmpty(0).Max();
    public static Unit Target(Battle b,int i)=>i>=0&&i<b.enemies.Length&&b.enemies[i].hp>0?b.enemies[i]:b.enemies.FirstOrDefault(e=>e.hp>0);
    public static bool Tick(Battle b,double ms){if(!Active(b))return false;b.timeLeftMs=Math.Max(0,b.timeLeftMs-ms);b.turnLeftMs=Math.Max(0,b.turnLeftMs-ms);if(b.timeLeftMs==0){b.over="timeout";b.log.Clear();b.log.Add("시간 초과 — 반죽이 타 버렸다");return false;}return b.turnLeftMs==0;}
    static void StatusOn(Battle b,Unit u,string kind,int turns,double value=0){bool onPlayer=u.id=="p";bool pending=kind=="stun"?(onPlayer?b.acted.player:b.acted.enemies):kind=="guard"?(onPlayer?b.acted.enemies:b.acted.player):false;var old=Has(u,kind);if(old!=null){old.turns=Math.Max(old.turns,turns);old.value=Math.Max(old.value,value);if(!pending)old.pending=false;}else u.statuses.Add(new Status{kind=kind,turns=turns,value=value,pending=pending});}
    static void Check(Battle b){if(b.player.hp<=0){b.player.hp=0;b.over="lose";b.log.Add("반죽이 무너졌다");}else if(b.enemies.All(e=>e.hp<=0)){b.over="win";b.log.Add("라운드 클리어");}}
    static int Strike(Battle b,Unit from,Unit to,double basic,double mul,string taste,Func<double> rng,string label){
        double dodge=Math.Min(.25,Math.Max(0,(Speed(to)-Speed(from))*.01));if(rng()<dodge){b.log.Add(to.name+" 회피");return 0;}
        bool crit=rng()<from.luk*.005+from.critAdd;double amount=basic*mul*(.9+rng()*.2)*(taste!=null&&to.taste!=null&&Rules.Clash(taste)==to.taste?1.5:1)*(1+from.damageMul);if(crit)amount*=1.5;if(Has(to,"guard")!=null)amount*=.5;int dealt=Math.Min(to.hp,Math.Max(1,Rules.Round(amount)));to.hp-=dealt;b.log.Add(label+" → "+to.name+" "+dealt+(crit?" 치명타":" 피해"));return dealt;
    }
    static void Trait(Battle b,Unit p,Unit t,int dealt,bool skill){if(dealt<=0)return;switch(p.trait){case "spicy":if(!skill)b.mp=Math.Min(p.mag,b.mp+5);break;case "herbal":if(skill&&t.hp>0)StatusOn(b,t,"burn",3,Math.Max(3,Rules.Round(p.mag*.15)));break;case "tangy":if(skill&&t.hp>0)StatusOn(b,t,"slow",1);break;case "rich":p.hp=Math.Min(p.maxHp,p.hp+Rules.Round(dealt*.15));break;}}
    public static void PlayerAct(Battle b,Command cmd,Func<double> rng){if(!Active(b))return;ResolvePlayer(b,cmd,rng);b.acted.player=true;Check(b);}
    static void ResolvePlayer(Battle b,Command c,Func<double> rng){
        Unit p=b.player;if(Has(p,"stun")!=null){b.log.Add("도우가 굳어 움직일 수 없다");return;}
        if(c.type=="pass"){b.log.Add("망설이는 사이 턴이 지나갔다");return;}
        if(c.type=="defend"){b.mp+=Math.Min(p.mag-b.mp,Rules.Round(p.mag*.15));StatusOn(b,p,"guard",1);b.log.Add("방어 — 다음 공격 피해 반감, 두께 회복");return;}
        if(c.type=="item"){if(b.potions<=0){b.log.Add("반죽물이 없다");return;}b.potions--;p.hp=Math.Min(p.maxHp,p.hp+Rules.Round(p.maxHp*.4));b.log.Add("반죽물 — 신선도 회복");return;}
        Unit target=Target(b,c.target);
        if(c.type=="attack"){if(target!=null){int n=Strike(b,p,target,Attack(p),1,null,rng,"공격");Trait(b,p,target,n,false);}return;}
        var sk=Rules.Data.skills.First(s=>s.id==c.id);if(b.mp<sk.mp){b.log.Add("두께가 부족하다");return;}b.mp-=sk.mp;
        if(sk.healRatio>0){p.hp=Math.Min(p.maxHp,p.hp+Rules.Round(p.maxHp*sk.healRatio*(1+p.healMul)));b.log.Add(sk.name+" — 회복");}
        if(sk.target=="self"&&sk.inflict!=null&&!String.IsNullOrEmpty(sk.inflict.kind)){StatusOn(b,p,sk.inflict.kind,sk.inflict.turns,sk.inflict.value);b.log.Add(sk.name);}
        var targets=sk.target=="all"?b.enemies.Where(e=>e.hp>0).ToArray():target==null?new Unit[0]:new[]{target};
        foreach(var t in targets){if(sk.power>0){int hits=Math.Max(1,sk.hits);for(int i=0;i<hits&&t.hp>0;i++){int dealt=Strike(b,p,t,sk.kind=="physical"?Attack(p):p.mag,sk.power/hits,sk.taste,rng,sk.name);if(sk.drain>0)p.hp=Math.Min(p.maxHp,p.hp+Rules.Round(dealt*sk.drain));Trait(b,p,t,dealt,true);}}
            if(sk.target!="self"&&t.hp>0&&sk.inflict!=null&&!String.IsNullOrEmpty(sk.inflict.kind))StatusOn(b,t,sk.inflict.kind,sk.inflict.turns,sk.inflict.value);
        }
    }
    public static void EnemyAct(Battle b,Func<double> rng){if(!Active(b))return;b.specialUsers.Clear();foreach(var e in b.enemies){if(e.hp<=0)continue;if(Has(e,"stun")!=null){b.log.Add(e.name+" 굳어 움직일 수 없다");continue;}var p=b.player;
        if(rng()<(b.kind=="normal"?.25:.45)){
            b.specialUsers.Add(e.id);switch(e.taste){
            case "spicy":Strike(b,e,p,Attack(e),1.6,e.taste,rng,e.name+" 매운 일격");break;
            case "tangy":StatusOn(b,p,"slow",2);b.log.Add(e.name+" — 2턴 둔화");break;
            case "herbal":StatusOn(b,p,"burn",3,Math.Max(3,Rules.Round(e.atk*.35)));b.log.Add(e.name+" — 3턴 지속 피해");break;
            case "rich":int dealt=Strike(b,e,p,Attack(e),.9,e.taste,rng,e.name+" 기름진 공격");e.hp=Math.Min(e.maxHp,e.hp+Rules.Round(dealt*.5));break;
            case "mild":if(rng()<.5){StatusOn(b,e,"guard",1);b.log.Add(e.name+" 방어");}else{e.hp=Math.Min(e.maxHp,e.hp+Rules.Round(e.maxHp*.08));b.log.Add(e.name+" 회복");}break;
            }
        }else Strike(b,e,p,Attack(e),1,e.taste,rng,e.name+" 공격");if(p.hp<=0)break;
    }b.acted.enemies=true;Check(b);}
    static void TickStatuses(Battle b,Unit u){foreach(var s in u.statuses){if(s.pending){s.pending=false;continue;}if(s.kind=="burn"){u.hp=Math.Max(0,u.hp-(int)s.value);b.log.Add(u.name+" 지속 피해 "+s.value);}s.turns--;}u.statuses.RemoveAll(s=>s.turns<=0);}
    public static void EndTurn(Battle b){if(!Active(b))return;TickStatuses(b,b.player);foreach(var e in b.enemies.Where(e=>e.hp>0))TickStatuses(b,e);if(b.player.trait=="mild"&&b.player.hp>0)b.player.hp=Math.Min(b.player.maxHp,b.player.hp+Rules.Round(b.player.maxHp*.05));Check(b);if(Active(b)){b.turn++;b.turnLeftMs=10000;b.acted=new Acted();}}
    public static void TakeTurn(Battle b,Command c,Func<double> rng){if(!Active(b))return;b.log.Clear();bool first=PlayerFirst(b);if(first){PlayerAct(b,c,rng);EnemyAct(b,rng);}else{EnemyAct(b,rng);PlayerAct(b,c,rng);}EndTurn(b);}
    public static void Drain(Run r,Battle b){r.hp=b.player.hp;r.mp=b.mp;r.potions=b.potions;}
}
}
