using System;
using System.Linq;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using UnityEngine;

namespace DoughJourney {
public class DoughGame : MonoBehaviour {
    public enum Page {Title,Menu,StorySkip,Prologue,Name,Ferment,Divide,Ball,Shape,Kitchen,Battle,Recruit,Reward,Bake,Result,Codex,Help}
    public Page page=Page.Title;
    Run run;Battle battle;Encounter encounter;Offer offer;CodexStore save;
    Func<double> random;Font font;Texture2D circle;AudioSource audioSource;AudioClip clickTone;
    string doughName="도우",notice="",result="";int face,portion=-1,tension,hits,beat,target,storyLine;
    bool phaseStarted,phaseDone,answered,skillsOpen,busy,smoke,muted;float phaseTime,beatTime,visualTime,battleDelay;
    string stretch="even";int[] sides;Vector2 skillScroll;List<string> history=new List<string>();
    readonly Color bg=new Color(.045f,.058f,.08f),panel=new Color(.082f,.10f,.13f),paper=new Color(.94f,.90f,.79f),ink=new Color(.21f,.15f,.14f),accent=new Color(1f,.67f,.31f),faint=new Color(.54f,.61f,.67f);
    readonly Color[] tasteColors={new Color(.85f,.76f,.52f),new Color(.94f,.32f,.25f),new Color(.98f,.65f,.25f),new Color(.40f,.72f,.49f),new Color(.67f,.52f,.78f)};
    GUIStyle textStyle,buttonStyle;
    string[] story={"나는 밀밭의 작은 밀알이었다.","커다란 소리가 다가오고, 세상은 어두워졌다.","물과 밀가루, 그리고 두 손.\n눈을 뜬 나는 하얀 도우가 되어 있었다.","아무것도 올라가지 않은 나.\n무엇을 만나고, 어떤 피자가 될까?"};
    void Awake(){
        Application.targetFrameRate=60;Application.runInBackground=true;
        Rules.Load();random=new SeedRandom(Environment.TickCount).Next;
        smoke=Environment.GetCommandLineArgs().Contains("--smoke");
        string savePath=smoke?System.IO.Path.Combine(Application.dataPath,"../Smoke/codex-test.json"):System.IO.Path.Combine(Application.persistentDataPath,"codex.json");
        save=new CodexStore(savePath);
        font=Font.CreateDynamicFontFromOSFont(new[]{"Malgun Gothic","맑은 고딕","Arial"},24);
        circle=new Texture2D(128,128,TextureFormat.RGBA32,false);for(int y=0;y<128;y++)for(int x=0;x<128;x++){float d=Vector2.Distance(new Vector2(x+.5f,y+.5f),new Vector2(64,64));circle.SetPixel(x,y,new Color(1,1,1,Mathf.Clamp01(64-d)));}circle.Apply();
        audioSource=gameObject.AddComponent<AudioSource>();clickTone=AudioClip.Create("soft click",4410,1,44100,false);var samples=new float[4410];for(int i=0;i<samples.Length;i++)samples[i]=Mathf.Sin(i*2*Mathf.PI*520/44100)*.08f*(1-i/(float)samples.Length);clickTone.SetData(samples,0);
        if(smoke)StartCoroutine(Smoke());
    }
    void Sound(){if(!muted)audioSource.PlayOneShot(clickTone);}
    void Go(Page next){page=next;phaseTime=0;phaseStarted=false;phaseDone=false;notice="";skillsOpen=false;Sound();}
    void Update(){
        visualTime+=Time.unscaledDeltaTime;phaseTime+=Time.unscaledDeltaTime;
        if(page==Page.Ball&&phaseStarted&&!phaseDone)tension=Math.Min(100,(int)(phaseTime*(100f/1.7f)));
        if(page==Page.Shape&&phaseStarted&&!phaseDone){beatTime+=Time.unscaledDeltaTime;if(beatTime>=.89f){beatTime-=.89f;beat++;answered=false;if(beat>=8){phaseDone=true;stretch=Rules.StretchFromHits(hits,tension);}}}
        if(page==Page.Battle&&!busy){if(battleDelay>0)battleDelay-=Time.unscaledDeltaTime;else{if(Combat.Tick(battle,Time.unscaledDeltaTime*1000))Act(new Command("pass"));if(!String.IsNullOrEmpty(battle.over))FinishBattle();}}
    }
    void OnGUI(){
        float scale=Mathf.Min(Screen.width/1440f,Screen.height/900f);GUI.matrix=Matrix4x4.TRS(new Vector3((Screen.width-1440*scale)/2,(Screen.height-900*scale)/2,0),Quaternion.identity,new Vector3(scale,scale,1));
        textStyle=new GUIStyle(GUI.skin.label){font=font,wordWrap=true,richText=false};
        buttonStyle=new GUIStyle(GUI.skin.button){font=font,fontSize=20,alignment=TextAnchor.MiddleCenter,wordWrap=true};
        DrawRect(new Rect(0,0,1440,900),bg);Background();
        Text(42,22,1050,32,"DOUGH TO JOURNEY",22,accent);Text(42,55,950,26,"흰 도우에서 나만의 피자까지",14,faint);
        if(Button(1170,26,110,38,muted?"소리 켜기":"소리 끄기"))muted=!muted;
        if(Button(1290,26,108,38,"종료"))Application.Quit();
        DrawRect(new Rect(42,96,1356,2),new Color(.22f,.25f,.29f));
        if(page==Page.Title)Title();else if(page==Page.Menu)Menu();else if(page==Page.Codex)Codex();else if(page==Page.Help)Help();else if(page==Page.Battle)BattleUI();else if(page==Page.Recruit)RecruitUI();else if(page==Page.Reward)RewardUI();else if(page==Page.Result)ResultUI();else Preparation();
        Text(44,858,1350,25,String.IsNullOrEmpty(save.Error)?"클릭으로 선택  ·  Enter로 진행  ·  전투 1~4  ·  재료 선택 1~2 / Esc 지나치기":save.Error,14,String.IsNullOrEmpty(save.Error)?faint:new Color(1,.4f,.3f));
        Keyboard();
    }
    void Text(float x,float y,float w,float h,string s,int size=20,Color? color=null,TextAnchor align=TextAnchor.UpperLeft){textStyle.fontSize=size;textStyle.normal.textColor=color??paper;textStyle.alignment=align;GUI.Label(new Rect(x,y,w,h),s,textStyle);}
    void DrawRect(Rect r,Color c){var before=GUI.color;GUI.color=c;GUI.DrawTexture(r,Texture2D.whiteTexture);GUI.color=before;}
    void Oval(float x,float y,float w,float h,Color c){var before=GUI.color;GUI.color=c;GUI.DrawTexture(new Rect(x,y,w,h),circle);GUI.color=before;}
    bool Button(float x,float y,float w,float h,string label,bool enabled=true,bool primary=false){GUI.enabled=enabled;var r=new Rect(x,y,w,h);bool hover=r.Contains(Event.current.mousePosition);DrawRect(r,!enabled?new Color(.10f,.12f,.14f):primary?(hover?new Color(1,.77f,.46f):accent):(hover?new Color(.19f,.23f,.27f):new Color(.13f,.17f,.20f)));buttonStyle.normal.background=Texture2D.blackTexture;buttonStyle.normal.textColor=primary?ink:paper;buttonStyle.hover.textColor=primary?ink:paper;Color old=GUI.backgroundColor;GUI.backgroundColor=Color.clear;bool hit=GUI.Button(r,label,buttonStyle);GUI.backgroundColor=old;GUI.enabled=true;return hit;}
    void CardPanel(float x,float y,float w,float h){DrawRect(new Rect(x,y,w,h),panel);DrawRect(new Rect(x,y,3,h),new Color(.27f,.31f,.34f));}
    void Bar(float x,float y,float w,float fraction,Color c){DrawRect(new Rect(x,y,w,10),new Color(.14f,.17f,.19f));DrawRect(new Rect(x,y,w*Mathf.Clamp01(fraction),10),c);}
    void Background(){for(int i=0;i<8;i++){DrawRect(new Rect(i*200-50,100,1,740),new Color(.07f,.08f,.10f));}DrawRect(new Rect(0,760,1440,75),new Color(.105f,.09f,.08f));for(int i=0;i<7;i++)DrawRect(new Rect(0,770+i*11,1440,1),new Color(.14f,.115f,.09f));}
    Color TasteColor(string t){int i=Array.IndexOf(Rules.Tastes,t);return i<0?paper:tasteColors[i];}
    void Dough(float cx,float cy,float size,bool baked=false,List<Topping> tops=null,bool sad=false){
        float bob=Mathf.Sin(visualTime*2)*4;cy+=bob;Oval(cx-size*.5f,cy+size*.3f,size,size*.18f,new Color(0,0,0,.35f));
        Oval(cx-size*.5f,cy-size*.44f,size,size*.80f,baked?new Color(.72f,.38f,.17f):new Color(.78f,.68f,.50f));
        Oval(cx-size*.46f,cy-size*.45f,size*.92f,size*.74f,baked?new Color(1,.74f,.32f):paper);
        if(baked)Oval(cx-size*.4f,cy-size*.38f,size*.8f,size*.60f,new Color(.96f,.57f,.27f));
        if(tops!=null)for(int i=0;i<tops.Count;i++){float a=(i/(float)Math.Max(1,tops.Count))*Mathf.PI*2;float tx=cx+Mathf.Cos(a)*size*.33f,ty=cy-size*.07f+Mathf.Sin(a)*size*.25f;Oval(tx-size*.055f,ty-size*.05f,size*.11f,size*.09f,TasteColor(tops[i].taste));}
        Oval(cx-size*.14f,cy-size*.06f,size*.045f,size*.08f,ink);Oval(cx+size*.10f,cy-size*.06f,size*.045f,size*.08f,ink);
        DrawRect(new Rect(cx-size*.05f,cy+size*(sad?.11f:.10f),size*.1f,size*.02f),ink);
        if(!sad)Oval(cx-size*.045f,cy+size*.10f,size*.09f,size*.045f,ink);
        Oval(cx-size*.23f,cy+size*.04f,size*.09f,size*.04f,new Color(.95f,.54f,.45f,.6f));Oval(cx+size*.14f,cy+size*.04f,size*.09f,size*.04f,new Color(.95f,.54f,.45f,.6f));
    }
    void Ingredient(float cx,float cy,float size,Topping t,bool dead=false){Color c=TasteColor(t.taste);if(dead)c=new Color(.26f,.28f,.30f);float y=cy+Mathf.Sin(visualTime*2+cx)*4;Oval(cx-size*.5f,y+size*.32f,size,size*.16f,new Color(0,0,0,.35f));
        if(t.form=="mushroom"){DrawRect(new Rect(cx-size*.18f,y,size*.36f,size*.35f),paper);Oval(cx-size*.48f,y-size*.38f,size*.96f,size*.56f,c);}
        else if(t.form=="leaf"||t.form=="chili"){Oval(cx-size*.28f,y-size*.55f,size*.56f,size*.95f,c);DrawRect(new Rect(cx-3,y-size*.54f,6,size*.72f),new Color(.19f,.37f,.23f));}
        else if(t.form=="slice"||t.form=="chunk"){DrawRect(new Rect(cx-size*.42f,y-size*.28f,size*.84f,size*.58f),c);for(int i=0;i<3;i++)DrawRect(new Rect(cx-size*.3f+i*size*.25f,y-size*.22f,size*.08f,size*.4f),new Color(1,.86f,.69f,.45f));}
        else if(t.form=="drop"){Oval(cx-size*.30f,y-size*.45f,size*.60f,size*.85f,c);Oval(cx-size*.12f,y-size*.62f,size*.24f,size*.35f,c);}
        else {Oval(cx-size*.45f,y-size*.40f,size*.90f,size*.8f,c);if(t.form=="ring")Oval(cx-size*.19f,y-size*.19f,size*.38f,size*.35f,panel);else DrawRect(new Rect(cx-6,y-size*.52f,12,size*.17f),new Color(.3f,.5f,.25f));}
        Oval(cx-size*.18f,y-size*.07f,size*.05f,size*.08f,ink);Oval(cx+size*.11f,y-size*.07f,size*.05f,size*.08f,ink);DrawRect(new Rect(cx-size*.045f,y+size*.1f,size*.09f,4),ink);
    }
    void Title(){Text(90,170,750,80,"반죽 한 덩이의\n맛있는 모험",46,paper);Text(93,355,575,105,"쓰러뜨린 재료를 내 몸에 올린다.\n무엇을 담고 무엇을 지나칠지,\n열 번의 전투가 나만의 피자를 만든다.",23,faint);if(Button(94,515,330,62,"피자 만들기   →",true,true))Go(Page.Menu);if(Button(94,591,160,48,"피자 도감"))Go(Page.Codex);if(Button(264,591,160,48,"게임 방법"))Go(Page.Help);Text(94,675,440,35,$"도감 {save.Data.entries.Count} / 25   ·   95종의 재료",18,faint);Dough(1030,475,440,true,new List<Topping>{Rules.Data.toppings[12],Rules.Data.toppings[36],Rules.Data.toppings[60]});Text(806,715,440,40,"DOUGH → TOPPING → PIZZA",18,accent,TextAnchor.MiddleCenter);}
    void Menu(){Heading("주방에 오신 것을 환영합니다","오늘은 어떤 피자가 될까요?");Dough(400,450,290);if(Button(800,275,470,72,"피자 만들기",true,true)){Go(save.Data.hasPlayed?Page.StorySkip:Page.Prologue);storyLine=0;}Button(800,365,470,65,"재료 찾기 · 아직 잠겨 있습니다",false);Button(800,447,470,65,"월드 오브 피자 · 아직 잠겨 있습니다",false);if(Button(800,568,470,52,"타이틀로"))Go(Page.Title);}
    void Heading(string title,string sub){Text(60,125,1320,65,title,35);Text(63,192,1300,60,sub,19,faint);}
    void Preparation(){
        string title=page==Page.Prologue?"작은 밀알의 기억":page==Page.Name?"도우 빚기":page==Page.Ferment?"01  냉장 숙성":page==Page.Divide?"02  반죽 분할":page==Page.Ball?"03  둥글리기":page==Page.Shape?"04  성형":page==Page.Kitchen?"주방의 재촉":page==Page.Bake?"마지막 화덕":"다시 주방으로";
        Heading(title,page==Page.Shape?"신호가 켜지면 같은 손을 누르세요. 8번의 타이밍이 크러스트를 만듭니다.":"어떤 피자가 될지는 아직 정해지지 않았다.");
        Dough(400,480,300,page==Page.Bake,run?.toppings);
        CardPanel(720,280,640,470);
        switch(page){
        case Page.StorySkip:Text(760,330,560,90,"이야기를 다시 볼까요?",28);if(Button(760,475,250,65,"이야기 보기")){storyLine=0;Go(Page.Prologue);}if(Button(1030,475,280,65,"숙성부터",true,true)){face=0;portion=-1;Go(Page.Ferment);}break;
        case Page.Prologue:Text(770,350,540,150,story[storyLine],27);if(Button(770,590,540,60,"계속   Enter",true,true))ContinueStory();break;
        case Page.Name:Text(770,320,520,55,"새로운 도우의 이름",27);var inputStyle=new GUIStyle(GUI.skin.textField){font=font,fontSize=26};doughName=GUI.TextField(new Rect(770,400,520,60),doughName,16,inputStyle);Text(770,478,520,65,"흰 도우 · 이름은 1~8자\n다른 색은 아직 잠겨 있습니다.",18,faint);if(Button(770,590,520,60,"숙성실로",!String.IsNullOrWhiteSpace(doughName)&&new System.Globalization.StringInfo(doughName).LengthInTextElements<=8,true)){face=0;portion=-1;Go(Page.Ferment);}break;
        case Page.Ferment:
            if(face==0){Text(770,355,540,110,"숙성은 단 한 번.\n결과마다 다른 시작 능력이 생깁니다.",25);Bar(770,495,520,(Mathf.Sin(phaseTime*3)+1)/2,accent);if(Button(770,590,520,60,"숙성시키기",true,true)){face=1+(int)(random()*6);Sound();}}
            else{var d=Rules.Data.dice[face-1];Text(770,325,530,65,d.name,32,accent);Text(770,405,530,130,$"{d.temp} ℃  ·  숙성도 {d.ferment}%\n{d.desc}\n{d.favors}",23);if(Button(770,620,520,55,"분할하기   →",true,true))Go(Page.Divide);}break;
        case Page.Divide:
            if(portion<0){Text(770,360,520,100,"저울이 도우의 크기를 정합니다.\n크기마다 자리와 손놀림이 달라집니다.",25);if(Button(770,590,520,60,"저울에 올리기",true,true)){portion=(int)(random()*4);Sound();}}
            else{var p=Rules.Data.portions[portion];Text(770,330,520,70,p.label+"   "+p.grams+" g",34,accent);Text(770,415,520,110,$"토핑 자리 {p.slots}칸 · {p.cm}cm\n{p.desc}",23);if(Button(770,620,520,55,"둥글리기   →",true,true)){tension=0;Go(Page.Ball);}}break;
        case Page.Ball:Text(770,320,530,90,"62~91에서 멈추면 팽팽한 반죽.\n92 이상이면 찢어집니다.",24);Text(770,430,520,60,"장력 "+tension,32,accent);Bar(770,510,520,tension/100f,accent);if(!phaseStarted){if(Button(770,610,520,60,"굴리기 시작",true,true)){phaseStarted=true;phaseTime=0;}}else if(!phaseDone){if(Button(770,610,520,60,"지금 멈추기",true,true)||tension>=100){phaseDone=true;Sound();}}else{Text(770,545,520,40,Rules.Ball(tension)=="good"?"팽팽함":Rules.Ball(tension)=="weak"?"느슨함":"찢어짐",22);if(Button(770,640,520,55,"성형하기   →",true,true))Go(Page.Shape);}break;
        case Page.Shape:
            if(!phaseStarted){Text(770,345,530,120,"왼손 ← / 오른손 →\n신호가 켜진 0.7초 안에 눌러주세요.",26);if(Button(770,590,520,60,"성형 시작",true,true))StartShape();}
            else if(!phaseDone){Text(770,320,530,55,$"{Math.Min(8,beat+1)} / 8   ·   성공 {hits}회",26);bool live=beatTime<.7f&&!answered;Text(770,415,520,65,live?(sides[beat]==0?"←  왼손":"오른손  →"):"다음 신호를 기다리세요",32,accent,TextAnchor.MiddleCenter);if(Button(770,560,250,80,"← 왼손",live))Hit(0);if(Button(1040,560,250,80,"오른손 →",live))Hit(1);Bar(770,505,520,1-beatTime/.89f,accent);}
            else{Text(770,350,520,120,$"{hits} / 8 성공\n{Rules.Data.stretches.First(x=>x.id==stretch).label} 완성",30,accent);if(Button(770,600,520,60,"주방으로   →",true,true))Go(Page.Kitchen);}break;
        case Page.Kitchen:Text(770,345,530,130,"“도우 준비됐어? 재료들이 기다린다!”\n\n이제 나만의 맛을 찾아 나설 시간이다.",25);if(Button(770,600,520,60,"첫 재료 만나기",true,true))StartRun();break;
        case Page.Bake:Text(770,335,520,160,phaseTime<1.5?"소스를 바르고…":phaseTime<3?"재료와 치즈를 올리고…":phaseTime<4.5?"뜨거운 화덕 속에서…":"나만의 피자가 완성되었습니다!",30,accent);Bar(770,545,520,phaseTime/4.5f,accent);if(Button(770,610,520,60,"화덕에서 꺼내기",phaseTime>=4.5f,true))CompleteBake();break;
        }
    }
    void ContinueStory(){if(++storyLine>=story.Length)Go(Page.Name);}
    void StartShape(){phaseStarted=true;phaseDone=false;beat=0;beatTime=0;hits=0;answered=false;sides=Enumerable.Range(0,8).Select(i=>(random()<.28?i%2==1:i%2==0)?0:1).ToArray();Sound();}
    void Hit(int side){if(!phaseStarted||phaseDone||answered||beatTime>=.7f)return;answered=true;if(sides[beat]==side)hits++;Sound();}
    void StartRun(){run=Rules.Create(doughName,face,Rules.Data.portions[portion].id,tension,stretch,random);history.Clear();StartBattle();}
    void StartBattle(){if(run.stage>=8)Rules.Bake(run);run.mp=run.max.mag;encounter=Rules.Draw(run,random);battle=Combat.Start(run,encounter);target=0;busy=false;battleDelay=0;Go(Page.Battle);}
    void Act(Command c){if(busy||battleDelay>0||!String.IsNullOrEmpty(battle.over))return;if(c.type=="skill"&&!AvailableSkills().Any(s=>s.id==c.id))return;Combat.TakeTurn(battle,c,random);history.AddRange(battle.log);while(history.Count>5)history.RemoveAt(0);skillsOpen=false;battleDelay=.55f;Sound();}
    List<Skill> AvailableSkills()=>Rules.Data.skills.Where(s=>run.toppings.Any(t=>t.taste==s.taste)).ToList();
    void FinishBattle(){Combat.Drain(run,battle);if(battle.over!="win"){result=battle.over;save.Data.hasPlayed=true;save.Save();Go(Page.Result);return;}run.hp=Math.Min(run.max.hp,run.hp+Rules.Round(run.max.hp*.35));if(run.stage==10){run.toppings.Add(encounter.enemies[0].topping);Go(Page.Bake);}else Go(Page.Recruit);}
    void Recruit(int index){if(page!=Page.Recruit)return;if(index>=0&&!Rules.AddTopping(run,encounter.enemies[index].topping))return;if(run.rewardStages.Contains(run.stage)){offer=Rules.MakeOffer(run,random);Go(Page.Reward);}else Advance();}
    void ChooseCard(int index){if(page!=Page.Reward)return;Rules.ApplyCard(run,offer.cards[index]);if(offer.usedTopTier)run.topTierLeft=Math.Max(0,run.topTierLeft-1);Advance();}
    void Advance(){run.stage++;StartBattle();}
    void CompleteBake(){if(page!=Page.Bake)return;save.Record(run);result="clear";Go(Page.Result);}
    void RunInfo(float x,float y){Text(x,y,300,35,run.name,25,accent);Text(x,y+42,300,45,$"{Rules.Data.portions.First(p=>p.id==run.portion).label} · 자리 {run.toppings.Count}/{Rules.Slots(run)}",19);for(int i=0;i<5;i++)Text(x,y+102+i*35,300,35,Rules.StatLabels[i]+"  "+run.max.Get(i),18,faint);Text(x,y+300,305,120,run.toppings.Count==0?"아직 아무것도 올라가지 않았다.":String.Join(" · ",run.toppings.Select(t=>t.name)),17);Text(x,y+390,300,70,"맛 충돌 "+Rules.Clashes(run.toppings)+"쌍\n매콤 ↔ 새콤 / 진한 ↔ 향긋",17,faint);}
    void BattleUI(){
        Heading($"ROUND {run.stage:00} / 10   ·   "+(battle.kind=="boss"?"마지막 소스":battle.kind=="midboss"?"고기 중간보스":"재료의 주방"),run.pizza!=null&&!String.IsNullOrEmpty(run.pizza.main)?run.pizza.name+" · "+(run.pizza.grade=="full"?"완성":run.pizza.grade=="partial"?"미완":"밋밋"):"어떤 재료를 담을지 생각하며 싸워보세요.");
        CardPanel(45,264,306,558);RunInfo(66,284);
        Text(370,236,560,26,$"명령 {(battle.turnLeftMs/1000):0.0}초  /  남은 시간 {(battle.timeLeftMs/1000):0}초  /  턴 {battle.turn}",17,accent);Bar(370,268,980,(float)(battle.turnLeftMs/10000),accent);
        Dough(572,450,230,run.pizza!=null&&!String.IsNullOrEmpty(run.pizza.main),run.toppings,battle.player.hp<run.max.hp*.3);
        Text(395,585,335,35,$"신선도 {battle.player.hp}/{battle.player.maxHp}",20);Bar(395,625,290,battle.player.hp/(float)battle.player.maxHp,tasteColors[3]);Text(395,647,310,30,$"두께 {battle.mp}/{battle.player.mag}   반죽물 {battle.potions}",18,faint);
        for(int i=0;i<battle.enemies.Length;i++){var e=battle.enemies[i];float x=battle.enemies.Length==1?1100:960+i*280;if(target==i&&e.hp>0)DrawRect(new Rect(x-118,308,236,4),accent);Ingredient(x,440,175,encounter.enemies[i].topping,e.hp<=0);Text(x-120,548,240,30,e.name,21,TasteColor(e.taste),TextAnchor.MiddleCenter);Text(x-120,582,240,28,Rules.Label(e.taste)+" · "+e.hp+"/"+e.maxHp,16,faint,TextAnchor.MiddleCenter);Bar(x-100,619,200,e.hp/(float)e.maxHp,TasteColor(e.taste));if(Button(x-100,644,200,38,target==i?"선택됨":"대상 선택",e.hp>0))target=i;}
        if(!skillsOpen){if(Button(383,727,230,62,"1  공격",battleDelay<=0,true))Act(new Command("attack",target:target));if(Button(625,727,230,62,"2  방어",battleDelay<=0))Act(new Command("defend"));if(Button(867,727,230,62,"3  기술",AvailableSkills().Count>0&&battleDelay<=0))skillsOpen=true;if(Button(1109,727,230,62,"4  반죽물",battle.potions>0&&battleDelay<=0))Act(new Command("item"));Text(382,797,990,34,history.LastOrDefault()??"재료를 선택하고 명령을 내려주세요.",16,faint);}
        else{CardPanel(370,305,990,520);Text(394,319,810,38,"토핑에서 얻은 기술 · 선택 중에도 시간이 흐릅니다",21,accent);if(Button(1230,316,100,38,"닫기"))skillsOpen=false;var skills=AvailableSkills();skillScroll=GUI.BeginScrollView(new Rect(385,375,950,415),skillScroll,new Rect(0,0,920,Math.Max(400,skills.Count*74)));for(int i=0;i<skills.Count;i++){var sk=skills[i];if(Button(5,i*74,290,60,sk.name+"  ·  두께 "+sk.mp,battle.mp>=sk.mp))Act(new Command("skill",sk.id,target));Text(315,i*74+9,595,54,SkillDescription(sk),16,faint);}GUI.EndScrollView();}
    }
    static string StatusLabel(string k)=>k=="guard"?"피해 반감":k=="stun"?"행동 봉쇄":k=="slow"?"둔화":k=="burn"?"지속 피해":"공격 약화";
    string SkillDescription(Skill s){return Rules.Label(s.taste)+" · "+(s.target=="all"?"적 전체":s.target=="self"?"자신":"적 하나")+(s.power>0?$" · {(s.kind=="physical"?"탄력":"두께")} {s.power*100:0}%":"")+(s.healRatio>0?$" · 신선도 {s.healRatio*100:0}% 회복":"")+(s.inflict!=null&&!String.IsNullOrEmpty(s.inflict.kind)?$" · {StatusLabel(s.inflict.kind)} {s.inflict.turns}턴":"")+(s.drain>0?" · 피해 50% 흡수":"");}
    string StatsLine(Stats s,string sign="+"){if(s==null)return "";return String.Join(" · ",Enumerable.Range(0,5).Where(i=>s.Get(i)!=0).Select(i=>Rules.StatLabels[i]+" "+sign+s.Get(i)));}
    void RecruitUI(){Heading("올릴까, 지나칠까?","재료는 한 개만 고릅니다. 올리면 강해지지만 무게만큼 신축성이 줄어듭니다.");CardPanel(45,265,325,550);RunInfo(65,280);for(int i=0;i<encounter.enemies.Length;i++){var t=encounter.enemies[i].topping;float x=410+i*475;CardPanel(x,265,435,455);Ingredient(x+218,400,170,t);Text(x+24,508,390,45,t.name+" · "+Rules.Label(t.taste),24,TasteColor(t.taste));Text(x+24,560,390,70,StatsLine(Rules.ToppingGain(t))+"\n신축성 -"+t.weight+" · 자리 1칸",18);bool clash=run.toppings.Any(a=>Rules.Clash(a.taste)==t.taste);Text(x+24,639,380,30,clash?"기존 재료와 맛이 부딪칩니다":"기존 재료와 충돌 없음",17,clash?new Color(1,.45f,.3f):faint);if(Button(x+24,733,388,55,(i+1)+"  올리기",run.toppings.Count<Rules.Slots(run),true))Recruit(i);}if(Button(45,754,325,55,"지나치기   Esc"))Recruit(-1);}
    void RewardUI(){Heading("주방의 선물","세 장 중 한 장. 무엇을 얻고 무엇을 포기할까요?");for(int i=0;i<3;i++){var c=offer.cards[i];float x=60+i*452;CardPanel(x,290,416,430);Text(x+27,321,360,35,Rules.TierLabels[Array.IndexOf(Rules.TierNames,c.tier)],18,accent);Text(x+27,380,360,70,c.name,31);Text(x+27,492,360,160,c.heal?"신선도와 두께 전부 회복":c.slot=="gamble"?StatsLine(c.gain)+"\n"+StatsLine(c.cost,"-"):StatsLine(c.stats),23);if(Button(x+27,737,362,57,$"{i+1}  선택",true,true))ChooseCard(i);}}
    void ResultUI(){bool won=result=="clear";Heading(won?"나만의 피자, 완성!":result=="timeout"?"타 버렸다":"반죽이 무너졌다",won?Rules.FullName(run):"이번 모험은 끝났지만, 도감에 기록한 피자는 남아 있습니다.");Dough(450,470,365,won,run.toppings,!won);CardPanel(820,285,530,430);Text(855,320,460,100,won?run.pizza.name:$"도전한 라운드 {run.stage} / 10",30,accent);Text(855,447,460,100,$"도감 {save.Data.entries.Count} / 25\n담은 재료 {run.toppings.Count}종",24);if(Button(855,595,215,60,"도감 보기",true,true))Go(Page.Codex);if(Button(1080,595,235,60,"타이틀로"))Go(Page.Title);}
    void Codex(){Heading($"피자 도감   {save.Data.entries.Count} / 25","주 맛 × 부 맛. 완성한 피자는 다음 도전에도 남습니다.");for(int a=0;a<5;a++)for(int b=0;b<5;b++){float x=62+b*270,y=275+a*100;var e=save.Data.entries.FirstOrDefault(v=>v.key==Rules.Tastes[a]+"-"+Rules.Tastes[b]);CardPanel(x,y,252,88);Text(x+10,y+9,235,30,Rules.Label(Rules.Tastes[a])+" × "+Rules.Label(Rules.Tastes[b]),15,TasteColor(Rules.Tastes[a]));Text(x+10,y+39,230,45,e==null?"아직 발견하지 못함":e.title+" · "+e.count+"회",16,e==null?faint:paper);}if(Button(1100,790,270,48,"타이틀로"))Go(Page.Title);}
    void Help(){Heading("어떻게 피자가 되나요?","적은 쓰러뜨릴 대상이자 나의 다음 토핑입니다.");string[] lines={"01  숙성 · 분할 · 둥글리기 · 성형으로 도우를 준비합니다.","02  전투는 공격 / 방어 / 기술 / 반죽물. 명령은 10초 안에 고릅니다.","03  일반 라운드 100초, 중간보스와 보스는 150초. 시간이 다하면 실패합니다.","04  재료는 슬롯 한 칸을 차지합니다. 무게는 신축성을 낮춥니다.","05  매콤과 새콤, 진한과 향긋은 충돌합니다. 담백은 모두와 어울립니다.","06  8라운드에 피자 정체성이 정해지고, 10라운드 소스를 얻으면 완성됩니다.","07  완성한 피자는 도감 25칸에 기록됩니다. 저장은 이 PC에만 남습니다."};for(int i=0;i<lines.Length;i++)Text(85,285+i*62,1270,55,lines[i],22);if(Button(1070,760,280,58,"타이틀로",true,true))Go(Page.Title);}
    void Keyboard(){var e=Event.current;if(e.type!=EventType.KeyDown)return;bool enter=e.keyCode==KeyCode.Return||e.keyCode==KeyCode.Space;
        if(enter&&PreparationEnter()){e.Use();return;}
        if(page==Page.Title&&enter)Go(Page.Menu);else if(page==Page.Menu&&enter){storyLine=0;Go(save.Data.hasPlayed?Page.StorySkip:Page.Prologue);}else if(page==Page.Prologue&&enter)ContinueStory();else if(page==Page.Shape){if(!phaseStarted&&enter)StartShape();else if(e.keyCode==KeyCode.LeftArrow)Hit(0);else if(e.keyCode==KeyCode.RightArrow)Hit(1);}else if(page==Page.Battle){if(e.keyCode==KeyCode.Escape)skillsOpen=false;else if(!skillsOpen){if(e.keyCode==KeyCode.Alpha1)Act(new Command("attack",target:target));if(e.keyCode==KeyCode.Alpha2)Act(new Command("defend"));if(e.keyCode==KeyCode.Alpha3)skillsOpen=true;if(e.keyCode==KeyCode.Alpha4)Act(new Command("item"));}}else if(page==Page.Recruit){if(e.keyCode==KeyCode.Escape||e.keyCode==KeyCode.Alpha0)Recruit(-1);if(e.keyCode==KeyCode.Alpha1)Recruit(0);if(e.keyCode==KeyCode.Alpha2&&encounter.enemies.Length>1)Recruit(1);}else if(page==Page.Reward){if(e.keyCode>=KeyCode.Alpha1&&e.keyCode<=KeyCode.Alpha3)ChooseCard((int)e.keyCode-(int)KeyCode.Alpha1);}else if((page==Page.Result||page==Page.Codex||page==Page.Help)&&(enter||e.keyCode==KeyCode.Escape))Go(Page.Title);
    }
    bool PreparationEnter(){
        switch(page){
        case Page.StorySkip:face=0;portion=-1;Go(Page.Ferment);return true;
        case Page.Name:if(!String.IsNullOrWhiteSpace(doughName)&&new System.Globalization.StringInfo(doughName).LengthInTextElements<=8){face=0;portion=-1;Go(Page.Ferment);}return true;
        case Page.Ferment:if(face==0){face=1+(int)(random()*6);Sound();}else Go(Page.Divide);return true;
        case Page.Divide:if(portion<0){portion=(int)(random()*4);Sound();}else{tension=0;Go(Page.Ball);}return true;
        case Page.Ball:if(!phaseStarted){phaseStarted=true;phaseTime=0;}else if(!phaseDone){phaseDone=true;Sound();}else Go(Page.Shape);return true;
        case Page.Shape:if(phaseDone){Go(Page.Kitchen);return true;}return false;
        case Page.Kitchen:StartRun();return true;
        case Page.Bake:if(phaseTime>=4.5f)CompleteBake();return true;
        default:return false;
        }
    }
    IEnumerator Capture(string dir,string name){yield return new WaitForSeconds(.2f);ScreenCapture.CaptureScreenshot(System.IO.Path.Combine(dir,name+".png"));yield return new WaitForSeconds(.5f);}
    IEnumerator Smoke(){
        string dir=System.IO.Path.GetFullPath(System.IO.Path.Combine(Application.dataPath,"../Smoke"));Directory.CreateDirectory(dir);yield return new WaitForSeconds(2);yield return Capture(dir,"01-title");
        random=new SeedRandom(42).Next;doughName="도우";face=0;portion=-1;
        Go(Page.Prologue);for(int i=0;i<story.Length;i++)ContinueStory();
        PreparationEnter();PreparationEnter();PreparationEnter();PreparationEnter();PreparationEnter();
        bool prepOk=page==Page.Ball&&face>0&&portion>=0;
        PreparationEnter();yield return new WaitForSeconds(1.3f);PreparationEnter();PreparationEnter();
        yield return Capture(dir,"01b-preparation");StartShape();
        while(!phaseDone){if(!answered&&beatTime<.7f)Hit(sides[beat]);yield return null;}
        prepOk=prepOk&&hits==8;PreparationEnter();PreparationEnter();prepOk=prepOk&&page==Page.Battle;
        yield return Capture(dir,"02-battle");
        // The unattended smoke run drives the same commands and transitions as the UI.
        int attempts=0,wins=0,turns=0;bool capturedRecruit=false,capturedReward=false;var seen=new HashSet<string>();
        for(int seed=1;seed<=30&&wins==0;seed++){
            attempts++;random=new SeedRandom(seed).Next;StartRun();
            for(int n=0;n<1000;n++){
                seen.Add(page.ToString());
                if(page==Page.Battle){battleDelay=0;var best=AvailableSkills().Where(s=>s.mp<=battle.mp&&s.power>0).OrderByDescending(s=>s.power*(s.target=="all"?battle.enemies.Count(e=>e.hp>0):1)*(s.kind=="physical"?battle.player.atk:battle.player.mag)/Math.Max(1,s.mp)).FirstOrDefault();Command cmd=battle.player.hp<battle.player.maxHp*.38&&battle.potions>0?new Command("item"):best!=null?new Command("skill",best.id):new Command("attack");Act(cmd);turns++;if(!String.IsNullOrEmpty(battle.over))FinishBattle();}
                else if(page==Page.Recruit){if(!capturedRecruit){yield return Capture(dir,"03-recruit");capturedRecruit=true;}int choice=Array.FindIndex(encounter.enemies,e=>!run.toppings.Any(t=>Rules.Clash(t.taste)==e.taste));Recruit(run.toppings.Count>=Rules.Slots(run)?-1:choice);}
                else if(page==Page.Reward){if(!capturedReward){yield return Capture(dir,"04-reward");capturedReward=true;}ChooseCard(offer.cards[0].stats.atk>0||offer.cards[0].stats.mag>0?0:1);}
                else if(page==Page.Bake){phaseTime=5;yield return Capture(dir,"05-bake");CompleteBake();}
                else if(page==Page.Result){if(result=="clear"){wins++;yield return Capture(dir,"06-result");}break;}
                if(n%15==0)yield return null;
            }
        }
        Go(Page.Codex);yield return Capture(dir,"07-codex");var reload=new CodexStore(save.Path);bool ok=prepOk&&wins>0&&reload.Data.entries.Count>0&&seen.Contains("Recruit")&&seen.Contains("Reward");File.WriteAllText(System.IO.Path.Combine(dir,"smoke.json"),"{\"status\":\""+(ok?"PASS":"FAIL")+"\",\"preparation\":"+(prepOk?"true":"false")+",\"attempts\":"+attempts+",\"wins\":"+wins+",\"turns\":"+turns+",\"codexReload\":"+reload.Data.entries.Count+"}");Application.Quit(ok?0:1);
    }
}
}
