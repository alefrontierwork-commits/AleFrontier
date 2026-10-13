#include "TuningPlayerController.h"

#include "TuningRunDirector.h"
#include "TuningEnemy.h"
#include "Blueprint/AIBlueprintHelperLibrary.h"
#include "Components/InputComponent.h"
#include "EngineUtils.h"
#include "InputCoreTypes.h"
#include "NavigationSystem.h"
#include "NavigationPath.h"
#include "NavMesh/NavMeshBoundsVolume.h"
#include "HAL/PlatformMisc.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "TimerManager.h"
#include "GameFramework/SpringArmComponent.h"
#include "Camera/CameraComponent.h"
#include "Camera/CameraActor.h"
#include "GameFramework/HUD.h"
#include "UnrealClient.h"
#include "Misc/Paths.h"

ATuningPlayerController::ATuningPlayerController()
{
    bShowMouseCursor = true;
    DefaultMouseCursor = EMouseCursor::Crosshairs;
    bEnableClickEvents = true;
}

void ATuningPlayerController::BeginPlay()
{
    Super::BeginPlay();
    FInputModeGameAndUI InputMode;
    InputMode.SetLockMouseToViewportBehavior(EMouseLockMode::DoNotLock);
    InputMode.SetHideCursorDuringCapture(false);
    SetInputMode(InputMode);
    bShowMouseCursor = true;
    if ((GetWorld()->GetMapName().Contains(TEXT("ZeroTopDown")) || GetWorld()->GetMapName().Contains(TEXT("ZeroIntel"))) && GetPawn())
    {
        if (USpringArmComponent* Boom = GetPawn()->FindComponentByClass<USpringArmComponent>())
        {
            Boom->SetUsingAbsoluteRotation(true);
            Boom->SetWorldRotation(FRotator(-90, -90, 0));
            Boom->TargetArmLength = GetWorld()->GetMapName().Contains(TEXT("ZeroIntel")) ? 3400.0f : 2600.0f;
            Boom->bDoCollisionTest = false;
        }
        if (UCameraComponent* Camera = GetPawn()->FindComponentByClass<UCameraComponent>())
            Camera->SetFieldOfView(60);
    }
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningLayoutSmoke")))
    {
        FTimerHandle Timer;
        GetWorldTimerManager().SetTimer(Timer, this, &ATuningPlayerController::StartLayoutSmoke, 3.0f, false);
    }
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningTopPreview")))
    {
        FTimerHandle Start, Overview, Shot, Exit;
        GetWorldTimerManager().SetTimer(Start, []() {
            FScreenshotRequest::RequestScreenshot(FPaths::ProjectSavedDir()/TEXT("Screenshots/TopDown_Play.png"), true, false);
        }, 4.0f, false);
        GetWorldTimerManager().SetTimer(Overview, [this]() {
            if (GetHUD()) GetHUD()->bShowHUD = false;
            for (TActorIterator<ACameraActor> It(GetWorld()); It; ++It)
                if (It->ActorHasTag(TEXT("TuningOverview"))) { SetViewTarget(*It); break; }
        }, 5.0f, false);
        GetWorldTimerManager().SetTimer(Shot, []() {
            FScreenshotRequest::RequestScreenshot(FPaths::ProjectSavedDir()/TEXT("Screenshots/TopDown_Layout.png"), false, false);
        }, 7.0f, false);
        GetWorldTimerManager().SetTimer(Exit, []() { FPlatformMisc::RequestExit(false); }, 8.5f, false);
    }
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningMoveSmoke")))
    {
        FTimerHandle Timer;
        GetWorldTimerManager().SetTimer(Timer, this,
            &ATuningPlayerController::StartMoveSmokeTest, 2.0f, false);
    }
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningGateMoveSmoke")))
    {
        FTimerHandle Timer;
        GetWorldTimerManager().SetTimer(Timer, this,
            &ATuningPlayerController::StartGateMoveSmokeTest, 2.0f, false);
    }
}

void ATuningPlayerController::SetupInputComponent()
{
    Super::SetupInputComponent();
    check(InputComponent);
    InputComponent->BindKey(EKeys::LeftMouseButton, IE_Pressed, this,
                            &ATuningPlayerController::MoveToCursor);
    InputComponent->BindKey(EKeys::F, IE_Pressed, this, &ATuningPlayerController::Attack);
    InputComponent->BindKey(EKeys::E, IE_Pressed, this, &ATuningPlayerController::Interact);
    InputComponent->BindKey(EKeys::R, IE_Pressed, this, &ATuningPlayerController::Rest);
    UE_LOG(LogTemp, Display, TEXT("TUNING_CONTROLLER_INPUT_READY click=move F=attack E=interact R=rest"));
}

ATuningRunDirector* ATuningPlayerController::GetDirector()
{
    if (!Director.IsValid())
    {
        for (TActorIterator<ATuningRunDirector> It(GetWorld()); It; ++It)
        {
            Director = *It;
            break;
        }
    }
    return Director.Get();
}

void ATuningPlayerController::MoveToCursor()
{
    UE_LOG(LogTemp, Display, TEXT("TUNING_CLICK_RECEIVED"));
    FHitResult Hit;
    if (GetHitResultUnderCursor(ECC_Visibility, false, Hit) && Hit.bBlockingHit)
    {
        MoveToLocation(Hit.ImpactPoint);
    }
    else
    {
        UE_LOG(LogTemp, Warning, TEXT("TUNING_CLICK_NO_WORLD_HIT"));
    }
}

void ATuningPlayerController::MoveToLocation(const FVector& Destination)
{
    if (ATuningRunDirector* Run = GetDirector(); Run && (Run->HasWon() || Run->IsDoorCinematic()))
        return;
    UNavigationSystemV1* Nav = UNavigationSystemV1::GetCurrent(GetWorld());
    FNavLocation Projected;
    if (!Nav || !Nav->ProjectPointToNavigation(Destination, Projected,
                                               FVector(250, 250, 400)))
    {
        int32 BoundsCount = 0;
        FVector BoundsSize = FVector::ZeroVector;
        for (TActorIterator<ANavMeshBoundsVolume> It(GetWorld()); It; ++It)
        {
            ++BoundsCount;
            BoundsSize = It->GetComponentsBoundingBox().GetSize();
        }
        UE_LOG(LogTemp, Warning,
               TEXT("TUNING_MOVE_NO_NAV system=%d data=%d bounds=%d size=%s destination=%s"),
               Nav != nullptr, Nav && Nav->GetDefaultNavDataInstance() != nullptr,
               BoundsCount, *BoundsSize.ToCompactString(), *Destination.ToCompactString());
        return;
    }
    UAIBlueprintHelperLibrary::SimpleMoveToLocation(this, Projected.Location);
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningGateMoveSmoke")) && GetPawn())
    {
        const ANavigationData* Data = Nav->GetDefaultNavDataInstance();
        UNavigationPath* Path = UNavigationSystemV1::FindPathToLocationSynchronously(
            this, GetPawn()->GetActorLocation(), Projected.Location);
        FString Points;
        if (Path)
        {
            for (const FVector& Point : Path->PathPoints)
            {
                Points += Point.ToCompactString() + TEXT(";");
            }
        }
        FString Samples;
        for (int32 SampleY : {500, 650, 800, 1000, 1300})
        {
            FNavLocation Sample;
            const bool bProjected = Nav->ProjectPointToNavigation(FVector(0, SampleY, 0), Sample,
                                                                  FVector(30, 30, 300));
            Samples += FString::Printf(TEXT("%d:%d:%s;"), SampleY, bProjected,
                                       bProjected ? *Sample.Location.ToCompactString() : TEXT("none"));
        }
        UE_LOG(LogTemp, Display, TEXT("TUNING_GATE_PATH mode=%d valid=%d partial=%d samples=%s points=%s"),
               Data ? static_cast<int32>(Data->GetRuntimeGenerationMode()) : -1,
               Path && Path->IsValid(), Path && Path->IsPartial(), *Samples, *Points);
    }
    UE_LOG(LogTemp, Display, TEXT("TUNING_MOVE_REQUEST destination=%s"),
           *Projected.Location.ToCompactString());
}

void ATuningPlayerController::StartMoveSmokeTest()
{
    APawn* ControlledPawn = GetPawn();
    if (!ControlledPawn)
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_MOVE_SMOKE_FAIL no pawn"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    MoveSmokeStart = ControlledPawn->GetActorLocation();
    MoveToLocation(MoveSmokeStart + FVector(300, 0, 0));
    FTimerHandle Timer;
    GetWorldTimerManager().SetTimer(Timer, this,
        &ATuningPlayerController::CheckMoveSmokeTest, 2.0f, false);
}

void ATuningPlayerController::CheckMoveSmokeTest()
{
    const APawn* ControlledPawn = GetPawn();
    const float Distance = ControlledPawn ? FVector::Dist2D(MoveSmokeStart,
                                                           ControlledPawn->GetActorLocation()) : 0.0f;
    if (Distance > 100.0f)
    {
        UE_LOG(LogTemp, Display, TEXT("TUNING_MOVE_SMOKE_PASS distance=%.1f"), Distance);
    }
    else
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_MOVE_SMOKE_FAIL distance=%.1f"), Distance);
    }
    FPlatformMisc::RequestExit(false);
}

void ATuningPlayerController::StartGateMoveSmokeTest()
{
    if (!GetPawn() || !GetDirector() || GetDirector()->AreRoomsUnlocked())
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_GATE_MOVE_FAIL start state missing"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    MoveToLocation(FVector(0, 1300, 0));
    FTimerHandle Timer;
    GetWorldTimerManager().SetTimer(Timer, this,
        &ATuningPlayerController::UnlockGateMoveSmokeTest, 3.0f, false);
}

void ATuningPlayerController::UnlockGateMoveSmokeTest()
{
    APawn* ControlledPawn = GetPawn();
    ATuningRunDirector* Run = GetDirector();
    if (!ControlledPawn || !Run || ControlledPawn->GetActorLocation().Y >= 900.0f)
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_GATE_MOVE_FAIL crossed locked north gate"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    StopMovement();
    ControlledPawn->SetActorLocation(FVector(0, 230, 100), false, nullptr, ETeleportType::TeleportPhysics);
    Run->Interact();
    ControlledPawn->SetActorLocation(FVector(-350, -100, 100), false, nullptr, ETeleportType::TeleportPhysics);
    Run->Interact();
    if (!Run->HasMap() || !Run->AreRoomsUnlocked())
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_GATE_MOVE_FAIL unlock interaction"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    if (FParse::Param(FCommandLine::Get(), TEXT("TuningTwoMotifRoutes")))
    {
        for (const FName Room : {FName(TEXT("Workshop")), FName(TEXT("Intake"))})
        {
            for (TActorIterator<ATuningEnemy> It(GetWorld()); It; ++It)
            {
                if (It->GetRoom() == Room)
                    while (It->IsAlive()) It->TakePlayerHit();
            }
            for (TActorIterator<AActor> It(GetWorld()); It; ++It)
            {
                if (It->ActorHasTag(FName(*(TEXT("TuningMotif_") + Room.ToString()))))
                {
                    ControlledPawn->SetActorLocation(It->GetActorLocation() + FVector(0, -80, 100));
                    Run->Interact();
                    Run->Rest();
                    break;
                }
            }
        }
        if (Run->GetMotifCount() != 2)
        {
            UE_LOG(LogTemp, Error, TEXT("TUNING_GATE_MOVE_FAIL two motif setup"));
            FPlatformMisc::RequestExit(false);
            return;
        }
    }
    ControlledPawn->SetActorLocation(FVector(0, 0, 100), false, nullptr, ETeleportType::TeleportPhysics);
    FTimerHandle Timer;
    GetWorldTimerManager().SetTimer(Timer, this,
        &ATuningPlayerController::CheckGateMoveSmokeTest, 1.0f, false);
}

void ATuningPlayerController::CheckGateMoveSmokeTest()
{
    if (!GetPawn() || !GetDirector() || !GetDirector()->AreRoomsUnlocked())
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_GATE_MOVE_FAIL missing unlocked state"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    const FVector Destinations[] = {FVector(0, 2250, 0), FVector(2250, 0, 0),
                                    FVector(0, -2250, 0), FVector(-2250, 0, 0)};
    const FVector Destination = Destinations[GateSmokeIndex];
    MoveToLocation(Destination);
    // Observe actual pawn movement after the dynamic navmesh processes gate removal.
    FTimerHandle Timer;
    GetWorldTimerManager().SetTimer(Timer, [this]()
    {
        const APawn* ControlledPawn = GetPawn();
        const FVector Position = ControlledPawn ? ControlledPawn->GetActorLocation() : FVector::ZeroVector;
        const float AxisProgress = GateSmokeIndex == 0 ? Position.Y :
            (GateSmokeIndex == 1 ? Position.X :
             (GateSmokeIndex == 2 ? -Position.Y : -Position.X));
        if (AxisProgress >= 2100.0f)
        {
            UE_LOG(LogTemp, Display, TEXT("TUNING_GATE_ROUTE_PASS index=%d position=%s"),
                   GateSmokeIndex, *Position.ToCompactString());
            ++GateSmokeIndex;
            if (GateSmokeIndex == 4)
            {
                UE_LOG(LogTemp, Display, TEXT("TUNING_GATE_MOVE_PASS locked=1 unlocked_routes=4"));
                FPlatformMisc::RequestExit(false);
                return;
            }
            StopMovement();
            GetPawn()->SetActorLocation(FVector(0, 0, 100), false, nullptr,
                                        ETeleportType::TeleportPhysics);
            FTimerHandle NextTimer;
            GetWorldTimerManager().SetTimer(NextTimer, this,
                &ATuningPlayerController::CheckGateMoveSmokeTest, 1.0f, false);
            return;
        }
        else
        {
            FHitResult Hit;
            FCollisionQueryParams Params;
            Params.AddIgnoredActor(ControlledPawn);
            const bool bBlocked = GetWorld()->SweepSingleByChannel(
                Hit, Position, Position + (FVector::ZeroVector - Position).GetSafeNormal2D() * -250,
                FQuat::Identity,
                ECC_Pawn, FCollisionShape::MakeCapsule(35, 90), Params);
            UE_LOG(LogTemp, Error, TEXT("TUNING_GATE_MOVE_FAIL unlocked corridor blocked position=%s"),
                   *Position.ToCompactString());
            UE_LOG(LogTemp, Error, TEXT("TUNING_GATE_SWEEP blocked=%d actor=%s impact=%s"),
                   bBlocked, bBlocked && Hit.GetActor() ? *Hit.GetActor()->GetName() : TEXT("none"),
                   *Hit.ImpactPoint.ToCompactString());
        }
        FPlatformMisc::RequestExit(false);
    }, 10.0f, false);
}

void ATuningPlayerController::Attack()
{
    UE_LOG(LogTemp, Display, TEXT("TUNING_KEY_F_RECEIVED"));
    if (ATuningRunDirector* Run = GetDirector())
    {
        Run->Attack();
    }
}

void ATuningPlayerController::StartLayoutSmoke()
{
    ATuningRunDirector* Run = GetDirector();
    if (!Run || !GetPawn() || !Run->GetMapGuideTarget() || !Run->GetUnlockGuideTarget())
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_LAYOUT_FAIL setup"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    GetPawn()->SetActorLocation(Run->GetMapGuideTarget()->GetActorLocation() + FVector(0,-100,100));
    Run->Interact();
    GetPawn()->SetActorLocation(Run->GetUnlockGuideTarget()->GetActorLocation() + FVector(0,-100,100));
    Run->Interact();
    GetPawn()->SetActorLocation(FVector(0,0,100));
    for (TActorIterator<ATuningEnemy> It(GetWorld()); It; ++It)
    {
        It->SetActorTickEnabled(false);
        It->SetActorEnableCollision(false);
    }
    for (int32 Index=0; Index<4; ++Index)
    {
        const FName Tag(*FString::Printf(TEXT("TuningRoute_%d"), Index));
        for (TActorIterator<AActor> It(GetWorld()); It; ++It)
            if (It->ActorHasTag(Tag)) { LayoutRoute.Add(It->GetActorLocation()); LayoutRoute.Add(FVector(0,0,0)); break; }
    }
    if (!Run->AreRoomsUnlocked() || LayoutRoute.Num()!=8)
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_LAYOUT_FAIL markers/unlock"));
        FPlatformMisc::RequestExit(false);
        return;
    }
    LayoutDeadline = GetWorld()->GetTimeSeconds()+40;
    MoveToLocation(LayoutRoute[0]);
    FTimerHandle Timer;
    GetWorldTimerManager().SetTimer(Timer, this, &ATuningPlayerController::CheckLayoutSmoke, .25f, false);
}

void ATuningPlayerController::CheckLayoutSmoke()
{
    const float Distance = FVector::Dist2D(GetPawn()->GetActorLocation(), LayoutRoute[LayoutStep]);
    if (Distance < 120)
    {
        UE_LOG(LogTemp, Display, TEXT("TUNING_LAYOUT_ROUTE_PASS step=%d position=%s"), LayoutStep, *GetPawn()->GetActorLocation().ToCompactString());
        if (++LayoutStep == LayoutRoute.Num())
        {
            UE_LOG(LogTemp, Display, TEXT("TUNING_LAYOUT_PASS four_rooms_and_return=1"));
            FPlatformMisc::RequestExit(false);
            return;
        }
        LayoutDeadline = GetWorld()->GetTimeSeconds()+40;
        MoveToLocation(LayoutRoute[LayoutStep]);
    }
    if (GetWorld()->GetTimeSeconds() > LayoutDeadline)
    {
        UE_LOG(LogTemp, Error, TEXT("TUNING_LAYOUT_FAIL step=%d distance=%.1f position=%s"), LayoutStep, Distance, *GetPawn()->GetActorLocation().ToCompactString());
        FPlatformMisc::RequestExit(false);
        return;
    }
    FTimerHandle Timer;
    GetWorldTimerManager().SetTimer(Timer, this, &ATuningPlayerController::CheckLayoutSmoke, .25f, false);
}

void ATuningPlayerController::Interact()
{
    UE_LOG(LogTemp, Display, TEXT("TUNING_KEY_E_RECEIVED"));
    if (ATuningRunDirector* Run = GetDirector())
    {
        Run->Interact();
    }
}

void ATuningPlayerController::Rest()
{
    if (ATuningRunDirector* Run = GetDirector())
    {
        Run->Rest();
    }
}
