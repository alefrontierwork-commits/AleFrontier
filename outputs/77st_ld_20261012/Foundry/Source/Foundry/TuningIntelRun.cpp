#include "TuningRunDirector.h"
#include "TuningEnemy.h"
#include "EngineUtils.h"
#include "Engine/StaticMeshActor.h"
#include "Components/StaticMeshComponent.h"
#include "Components/BoxComponent.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/Pawn.h"
#include "Kismet/GameplayStatics.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "Misc/Paths.h"
#include "UnrealClient.h"
#include "TimerManager.h"
#include "Blueprint/AIBlueprintHelperLibrary.h"
#include "NavigationSystem.h"
#include "NavigationPath.h"

void ATuningRunDirector::BeginIntelRun()
{
    GateBlocker->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    IntelCollected.Init(false,2);
    IntelPickups.SetNum(2);
    for (TActorIterator<AActor> It(GetWorld()); It; ++It)
    {
        AActor* A = *It;
        for (int32 I=0; I<2; ++I)
            if (A->ActorHasTag(FName(*FString::Printf(TEXT("IntelPickup_%d"),I)))) IntelPickups[I]=A;
        if (A->ActorHasTag(TEXT("IntelSupport"))) SupportStation=A;
        if (A->ActorHasTag(TEXT("IntelBossDoor"))) { BossDoor=A; DoorClosedLocation=A->GetActorLocation(); }
        if (A->ActorHasTag(TEXT("IntelDoorCamera"))) DoorCamera=A;
        const bool bBoss=A->ActorHasTag(TEXT("IntelBossSpawn"));
        if (bBoss || A->ActorHasTag(TEXT("IntelGuardSpawn")))
        {
            ATuningEnemy* Enemy=GetWorld()->SpawnActor<ATuningEnemy>(A->GetActorLocation()+FVector(0,0,90),FRotator::ZeroRotator);
            if (Enemy)
            {
                Enemy->Configure(this,bBoss?TEXT("Boss"):TEXT("Guard"),bBoss?24:3,bBoss?14.0f:7.0f);
                Enemies.Add(Enemy);
                if (bBoss) { BossEnemy=Enemy; Enemy->SetActorScale3D(FVector(1.4f)); Enemy->SetActorTickEnabled(false); }
            }
            A->SetActorHiddenInGame(true); A->SetActorEnableCollision(false);
        }
    }
    SetMessage(TEXT("고정 시작 지점 · 첫 정보는 전투 없이 E로 획득합니다."),6);
    if (FParse::Param(FCommandLine::Get(),TEXT("IntelNavigation")))
    {
        for (auto E:Enemies) if(E.IsValid()) E->SetActorTickEnabled(false);
        FTimerHandle H;
        GetWorldTimerManager().SetTimer(H,[this](){IntelNavStage=0;},3,false);
    }
    if (FParse::Param(FCommandLine::Get(),TEXT("IntelSmoke")))
    {
        FTimerHandle H;
        GetWorldTimerManager().SetTimer(H,this,&ATuningRunDirector::RunIntelSmoke,3,false);
    }
}

AActor* ATuningRunDirector::GetIntelTarget() const
{
    if (!bIntelRun || bRunWon) return nullptr;
    for (int32 I=0;I<2;++I) if (!IntelCollected[I]) return IntelPickups[I].Get();
    return nullptr;
}

void ATuningRunDirector::InteractIntel()
{
    if (!CanEnemiesAct()) return;
    for (int32 I=0;I<2;++I)
    {
        if (!IntelCollected[I] && IntelPickups[I].IsValid() && Near(IntelPickups[I].Get()))
        {
            IntelCollected[I]=true; ++MotifCount;
            SetMessage(FString::Printf(TEXT("엔진 정보 %d / 2 획득"),MotifCount),4);
            UE_LOG(LogTemp,Display,TEXT("INTEL_PICKUP index=%d count=%d"),I,MotifCount);
            if (MotifCount==2) OpenBossDoor();
            return;
        }
    }
    if (!bFinalEntered && !bSupportUsed && SupportStation.IsValid() && Near(SupportStation.Get()))
    {
        bSupportUsed=true; Health=100; Energy=100;
        SetMessage(TEXT("재정비 완료 · 체력/에너지 회복 · 이번 런 공격력 2배"),5);
        UE_LOG(LogTemp,Display,TEXT("INTEL_SUPPORT hp=100 attack_multiplier=2"));
    }
}

void ATuningRunDirector::OpenBossDoor()
{
    if (bBossUnlocked || bDoorCinematic || !BossDoor.IsValid()) return;
    bDoorCinematic=true; DoorElapsed=0;
    if (APlayerController* PC=UGameplayStatics::GetPlayerController(this,0))
    {
        PC->StopMovement(); PC->bShowMouseCursor=false;
        if (DoorCamera.IsValid()) PC->SetViewTargetWithBlend(DoorCamera.Get(),.3f);
    }
    SetMessage(TEXT("엔진 정보 완성 · 보스룸 개방"),3);
    UE_LOG(LogTemp,Display,TEXT("INTEL_DOOR_CINEMATIC_BEGIN"));
}

void ATuningRunDirector::TickIntelRun(float Delta)
{
    if (bRunWon || bRunLost) return;
    if (IntelNavStage>=0 && !bDoorCinematic) TickIntelNavigation(Delta);
    if (bDoorCinematic)
    {
        DoorElapsed+=Delta;
        if (BossDoor.IsValid())
        {
            const float Open=FMath::SmoothStep(.35f,1.55f,DoorElapsed);
            BossDoor->SetActorLocation(DoorClosedLocation+FVector(0,0,-400*Open));
        }
        if (DoorElapsed>=2.0f)
        {
            bDoorCinematic=false; bBossUnlocked=true;
            if (BossDoor.IsValid()) { BossDoor->SetActorHiddenInGame(true); BossDoor->SetActorEnableCollision(false); }
            if (APlayerController* PC=UGameplayStatics::GetPlayerController(this,0))
            {
                PC->SetViewTargetWithBlend(PC->GetPawn(),.3f); PC->bShowMouseCursor=true;
            }
            SetMessage(TEXT("보스룸 개방 · 바로 도전하거나 초록 재정비 구역을 이용하세요."),6);
            UE_LOG(LogTemp,Display,TEXT("INTEL_DOOR_OPEN cinematic_seconds=%.2f"),DoorElapsed);
        }
        return;
    }
    IntelRunSeconds+=Delta;
    const APawn* Player=UGameplayStatics::GetPlayerPawn(this,0);
    if (!bFinalEntered && bBossUnlocked && Player)
    {
        const FVector P=Player->GetActorLocation();
        if (P.X>3200 && P.X<4800 && P.Y < -950)
        {
            bFinalEntered=true; BossEntrySeconds=IntelRunSeconds;
            if (BossDoor.IsValid())
            {
                BossDoor->SetActorLocation(DoorClosedLocation);
                BossDoor->SetActorHiddenInGame(false); BossDoor->SetActorEnableCollision(true);
            }
            if (BossEnemy.IsValid()) BossEnemy->SetActorTickEnabled(true);
            SetMessage(TEXT("보스 전투 시작 · 복귀 불가 · 빠른 처치로 보상 증가"),5);
            UE_LOG(LogTemp,Display,TEXT("INTEL_BOSS_ENTER entry_seconds=%.2f support=%d"),BossEntrySeconds,bSupportUsed);
        }
    }
    else if (bFinalEntered) BossFightSeconds+=Delta;
}

void ATuningRunDirector::CompleteIntelRun()
{
    if (!bFinalEntered || bRunWon) return;
    const float Multiplier=1.0f+.5f/(1+BossEntrySeconds/60)+.5f/(1+BossFightSeconds/30);
    RewardXP=FMath::RoundToInt(500*Multiplier);
    RewardCurrency=FMath::RoundToInt(1000*Multiplier);
    bRunWon=true;
    if (APlayerController* PC=UGameplayStatics::GetPlayerController(this,0))
    {
        PC->StopMovement(); PC->bShowMouseCursor=false;
    }
    UE_LOG(LogTemp,Display,TEXT("INTEL_CLEAR entry=%.2f fight=%.2f xp=%d currency=%d"),BossEntrySeconds,BossFightSeconds,RewardXP,RewardCurrency);
}

FString ATuningRunDirector::IntelPrompt() const
{
    if (bRunWon) return TEXT("Clear");
    if (bRunLost) return TEXT("도전 실패 · 플레이를 다시 시작하세요");
    if (bDoorCinematic) return TEXT("보스룸이 열리고 있습니다 · 연출 시간은 보상 계산에서 제외됩니다");
    if (bFinalEntered) return TEXT("F 공격 · 보스를 처치하면 클리어 · 빠를수록 보상 증가");
    for (int32 I=0;I<2;++I)
        if (!IntelCollected[I] && IntelPickups[I].IsValid() && Near(IntelPickups[I].Get()))
            return FString::Printf(TEXT("[E] 엔진 정보 %d 획득 · 전투 완료 조건 없음"),I+1);
    if (SupportStation.IsValid() && Near(SupportStation.Get()))
        return bSupportUsed ? TEXT("재정비 사용 완료 · 보스룸으로 이동하세요") : TEXT("[E / R] 체력 회복 + 공격력 2배 · 1회 사용");
    if (MotifCount<2) return TEXT("엔진 정보 2장을 모으세요 · 정보는 E로 획득합니다");
    return TEXT("선택: 위쪽 보스룸으로 바로 진입 / 오른쪽 아래에서 재정비");
}

void ATuningRunDirector::RunIntelSmoke()
{
    APawn* P=UGameplayStatics::GetPlayerPawn(this,0);
    auto Fail=[](const TCHAR* Reason) { UE_LOG(LogTemp,Error,TEXT("INTEL_SMOKE_FAIL %s"),Reason); FPlatformMisc::RequestExit(false); };
    if (!P || !IntelPickups[0].IsValid() || !IntelPickups[1].IsValid() || !SupportStation.IsValid() || !BossDoor.IsValid() || !BossEnemy.IsValid()) {Fail(TEXT("markers"));return;}
    for (auto E:Enemies) if(E.IsValid()) E->SetActorTickEnabled(false);
    Health=55; P->SetActorLocation(FVector(0,0,100)); Rest();
    if (Health!=55 || bSupportUsed) {Fail(TEXT("rest outside support"));return;}
    P->SetActorLocation(IntelPickups[0]->GetActorLocation()+FVector(0,-100,100)); Interact(); Interact();
    if (MotifCount!=1 || bBossUnlocked) {Fail(TEXT("first info"));return;}
    P->SetActorLocation(IntelPickups[1]->GetActorLocation()+FVector(0,-100,100)); Interact();
    if (MotifCount!=2 || !bDoorCinematic || bFinalEntered) {Fail(TEXT("second info cinematic"));return;}
    const FVector Before=P->GetActorLocation();
    const float BeforeTime=IntelRunSeconds;
    FTimerHandle Shot,H;
    GetWorldTimerManager().SetTimer(Shot,[](){ FScreenshotRequest::RequestScreenshot(FPaths::ProjectSavedDir()/TEXT("Screenshots/Intel_Door.png"),true,false); },1.0f,false);
    GetWorldTimerManager().SetTimer(H,[this,Before,BeforeTime,Fail]()
    {
        APawn* Pawn=UGameplayStatics::GetPlayerPawn(this,0);
        if (!bBossUnlocked || bDoorCinematic || bFinalEntered || FVector::Dist2D(Pawn->GetActorLocation(),Before)>3 || IntelRunSeconds-BeforeTime>1.0f) {Fail(TEXT("door completion or timer exclusion"));return;}
        Pawn->SetActorLocation(SupportStation->GetActorLocation()+FVector(0,-100,100)); Interact();
        if (!bSupportUsed || Health!=100) {Fail(TEXT("support"));return;}
        Health=80; Interact();
        if(Health!=80) {Fail(TEXT("support not one shot"));return;}
        if (FParse::Param(FCommandLine::Get(),TEXT("IntelPreview")))
        {
            FScreenshotRequest::RequestScreenshot(FPaths::ProjectSavedDir()/TEXT("Screenshots/Intel_TwoCards.png"),true,false);
        }
        FTimerHandle H2;
        GetWorldTimerManager().SetTimer(H2,[this,Fail]()
        {
            APawn* Pawn=UGameplayStatics::GetPlayerPawn(this,0);
            Pawn->SetActorLocation(FVector(4000,-1250,100)); TickIntelRun(.01f);
            if(!bFinalEntered || !BossDoor->GetActorEnableCollision()) {Fail(TEXT("walk in/no return"));return;}
            const int32 HP=BossEnemy->GetHitPoints();
            Pawn->SetActorLocation(BossEnemy->GetActorLocation()+FVector(0,250,0)); AttackTimer=0; Attack();
            if(BossEnemy->GetHitPoints()!=HP-2) {Fail(TEXT("damage buff"));return;}
            while(BossEnemy.IsValid() && BossEnemy->IsAlive()) BossEnemy->TakePlayerHit();
            if(!bRunWon || RewardXP<=500 || RewardCurrency<=1000) {Fail(TEXT("clear rewards"));return;}
            UE_LOG(LogTemp,Display,TEXT("INTEL_SMOKE_PASS info=2 cinematic=1 no_teleport=1 support_zone=1 one_use=1 damage=2 boss_clear=1 rewards=1"));
            FTimerHandle H3;
            GetWorldTimerManager().SetTimer(H3,[](){FScreenshotRequest::RequestScreenshot(FPaths::ProjectSavedDir()/TEXT("Screenshots/Intel_Clear.png"),true,false);},2.0f,false);
            FTimerHandle H4;
            GetWorldTimerManager().SetTimer(H4,[](){FPlatformMisc::RequestExit(false);},3.0f,false);
        },1.5f,false);
    },2.5f,false);
}

void ATuningRunDirector::TickIntelNavigation(float Delta)
{
    static const FVector Points[]={FVector(1600,-100,100),FVector(2800,0,100),FVector(4000,-250,100),FVector(5800,-100,100),FVector(5600,1600,100),FVector(4000,-500,100),FVector(4000,-1250,100)};
    auto Fail=[this](const TCHAR* Why){UE_LOG(LogTemp,Error,TEXT("INTEL_NAV_FAIL stage=%d %s"),IntelNavStage,Why);IntelNavStage=-1;FPlatformMisc::RequestExit(false);};
    APlayerController* PC=UGameplayStatics::GetPlayerController(this,0);
    APawn* P=PC?PC->GetPawn():nullptr;
    if (!P) {Fail(TEXT("pawn"));return;}
    if(IntelNavStage==7)
    {
        if(!bFinalEntered || !bSupportUsed || MotifCount!=2) {Fail(TEXT("end state"));return;}
        UE_LOG(LogTemp,Display,TEXT("INTEL_NAV_PASS walked=7 corridor=1 support=1 boss_entry=1"));
        IntelNavStage=-1;FPlatformMisc::RequestExit(false);return;
    }
    IntelNavElapsed+=Delta;
    if(IntelNavElapsed>30){Fail(TEXT("walk timeout"));return;}
    const FVector Goal=Points[IntelNavStage];
    if(!bIntelNavMoving)
    {
        UNavigationPath* Path=UNavigationSystemV1::FindPathToLocationSynchronously(this,P->GetActorLocation(),Goal);
        if(!Path || !Path->IsValid() || Path->IsPartial()){Fail(TEXT("no complete path"));return;}
        UAIBlueprintHelperLibrary::SimpleMoveToLocation(PC,Goal);
        bIntelNavMoving=true;
    }
    if(FVector::Dist2D(P->GetActorLocation(),Goal)>60)return;
    PC->StopMovement();
    if(IntelNavStage==0 || IntelNavStage==3 || IntelNavStage==4) InteractIntel();
    UE_LOG(LogTemp,Display,TEXT("INTEL_NAV_LEG_PASS stage=%d location=%s"),IntelNavStage,*P->GetActorLocation().ToString());
    ++IntelNavStage;IntelNavElapsed=0;bIntelNavMoving=false;
}

