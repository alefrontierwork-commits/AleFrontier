#include "TuningRunDirector.h"

#include "TuningEnemy.h"
#include "Components/BoxComponent.h"
#include "Components/SceneComponent.h"
#include "Components/StaticMeshComponent.h"
#include "DrawDebugHelpers.h"
#include "Engine/StaticMeshActor.h"
#include "EngineUtils.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "InputKeyEventArgs.h"
#include "InputCoreTypes.h"
#include "Kismet/GameplayStatics.h"
#include "HAL/PlatformMisc.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "TimerManager.h"
#include "UnrealClient.h"
#include "Misc/Paths.h"

ATuningRunDirector::ATuningRunDirector()
{
    PrimaryActorTick.bCanEverTick = true;
    SceneRoot = CreateDefaultSubobject<USceneComponent>(TEXT("SceneRoot"));
    RootComponent = SceneRoot;
    GateBlocker = CreateDefaultSubobject<UBoxComponent>(TEXT("GateBlocker"));
    GateBlocker->SetupAttachment(SceneRoot);
    GateBlocker->SetBoxExtent(FVector(195, 55, 170));
    GateBlocker->SetRelativeLocation(FVector(0, 4000, 100));
    GateBlocker->SetCollisionProfileName(TEXT("BlockAll"));
    GateBlocker->SetHiddenInGame(true);
}

void ATuningRunDirector::BeginPlay()
{
    Super::BeginPlay();
    if (GetWorld()->GetMapName().Contains(TEXT("ZeroIntel")))
    {
        bIntelRun = true;
        BeginIntelRun();
        return;
    }
    RoomNames = {TEXT("Intake"), TEXT("Parts"), TEXT("Workshop"), TEXT("Dyno")};
    RoomCenters.Init(FVector::ZeroVector, RoomNames.Num());
    AliveCounts.Init(0, RoomNames.Num());
    Collected.Init(false, RoomNames.Num());
    MotifConsoles.SetNum(RoomNames.Num());
    BuildActorsFromTags();
    GateBlocker->SetRelativeLocation(FinalGatePosition);
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningGuidePreview")))
    {
        auto Schedule = [this](float Delay, TFunction<void()> Action)
        {
            FTimerHandle Handle;
            GetWorldTimerManager().SetTimer(Handle, MoveTemp(Action), Delay, false);
        };
        Schedule(5.0f, []() { FScreenshotRequest::RequestScreenshot(
            FPaths::ProjectSavedDir() / TEXT("Screenshots/Guide_Start.png"), true, false); });
        Schedule(7.0f, [this]()
        {
            if (APawn* Pawn = UGameplayStatics::GetPlayerPawn(this, 0); Pawn && MapTable.IsValid())
            {
                Pawn->SetActorLocation(MapTable->GetActorLocation() + FVector(0, -100, 100));
                Interact();
                Pawn->SetActorLocation(FVector(0, 0, 100));
            }
        });
        Schedule(9.0f, []() { FScreenshotRequest::RequestScreenshot(
            FPaths::ProjectSavedDir() / TEXT("Screenshots/Guide_MapAcquired.png"), true, false); });
        Schedule(11.0f, [this]()
        {
            if (APawn* Pawn = UGameplayStatics::GetPlayerPawn(this, 0); Pawn && UnlockConsole.IsValid())
            {
                Pawn->SetActorLocation(UnlockConsole->GetActorLocation() + FVector(0, -100, 100));
                Interact();
                Pawn->SetActorLocation(FVector(0, 0, 100));
            }
        });
        Schedule(13.0f, []() { FScreenshotRequest::RequestScreenshot(
            FPaths::ProjectSavedDir() / TEXT("Screenshots/Guide_Open.png"), true, false); });
        Schedule(15.0f, []() { FPlatformMisc::RequestExit(false); });
    }
    SetMessage(TEXT("먼저 작업대에서 E로 지도를 획득하고, 해금 단말을 작동하세요."), 6.0f);
    UE_LOG(LogTemp, Display, TEXT("TUNING_RUN_START enemies=%d final=%d"),
           Enemies.Num(), FinalAlive);
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningSmokeTest")) ||
        FParse::Param(FCommandLine::Get(), TEXT("TuningPreviewFinal")) ||
        FParse::Param(FCommandLine::Get(), TEXT("TuningClearPreview")))
    {
        FTimerHandle SmokeTimer;
        GetWorldTimerManager().SetTimer(SmokeTimer, this,
            &ATuningRunDirector::RunSmokeTest, 2.0f, false);
    }
    FString PreviewName;
    if (FParse::Value(FCommandLine::Get(), TEXT("TuningPreviewRoom="), PreviewName))
    {
        const int32 Index = RoomNames.IndexOfByKey(FName(*PreviewName));
        if (RoomNames.IsValidIndex(Index))
        {
            FTimerHandle PreviewTimer;
            FTimerDelegate PreviewDelegate = FTimerDelegate::CreateUObject(
                this, &ATuningRunDirector::PreviewRoom, Index);
            GetWorldTimerManager().SetTimer(PreviewTimer, PreviewDelegate, 2.0f, false);
        }
    }
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningPreviewMap")))
    {
        FTimerHandle MapTimer;
        GetWorldTimerManager().SetTimer(MapTimer, this,
            &ATuningRunDirector::PreviewMap, 2.0f, false);
    }
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningInputSmoke")))
    {
        FTimerHandle InputTimer;
        GetWorldTimerManager().SetTimer(InputTimer, this,
            &ATuningRunDirector::StartInputSmokeTest, 2.0f, false);
    }
    bRecordRun = FParse::Param(FCommandLine::Get(), TEXT("TuningRecordRun"));
    if (bRecordRun)
    {
        RecordWait = 30.0f;
        UE_LOG(LogTemp, Display, TEXT("TUNING_RECORD_ARMED delay=30"));
    }
}

void ATuningRunDirector::PreviewRoom(int32 Index)
{
    APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    if (Player && RoomCenters.IsValidIndex(Index))
    {
        Player->SetActorLocation(RoomCenters[Index] + FVector(0, -700, 100));
        UE_LOG(LogTemp, Display, TEXT("TUNING_PREVIEW_ROOM %s"), *RoomNames[Index].ToString());
    }
}

void ATuningRunDirector::PreviewMap()
{
    APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    if (!Player || !MapTable.IsValid() || !MotifConsoles.IsValidIndex(2) ||
        !MotifConsoles[2].IsValid())
    {
        return;
    }
    Player->SetActorLocation(MapTable->GetActorLocation() + FVector(0, -100, 100));
    Interact();
    if (UnlockConsole.IsValid())
    {
        Player->SetActorLocation(UnlockConsole->GetActorLocation() + FVector(0, -100, 100));
        Interact();
    }
    for (const TWeakObjectPtr<ATuningEnemy>& Enemy : Enemies)
    {
        if (Enemy.IsValid() && Enemy->GetRoom() == TEXT("Workshop"))
        {
            while (Enemy.IsValid() && Enemy->IsAlive())
            {
                Enemy->TakePlayerHit();
            }
        }
    }
    Player->SetActorLocation(MotifConsoles[2]->GetActorLocation() + FVector(0, -80, 100));
    Interact();
    UE_LOG(LogTemp, Display, TEXT("TUNING_PREVIEW_MAP symbols=%d"), MotifCount);
}

void ATuningRunDirector::BuildActorsFromTags()
{
    for (TActorIterator<AStaticMeshActor> It(GetWorld()); It; ++It)
    {
        AStaticMeshActor* Actor = *It;
        for (const FName& Tag : Actor->Tags)
        {
            const FString Value = Tag.ToString();
            if (Value == TEXT("TuningFinalGate"))
            {
                FinalGatePosition = Actor->GetActorLocation();
                GateBlocker->SetBoxExtent(FVector(400, 55, 170));
            }
            if (Value == TEXT("TuningFinalArrival")) FinalArrival = Actor->GetActorLocation();
            if (Value == TEXT("TuningFinalReturnGate")) FinalReturnGate = Actor->GetActorLocation();
            if (Value == TEXT("TuningMapPickup"))
            {
                MapTable = Actor;
            }
            else if (Value == TEXT("TuningRoomUnlock"))
            {
                UnlockConsole = Actor;
            }
            else if (Value == TEXT("TuningRoomGate"))
            {
                RoomGates.Add(Actor);
                Actor->SetActorHiddenInGame(false);
                Actor->SetActorEnableCollision(true);
            }
            else if (Value == TEXT("TuningExit"))
            {
                ExitConsole = Actor;
            }
            else if (Value.StartsWith(TEXT("TuningMotif_")))
            {
                const FName Name(*Value.RightChop(12));
                const int32 Index = RoomNames.IndexOfByKey(Name);
                if (MotifConsoles.IsValidIndex(Index))
                {
                    MotifConsoles[Index] = Actor;
                }
            }
            else if (Value.StartsWith(TEXT("TuningRoom_")))
            {
                const FName Name(*Value.RightChop(11));
                const int32 Index = RoomNames.IndexOfByKey(Name);
                if (RoomCenters.IsValidIndex(Index))
                {
                    RoomCenters[Index] = Actor->GetActorLocation();
                }
            }
            else if (Value.StartsWith(TEXT("TuningEnemy_")))
            {
                const FName Name(*Value.RightChop(12));
                const int32 Index = RoomNames.IndexOfByKey(Name);
                if (Index == INDEX_NONE && Name != TEXT("Final"))
                {
                    continue;
                }
                const FVector SpawnAt = Actor->GetActorLocation() + FVector(0, 0, 90);
                ATuningEnemy* Enemy = GetWorld()->SpawnActor<ATuningEnemy>(SpawnAt, FRotator::ZeroRotator);
                if (Enemy)
                {
                    Enemy->Configure(this, Name, Name == TEXT("Final") ? 4 : 2,
                                     Name == TEXT("Final") ? 13.0f : 8.0f);
                    Enemies.Add(Enemy);
                    if (Index == INDEX_NONE)
                    {
                        ++FinalAlive;
                    }
                    else
                    {
                        ++AliveCounts[Index];
                    }
                }
                Actor->SetActorHiddenInGame(true);
                Actor->SetActorEnableCollision(false);
            }
        }
    }
}

void ATuningRunDirector::RunSmokeTest()
{
    APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    auto Fail = [](const TCHAR* Reason)
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_SMOKE_FAIL %s"), Reason);
        FPlatformMisc::RequestExit(false);
    };
    if (!Player || !MapTable.IsValid() || !UnlockConsole.IsValid() ||
        RoomGates.Num() != 4 || Enemies.Num() != 16 || FinalAlive != 4)
    {
        Fail(TEXT("spawn or map pickup missing"));
        return;
    }
    for (int32 Index = 0; Index < RoomNames.Num(); ++Index)
    {
        if (!MotifConsoles[Index].IsValid() || RoomCenters[Index].IsNearlyZero())
        {
            Fail(TEXT("room center or motif console missing"));
            return;
        }
    }
    for (const TWeakObjectPtr<AStaticMeshActor>& Gate : RoomGates)
    {
        if (!Gate.IsValid() || !Gate->GetActorEnableCollision() || Gate->IsHidden())
        {
            Fail(TEXT("room gate was not locked at run start"));
            return;
        }
    }
    Player->SetActorLocation(UnlockConsole->GetActorLocation() + FVector(0, -100, 100));
    Interact();
    if (bRoomsUnlocked)
    {
        Fail(TEXT("access console unlocked rooms without map"));
        return;
    }
    const int32 Order[] = {2, 0, 3, 1}; // Symbols may be found in any order.
    Player->SetActorLocation(MotifConsoles[Order[0]]->GetActorLocation() + FVector(0, -80, 100));
    Interact();
    if (MotifCount != 0)
    {
        Fail(TEXT("symbol collected without map"));
        return;
    }
    Player->SetActorLocation(MapTable->GetActorLocation() + FVector(0, -100, 100));
    Interact();
    if (!bHasMap)
    {
        Fail(TEXT("map pickup did not complete"));
        return;
    }
    if (bRoomsUnlocked)
    {
        Fail(TEXT("rooms unlocked before console interaction"));
        return;
    }
    Player->SetActorLocation(UnlockConsole->GetActorLocation() + FVector(0, -100, 100));
    Interact();
    if (!bRoomsUnlocked)
    {
        Fail(TEXT("hub access console did not unlock rooms"));
        return;
    }
    for (const TWeakObjectPtr<AStaticMeshActor>& Gate : RoomGates)
    {
        if (!Gate.IsValid() || Gate->GetActorEnableCollision() || !Gate->IsHidden())
        {
            Fail(TEXT("room gate did not open"));
            return;
        }
    }
    Player->SetActorLocation(RoomCenters[Order[0]] + FVector(0, -500, 100));
    Health = 71.0f;
    Energy = 72.0f;
    Rest();
    if (Health != 71.0f || Energy != 72.0f)
    {
        Fail(TEXT("rest was allowed in uncleared room"));
        return;
    }
    Health = 100.0f;
    Energy = 100.0f;
    for (int32 Step = 0; Step < RoomNames.Num(); ++Step)
    {
        const int32 Index = Order[Step];
        if (Step == 0)
        {
            ATuningEnemy* AttackTarget = nullptr;
            for (const TWeakObjectPtr<ATuningEnemy>& Enemy : Enemies)
            {
                if (Enemy.IsValid() && Enemy->GetRoom() == RoomNames[Index])
                {
                    AttackTarget = Enemy.Get();
                    break;
                }
            }
            if (!AttackTarget)
            {
                Fail(TEXT("attack target missing"));
                return;
            }
            Player->SetActorLocation(AttackTarget->GetActorLocation() + FVector(0, -170, 0));
            Attack();
            AttackTimer = 0.0f;
            Attack();
            if (AliveCounts[Index] != 2)
            {
                Fail(TEXT("player attack did not defeat target"));
                return;
            }
        }
        for (const TWeakObjectPtr<ATuningEnemy>& Enemy : Enemies)
        {
            if (Enemy.IsValid() && Enemy->GetRoom() == RoomNames[Index])
            {
                while (Enemy.IsValid() && Enemy->IsAlive())
                {
                    Enemy->TakePlayerHit();
                }
            }
        }
        if (AliveCounts[Index] != 0)
        {
            Fail(TEXT("room did not clear"));
            return;
        }
        Player->SetActorLocation(MotifConsoles[Index]->GetActorLocation() + FVector(0, -80, 100));
        Interact();
        if (MotifCount != Step + 1 || !Collected[Index] || !HasMotif(Index))
        {
            Fail(TEXT("motif did not draw on map"));
            return;
        }
        if (Step < 3 && (bFinalEntered ||
            !GateBlocker->GetRelativeLocation().Equals(FinalGatePosition)))
        {
            Fail(TEXT("final gate opened before four symbols"));
            return;
        }
        if (Step == 0)
        {
            Health = 55.0f;
            Energy = 35.0f;
            Rest();
            if (Health != 100.0f || Energy != 100.0f)
            {
                Fail(TEXT("cleared-room rest did not restore resources"));
                return;
            }
        }
        if (Step == 1)
        {
            bool bEscalated = false;
            for (const TWeakObjectPtr<ATuningEnemy>& Enemy : Enemies)
            {
                if (Enemy.IsValid() && Enemy->GetRoom() == RoomNames[Order[2]] &&
                    Enemy->GetHitPoints() == 3)
                {
                    bEscalated = true;
                }
            }
            if (!bEscalated)
            {
                Fail(TEXT("two-symbol escalation missing"));
                return;
            }
        }
    }
    if (!bFinalEntered || !Player->GetActorLocation().Equals(FinalArrival, 2.0f) ||
        !GateBlocker->GetRelativeLocation().Equals(FinalReturnGate))
    {
        Fail(TEXT("four-symbol final entry or no-return gate missing"));
        return;
    }
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningPreviewFinal")))
    {
        UE_LOG(LogTemp, Display,
               TEXT("TUNING_PREVIEW_FINAL_PASS map=1 motifs=4 final_entry=1 final_enemies=%d"),
               FinalAlive);
        return;
    }
    if (!ExitConsole.IsValid())
    {
        Fail(TEXT("final exit console missing"));
        return;
    }
    Player->SetActorLocation(ExitConsole->GetActorLocation() + FVector(0, -80, 100));
    Interact();
    if (bRunWon)
    {
        Fail(TEXT("final exit opened before enemies died"));
        return;
    }
    for (const TWeakObjectPtr<ATuningEnemy>& Enemy : Enemies)
    {
        if (Enemy.IsValid() && Enemy->GetRoom() == TEXT("Final"))
        {
            while (Enemy.IsValid() && Enemy->IsAlive())
            {
                Enemy->TakePlayerHit();
            }
        }
    }
    Interact();
    if (FinalAlive != 0 || !bRunWon)
    {
        Fail(TEXT("final exit did not open after all enemies died"));
        return;
    }
    UE_LOG(LogTemp, Display,
           TEXT("TUNING_SMOKE_PASS map=1 room_unlock=1 attack=1 rest=1 unordered_motifs=4 escalation=1 final_entry=1 no_return=1 final_exit=1"));
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningClearPreview")))
    {
        FTimerHandle FadeShot, ClearShot, ExitTimer;
        GetWorldTimerManager().SetTimer(FadeShot, []()
        {
            FScreenshotRequest::RequestScreenshot(
                FPaths::ProjectSavedDir() / TEXT("Screenshots/Clear_Fading.png"), true, false);
        }, 0.65f, false);
        GetWorldTimerManager().SetTimer(ClearShot, []()
        {
            FScreenshotRequest::RequestScreenshot(
                FPaths::ProjectSavedDir() / TEXT("Screenshots/Clear_Complete.png"), true, false);
        }, 2.2f, false);
        GetWorldTimerManager().SetTimer(ExitTimer, []() { FPlatformMisc::RequestExit(false); }, 3.5f, false);
        return;
    }
    FPlatformMisc::RequestExit(false);
}

void ATuningRunDirector::StartInputSmokeTest()
{
    APlayerController* Controller = UGameplayStatics::GetPlayerController(this, 0);
    APawn* Player = Controller ? Controller->GetPawn() : nullptr;
    for (const TWeakObjectPtr<ATuningEnemy>& Enemy : Enemies)
    {
        if (Enemy.IsValid() && Enemy->GetRoom() == TEXT("Intake"))
        {
            InputSmokeTarget = Enemy;
            break;
        }
    }
    if (!Player || !InputSmokeTarget.IsValid())
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_INPUT_SMOKE_FAIL player or target missing"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    Player->SetActorLocation(InputSmokeTarget->GetActorLocation() + FVector(0, -170, 0));
    InputSmokeHealth = InputSmokeTarget->GetHitPoints();
    Controller->InputKey(FInputKeyEventArgs(nullptr, INPUTDEVICEID_NONE,
                                           EKeys::F, IE_Pressed, 0u));
    FTimerHandle CheckTimer;
    GetWorldTimerManager().SetTimer(CheckTimer, this,
        &ATuningRunDirector::CheckAttackInputSmokeTest, 0.2f, false);
}

void ATuningRunDirector::CheckAttackInputSmokeTest()
{
    if (!InputSmokeTarget.IsValid() || InputSmokeTarget->GetHitPoints() != InputSmokeHealth - 1)
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_INPUT_SMOKE_FAIL F key did not damage enemy"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    APlayerController* Controller = UGameplayStatics::GetPlayerController(this, 0);
    if (!Controller || !Controller->GetPawn() || !MapTable.IsValid())
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_INPUT_SMOKE_FAIL map or controller missing"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    Controller->InputKey(FInputKeyEventArgs(nullptr, INPUTDEVICEID_NONE,
                                           EKeys::F, IE_Released, 0u));
    Controller->GetPawn()->SetActorLocation(MapTable->GetActorLocation() + FVector(0, -100, 100));
    Controller->InputKey(FInputKeyEventArgs(nullptr, INPUTDEVICEID_NONE,
                                           EKeys::E, IE_Pressed, 0u));
    FTimerHandle CheckTimer;
    GetWorldTimerManager().SetTimer(CheckTimer, this,
        &ATuningRunDirector::CheckInteractInputSmokeTest, 0.2f, false);
}

void ATuningRunDirector::CheckInteractInputSmokeTest()
{
    if (!bHasMap)
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_INPUT_SMOKE_FAIL E key did not pick up map"));
    }
    else
    {
        UE_LOG(LogTemp, Display, TEXT("TUNING_INPUT_SMOKE_PASS F damaged enemy; E picked up map"));
    }
    FPlatformMisc::RequestExit(false);
}

void ATuningRunDirector::Tick(float DeltaSeconds)
{
    Super::Tick(DeltaSeconds);
    AttackTimer = FMath::Max(0.0f, AttackTimer - DeltaSeconds);
    if (bIntelRun) TickIntelRun(DeltaSeconds);
    Energy = FMath::Min(100.0f, Energy + 3.0f * DeltaSeconds);
    if (MessageTimer > 0.0f)
    {
        MessageTimer -= DeltaSeconds;
        if (MessageTimer <= 0.0f)
        {
            Message.Empty();
        }
    }
    if (bRecordRun)
    {
        TickRecordedRun(DeltaSeconds);
    }
}

void ATuningRunDirector::TickRecordedRun(float DeltaSeconds)
{
    RecordElapsed += DeltaSeconds;
    if (RecordElapsed > 115.0f || bRunLost)
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_RECORD_FAIL phase=%d room=%d lost=%d"),
               RecordPhase, RecordRoomStep, bRunLost);
        bRecordRun = false;
        return;
    }
    RecordWait -= DeltaSeconds;
    if (RecordWait > 0.0f)
    {
        return;
    }
    APlayerController* Controller = UGameplayStatics::GetPlayerController(this, 0);
    APawn* Player = Controller ? Controller->GetPawn() : nullptr;
    if (!Player || !MapTable.IsValid())
    {
        return;
    }
    const int32 Order[] = {2, 0, 3, 1};
    auto Press = [Controller](const FKey& Key)
    {
        Controller->InputKey(FInputKeyEventArgs(nullptr, INPUTDEVICEID_NONE,
                                                Key, IE_Pressed, 0u));
        Controller->InputKey(FInputKeyEventArgs(nullptr, INPUTDEVICEID_NONE,
                                                Key, IE_Released, 0u));
    };
    auto StagePlayer = [Controller, Player](const FVector& Position)
    {
        Controller->StopMovement();
        Player->SetActorLocation(Position, false, nullptr, ETeleportType::TeleportPhysics);
    };
    if (RecordPhase == 0)
    {
        StagePlayer(MapTable->GetActorLocation() + FVector(0, -120, 100));
        Press(EKeys::E);
        RecordPhase = 8;
        RecordWait = 2.0f;
        return;
    }
    if (RecordPhase == 8)
    {
        if (!bHasMap || !UnlockConsole.IsValid())
        {
            UE_LOG(LogTemp, Error, TEXT("TUNING_RECORD_FAIL hub access setup"));
            bRecordRun = false;
            return;
        }
        StagePlayer(UnlockConsole->GetActorLocation() + FVector(0, -100, 100));
        Press(EKeys::E);
        RecordPhase = 1;
        RecordWait = 2.0f;
        return;
    }
    if (RecordPhase == 1)
    {
        if (!bHasMap || !bRoomsUnlocked)
        {
            UE_LOG(LogTemp, Error, TEXT("TUNING_RECORD_FAIL map pickup"));
            bRecordRun = false;
            return;
        }
        if (RecordRoomStep >= UE_ARRAY_COUNT(Order))
        {
            if (!bFinalEntered)
            {
                UE_LOG(LogTemp, Error, TEXT("TUNING_RECORD_FAIL final did not unlock"));
                bRecordRun = false;
                return;
            }
            UE_LOG(LogTemp, Display, TEXT("TUNING_RECORD_FINAL_ENTRY"));
            RecordPhase = 4;
            RecordWait = 2.0f;
            return;
        }
        const int32 Index = Order[RecordRoomStep];
        StagePlayer(RoomCenters[Index] + FVector(0, -700, 100));
        UE_LOG(LogTemp, Display, TEXT("TUNING_RECORD_ROOM_ENTER %s"),
               *RoomNames[Index].ToString());
        RecordPhase = 2;
        RecordWait = 1.6f;
        return;
    }
    if (RecordPhase == 2 || RecordPhase == 4)
    {
        const FName Room = RecordPhase == 4 ? FName(TEXT("Final")) : RoomNames[Order[RecordRoomStep]];
        ATuningEnemy* Target = nullptr;
        for (const TWeakObjectPtr<ATuningEnemy>& Enemy : Enemies)
        {
            if (Enemy.IsValid() && Enemy->IsAlive() && Enemy->GetRoom() == Room)
            {
                Target = Enemy.Get();
                break;
            }
        }
        if (!Target)
        {
            UE_LOG(LogTemp, Display, TEXT("TUNING_RECORD_ROOM_CLEAR %s"), *Room.ToString());
            RecordPhase = RecordPhase == 4 ? 5 : 3;
            RecordWait = 1.1f;
            return;
        }
        const float Distance = FVector::Dist2D(Player->GetActorLocation(), Target->GetActorLocation());
        if (Distance > 680.0f || Distance < 300.0f)
        {
            StagePlayer(Target->GetActorLocation() + FVector(0, -580, 0));
            RecordWait = 0.35f;
            return;
        }
        if (AttackTimer <= 0.0f)
        {
            Press(EKeys::F);
            RecordWait = 0.52f;
        }
        return;
    }
    if (RecordPhase == 3)
    {
        const int32 Index = Order[RecordRoomStep];
        StagePlayer(MotifConsoles[Index]->GetActorLocation() + FVector(0, -100, 100));
        Press(EKeys::E);
        RecordPhase = 6;
        RecordWait = 0.5f;
        return;
    }
    if (RecordPhase == 6)
    {
        const int32 Index = Order[RecordRoomStep];
        if (!Collected[Index])
        {
            UE_LOG(LogTemp, Error, TEXT("TUNING_RECORD_FAIL motif %s"), *RoomNames[Index].ToString());
            bRecordRun = false;
            return;
        }
        if (!bFinalEntered)
        {
            Press(EKeys::R);
        }
        UE_LOG(LogTemp, Display, TEXT("TUNING_RECORD_MOTIF %s count=%d"),
               *RoomNames[Index].ToString(), MotifCount);
        ++RecordRoomStep;
        RecordPhase = 1;
        RecordWait = 2.0f;
        return;
    }
    if (RecordPhase == 5 && ExitConsole.IsValid())
    {
        StagePlayer(ExitConsole->GetActorLocation() + FVector(0, -100, 100));
        Press(EKeys::E);
        RecordPhase = 7;
        RecordWait = 0.5f;
        return;
    }
    if (RecordPhase == 7)
    {
        if (!bRunWon)
        {
            UE_LOG(LogTemp, Error, TEXT("TUNING_RECORD_FAIL final exit"));
        }
        else
        {
            UE_LOG(LogTemp, Display,
                   TEXT("TUNING_RECORD_RUN_PASS map=1 attacks=1 motifs=4 escalation=1 final=1 exit=1"));
        }
        bRecordRun = false;
    }
}

void ATuningRunDirector::Attack()
{
    if (!CanEnemiesAct() || AttackTimer > 0.0f)
    {
        return;
    }
    APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    if (!Player)
    {
        return;
    }
    if (Energy < 3.0f)
    {
        SetMessage(TEXT("LOW ENERGY - WAIT OR REST"), 1.5f);
        return;
    }
    AttackTimer = 0.38f;
    Energy -= 3.0f;
    ATuningEnemy* Target = nullptr;
    float Closest = 700.0f;
    for (const TWeakObjectPtr<ATuningEnemy>& Candidate : Enemies)
    {
        if (Candidate.IsValid() && Candidate->IsAlive())
        {
            if (bIntelRun && !bFinalEntered && Candidate == BossEnemy) continue;
            const float Distance = FVector::Dist2D(Player->GetActorLocation(), Candidate->GetActorLocation());
            if (Distance < Closest)
            {
                Closest = Distance;
                Target = Candidate.Get();
            }
        }
    }
    if (!Target)
    {
        SetMessage(TEXT("NO ENEMY IN ATTACK RANGE"), 1.0f);
        return;
    }
    const FName TargetRoom = Target->GetRoom();
    const FVector TargetLocation = Target->GetActorLocation();
    const bool bDefeated = Target->GetHitPoints() <= ((bIntelRun && bSupportUsed) ? 2 : 1);
    DrawDebugLine(GetWorld(), Player->GetActorLocation() + FVector(0, 0, 70),
                  TargetLocation + FVector(0, 0, 55), FColor::Orange,
                  false, 0.22f, 0, 9.0f);
    Target->TakePlayerHit();
    if (bIntelRun && bSupportUsed && IsValid(Target) && Target->IsAlive()) Target->TakePlayerHit();
    SetMessage(bDefeated ? TEXT("ENEMY DISABLED") : TEXT("HIT - ATTACK AGAIN"), 1.0f);
    UE_LOG(LogTemp, Display, TEXT("TUNING_PLAYER_ATTACK room=%s range=%.0f"),
           *TargetRoom.ToString(), Closest);
}

void ATuningRunDirector::Interact()
{
    if (bIntelRun) { InteractIntel(); return; }
    if (!CanEnemiesAct())
    {
        return;
    }
    if (!bHasMap && MapTable.IsValid() && Near(MapTable.Get()))
    {
        bHasMap = true;
        SetMessage(TEXT("지도 획득 완료! 2번 방 해금 단말로 이동해 E를 누르세요."), 4.0f);
        UE_LOG(LogTemp, Display, TEXT("TUNING_MAP_PICKED_UP"));
        return;
    }
    if (!bHasMap)
    {
        SetMessage(TEXT("1번 빈 지도 작업대에서 먼저 E를 눌러 지도를 획득하세요."));
        return;
    }
    if (!bRoomsUnlocked && UnlockConsole.IsValid() && Near(UnlockConsole.Get()))
    {
        bRoomsUnlocked = true;
        for (const TWeakObjectPtr<AStaticMeshActor>& Gate : RoomGates)
        {
            if (Gate.IsValid())
            {
                Gate->SetActorEnableCollision(false);
                Gate->GetStaticMeshComponent()->SetCanEverAffectNavigation(false);
                Gate->SetActorHiddenInGame(true);
            }
        }
        SetMessage(TEXT("작업실 4개 해금 완료! 원하는 방으로 이동하세요."), 5.0f);
        UE_LOG(LogTemp, Display, TEXT("TUNING_ROOMS_UNLOCKED gates=%d"), RoomGates.Num());
        return;
    }
    if (!bRoomsUnlocked)
    {
        SetMessage(TEXT("2번 방 해금 단말 가까이에서 E를 누르세요."));
        return;
    }
    if (bFinalEntered)
    {
        if (ExitConsole.IsValid() && Near(ExitConsole.Get(), 300.0f))
        {
            if (FinalAlive == 0)
            {
                bRunWon = true;
                if (APlayerController* Controller = UGameplayStatics::GetPlayerController(this, 0))
                {
                    Controller->StopMovement();
                    Controller->bShowMouseCursor = false;
                }
                SetMessage(TEXT("RUN CLEARED - EXIT OPEN"), 60.0f);
                UE_LOG(LogTemp, Display, TEXT("TUNING_RUN_CLEARED"));
            }
            else
            {
                SetMessage(TEXT("DEFEAT ALL FINAL ENEMIES FIRST"));
            }
        }
        return;
    }
    for (int32 Index = 0; Index < RoomNames.Num(); ++Index)
    {
        if (MotifConsoles[Index].IsValid() && Near(MotifConsoles[Index].Get()))
        {
            if (Collected[Index])
            {
                SetMessage(TEXT("SYMBOL ALREADY ON MAP"));
            }
            else if (AliveCounts[Index] > 0)
            {
                SetMessage(TEXT("DEFEAT ALL ENEMIES IN THIS ROOM FIRST"));
            }
            else
            {
                Collected[Index] = true;
                ++MotifCount;
                SetMessage(RoomNames[Index].ToString().ToUpper() + TEXT(" SYMBOL DRAWN ON MAP"), 4.0f);
                UE_LOG(LogTemp, Display, TEXT("TUNING_MOTIF room=%s count=%d"),
                       *RoomNames[Index].ToString(), MotifCount);
                if (MotifCount == 2)
                {
                    for (const TWeakObjectPtr<ATuningEnemy>& Enemy : Enemies)
                    {
                        if (Enemy.IsValid())
                        {
                            Enemy->AddEscalation();
                        }
                    }
                }
                if (MotifCount == 4)
                {
                    EnterFinalRoom();
                }
            }
            return;
        }
    }
}

void ATuningRunDirector::Rest()
{
    if (bIntelRun) { if (SupportStation.IsValid() && Near(SupportStation.Get())) InteractIntel(); return; }
    if (!CanEnemiesAct() || bFinalEntered)
    {
        return;
    }
    APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    const int32 Index = Player ? RoomAt(Player->GetActorLocation()) : INDEX_NONE;
    if (Collected.IsValidIndex(Index) && Collected[Index] && AliveCounts[Index] == 0)
    {
        Health = 100.0f;
        Energy = 100.0f;
        SetMessage(TEXT("SAFE ROOM REST - HEALTH AND ENERGY RESTORED"));
        UE_LOG(LogTemp, Display, TEXT("TUNING_REST room=%s"), *RoomNames[Index].ToString());
    }
}

void ATuningRunDirector::EnterFinalRoom()
{
    if (MotifCount != 4 || bFinalEntered)
    {
        return;
    }
    bFinalEntered = true;
    GateBlocker->SetRelativeLocation(FinalReturnGate);
    APlayerController* Controller = UGameplayStatics::GetPlayerController(this, 0);
    APawn* Player = Controller ? Controller->GetPawn() : nullptr;
    if (Player)
    {
        Controller->StopMovement();
        Player->SetActorLocation(FinalArrival, false, nullptr, ETeleportType::TeleportPhysics);
    }
    SetMessage(TEXT("FINAL DISPATCH - NO RETURN"), 5.0f);
    UE_LOG(LogTemp, Display, TEXT("TUNING_FINAL_ENTERED motifs=%d final_enemies=%d"),
           MotifCount, FinalAlive);
}

void ATuningRunDirector::OnEnemyDefeated(FName Room)
{
    if (bIntelRun)
    {
        if (Room == TEXT("Boss")) CompleteIntelRun();
        return;
    }
    if (Room == TEXT("Final"))
    {
        FinalAlive = FMath::Max(0, FinalAlive - 1);
        if (FinalAlive == 0)
        {
            SetMessage(TEXT("FINAL ROOM CLEARED - REACH EXIT CONSOLE"), 5.0f);
        }
    }
    else
    {
        const int32 Index = RoomNames.IndexOfByKey(Room);
        if (AliveCounts.IsValidIndex(Index))
        {
            AliveCounts[Index] = FMath::Max(0, AliveCounts[Index] - 1);
            if (AliveCounts[Index] == 0)
            {
                SetMessage(TEXT("ROOM SAFE - INTERACT WITH SYMBOL CONSOLE"), 4.0f);
            }
        }
    }
    UE_LOG(LogTemp, Display, TEXT("TUNING_ENEMY_DEFEATED room=%s"), *Room.ToString());
}

void ATuningRunDirector::ApplyPlayerDamage(float Amount)
{
    if (!CanEnemiesAct())
    {
        return;
    }
    Health = FMath::Max(0.0f, Health - Amount);
    if (Health <= 0.0f)
    {
        bRunLost = true;
        SetMessage(TEXT("RUN FAILED"), 60.0f);
        UE_LOG(LogTemp, Display, TEXT("TUNING_RUN_FAILED"));
    }
}

void ATuningRunDirector::SetMessage(const FString& Text, float Seconds)
{
    Message = Text;
    MessageTimer = Seconds;
}

int32 ATuningRunDirector::RoomAt(const FVector& Position) const
{
    for (int32 Index = 0; Index < RoomCenters.Num(); ++Index)
    {
        if (FMath::Abs(Position.X - RoomCenters[Index].X) < 960.0f &&
            FMath::Abs(Position.Y - RoomCenters[Index].Y) < 960.0f)
        {
            return Index;
        }
    }
    return INDEX_NONE;
}

bool ATuningRunDirector::Near(const AActor* Target, float Range) const
{
    const APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    return Player && Target &&
           FVector::Dist2D(Player->GetActorLocation(), Target->GetActorLocation()) <= Range;
}

bool ATuningRunDirector::HasMotif(int32 Index) const
{
    return Collected.IsValidIndex(Index) && Collected[Index];
}

int32 ATuningRunDirector::GetAliveCount(int32 Index) const
{
    return AliveCounts.IsValidIndex(Index) ? AliveCounts[Index] : 0;
}

FString ATuningRunDirector::GetCurrentArea() const
{
    if (bIntelRun)
    {
        if (bFinalEntered) return TEXT("보스룸");
        const APawn* Pawn = UGameplayStatics::GetPlayerPawn(this, 0);
        if (!Pawn) return TEXT("시작");
        const FVector P = Pawn->GetActorLocation();
        if (bFinalEntered) return TEXT("보스룸");
        if (P.X < 800) return TEXT("시작");
        if (P.X < 2400) return TEXT("정보 획득 1");
        if (P.X < 3200) return TEXT("연결 통로");
        if (P.X < 4800) return TEXT("분기 공간");
        return P.Y > 800 ? TEXT("재정비 구역") : TEXT("정보 획득 2");
    }
    const APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    if (!Player)
    {
        return TEXT("HUB");
    }
    if (bFinalEntered)
    {
        return TEXT("FINAL DISPATCH");
    }
    const int32 Index = RoomAt(Player->GetActorLocation());
    return RoomNames.IsValidIndex(Index) ? RoomNames[Index].ToString().ToUpper() : TEXT("HUB");
}

FString ATuningRunDirector::GetPrompt() const
{
    if (bIntelRun) return IntelPrompt();
    if (bRunWon || bRunLost)
    {
        return TEXT("RESTART THE GAME FOR A NEW RUN");
    }
    if (!bHasMap && MapTable.IsValid() && Near(MapTable.Get()))
    {
        return TEXT("[E] 빈 지도 획득 · 작업대에 가까이 서세요");
    }
    if (!bRoomsUnlocked)
    {
        return UnlockConsole.IsValid() && Near(UnlockConsole.Get())
            ? (bHasMap ? TEXT("[E] 네 작업실의 잠금 해제") : TEXT("지도 필요 · 1번 작업대에서 먼저 E로 획득하세요"))
            : (bHasMap ? TEXT("현재 목표: 2번 방 해금 단말로 이동 후 E") : TEXT("현재 목표: 1번 빈 지도 작업대로 이동 후 E"));
    }
    if (bFinalEntered)
    {
        if (ExitConsole.IsValid() && Near(ExitConsole.Get(), 300.0f))
        {
            return FinalAlive == 0 ? TEXT("E  EXIT FINAL ROOM") : TEXT("DEFEAT ALL FINAL ENEMIES");
        }
        return TEXT("F  ATTACK   |   NO RETURN");
    }
    const APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    const int32 Index = Player ? RoomAt(Player->GetActorLocation()) : INDEX_NONE;
    if (RoomNames.IsValidIndex(Index))
    {
        if (MotifConsoles[Index].IsValid() && Near(MotifConsoles[Index].Get()))
        {
            if (AliveCounts[Index] > 0)
            {
                return TEXT("DEFEAT ALL ENEMIES BEFORE INTERACTING");
            }
            return Collected[Index] ? TEXT("R  REST IN CLEARED ROOM") : TEXT("E  TAKE SYMBOL");
        }
        return AliveCounts[Index] > 0 ? TEXT("F  ATTACK ROGUE MECHANICS") :
               (Collected[Index] ? TEXT("R  REST IN CLEARED ROOM") : TEXT("FIND SYMBOL CONSOLE"));
    }
    return bHasMap ? TEXT("방 순서는 자유입니다 · 몬스터 처치 후 E로 문양 획득") : TEXT("현재 목표: 1번 빈 지도 작업대로 이동 후 E");
}
