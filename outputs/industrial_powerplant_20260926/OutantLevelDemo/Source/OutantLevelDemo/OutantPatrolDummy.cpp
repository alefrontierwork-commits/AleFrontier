#include "OutantPatrolDummy.h"

#include "AIController.h"
#include "Components/CapsuleComponent.h"
#include "Components/StaticMeshComponent.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "NavigationSystem.h"
#include "Navigation/PathFollowingComponent.h"
#include "TimerManager.h"
#include "UObject/ConstructorHelpers.h"

AOutantPatrolDummy::AOutantPatrolDummy()
{
    PrimaryActorTick.bCanEverTick = true;
    AutoPossessAI = EAutoPossessAI::PlacedInWorldOrSpawned;
    AIControllerClass = AAIController::StaticClass();

    GetCapsuleComponent()->InitCapsuleSize(45.0f, 90.0f);
    GetCharacterMovement()->MaxWalkSpeed = MoveSpeed;
    GetCharacterMovement()->bOrientRotationToMovement = true;
    bUseControllerRotationYaw = false;

    MarkerMesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("MarkerMesh"));
    MarkerMesh->SetupAttachment(GetCapsuleComponent());
    MarkerMesh->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    MarkerMesh->SetRelativeScale3D(FVector(0.9f, 0.9f, 1.8f));

    static ConstructorHelpers::FObjectFinder<UStaticMesh> SphereMesh(TEXT("/Engine/BasicShapes/Sphere.Sphere"));
    if (SphereMesh.Succeeded())
    {
        MarkerMesh->SetStaticMesh(SphereMesh.Object);
    }
}

void AOutantPatrolDummy::Tick(float DeltaSeconds)
{
    Super::Tick(DeltaSeconds);

    if (!bSafeLocalMovement || !bMoveIssued)
    {
        return;
    }

    SafeMoveElapsed += DeltaSeconds;
    FVector Direction = CurrentTarget - GetActorLocation();
    Direction.Z = 0.0f;
    if (Direction.SizeSquared() > FMath::Square(10.0f))
    {
        AddMovementInput(Direction.GetSafeNormal(), 1.0f);
    }
}

void AOutantPatrolDummy::BeginPlay()
{
    Super::BeginPlay();

    HomeLocation = GetActorLocation();
    GetCharacterMovement()->MaxWalkSpeed = MoveSpeed;
    UE_LOG(
        LogTemp,
        Display,
        TEXT("[OutantPatrol] BEGIN name=%s home=%s radius=%.0f"),
        *GetName(),
        *HomeLocation.ToCompactString(),
        PatrolRadius);

    if (bPatrolEnabled)
    {
        GetWorldTimerManager().SetTimer(WaitTimer, this, &AOutantPatrolDummy::StartPatrol, 1.0f, false);
    }
}

void AOutantPatrolDummy::StartPatrol()
{
    if (!bPatrolEnabled)
    {
        return;
    }

    UNavigationSystemV1* Navigation = FNavigationSystem::GetCurrent<UNavigationSystemV1>(GetWorld());
    FNavLocation Candidate;
    if (Navigation && Navigation->GetRandomReachablePointInRadius(HomeLocation, PatrolRadius, Candidate))
    {
        bReturningHome = false;
        UE_LOG(
            LogTemp,
            Display,
            TEXT("[OutantPatrol] PATROL name=%s target=%s"),
            *GetName(),
            *Candidate.Location.ToCompactString());
        IssueMove(Candidate.Location);
        return;
    }

    FVector SafeTarget;
    if (FindSafeLocalTarget(SafeTarget))
    {
        bReturningHome = false;
        UE_LOG(
            LogTemp,
            Display,
            TEXT("[OutantPatrol] SAFE_PATROL name=%s target=%s"),
            *GetName(),
            *SafeTarget.ToCompactString());
        IssueSafeLocalMove(SafeTarget);
        return;
    }

    UE_LOG(LogTemp, Warning, TEXT("[OutantPatrol] NO_SAFE_TARGET name=%s"), *GetName());

    GetWorldTimerManager().SetTimer(WaitTimer, this, &AOutantPatrolDummy::StartPatrol, WaitTime, false);
}

void AOutantPatrolDummy::ReturnHome()
{
    bReturningHome = true;
    UE_LOG(LogTemp, Display, TEXT("[OutantPatrol] RETURN name=%s"), *GetName());
    IssueMove(HomeLocation);
}

void AOutantPatrolDummy::IssueMove(const FVector& Destination)
{
    AAIController* AIController = Cast<AAIController>(GetController());
    if (!AIController)
    {
        SpawnDefaultController();
        AIController = Cast<AAIController>(GetController());
    }

    if (!AIController)
    {
        IssueSafeLocalMove(Destination);
        return;
    }

    CurrentTarget = Destination;
    const EPathFollowingRequestResult::Type Result = AIController->MoveToLocation(
        Destination,
        20.0f,
        true,
        true,
        false,
        true,
        nullptr,
        true);

    bMoveIssued = Result != EPathFollowingRequestResult::Failed;
    if (!bMoveIssued)
    {
        IssueSafeLocalMove(Destination);
        return;
    }

    bSafeLocalMovement = false;
    SafeMoveElapsed = 0.0f;

    GetWorldTimerManager().SetTimer(PollTimer, this, &AOutantPatrolDummy::PollMovement, 0.2f, true);
}

void AOutantPatrolDummy::IssueSafeLocalMove(const FVector& Destination)
{
    CurrentTarget = Destination;
    bMoveIssued = true;
    bSafeLocalMovement = true;
    SafeMoveElapsed = 0.0f;
    GetWorldTimerManager().SetTimer(PollTimer, this, &AOutantPatrolDummy::PollMovement, 0.2f, true);
}

void AOutantPatrolDummy::PollMovement()
{
    const float DistanceFromHome = FVector::Dist2D(GetActorLocation(), HomeLocation);
    if (DistanceFromHome > PatrolRadius + 50.0f)
    {
        UE_LOG(
            LogTemp,
            Error,
            TEXT("[OutantPatrol] OUT_OF_RANGE name=%s distance=%.1f"),
            *GetName(),
            DistanceFromHome);
        if (AAIController* AIController = Cast<AAIController>(GetController()))
        {
            AIController->StopMovement();
        }
        GetWorldTimerManager().ClearTimer(PollTimer);
        bMoveIssued = false;
        bSafeLocalMovement = false;
        bReturningHome = true;
        IssueMove(HomeLocation);
        return;
    }

    const bool bReachedTarget = FVector::Dist2D(GetActorLocation(), CurrentTarget) <= 30.0f;
    if (bSafeLocalMovement)
    {
        if (bReachedTarget || SafeMoveElapsed >= 4.0f)
        {
            GetWorldTimerManager().ClearTimer(PollTimer);
            bMoveIssued = false;
            bSafeLocalMovement = false;
            UE_LOG(
                LogTemp,
                Display,
                TEXT("[OutantPatrol] %s name=%s distance_from_home=%.1f reached=%s"),
                bReturningHome ? TEXT("HOME_REACHED") : TEXT("SAFE_REACHED"),
                *GetName(),
                DistanceFromHome,
                bReachedTarget ? TEXT("true") : TEXT("false"));
            ScheduleNextMove();
        }
        return;
    }

    AAIController* AIController = Cast<AAIController>(GetController());
    if (!AIController)
    {
        GetWorldTimerManager().ClearTimer(PollTimer);
        bMoveIssued = false;
        ScheduleNextMove();
        return;
    }

    const bool bMovementStopped = AIController->GetMoveStatus() == EPathFollowingStatus::Idle;
    if (bReachedTarget || bMovementStopped)
    {
        GetWorldTimerManager().ClearTimer(PollTimer);
        bMoveIssued = false;
        UE_LOG(
            LogTemp,
            Display,
            TEXT("[OutantPatrol] %s name=%s distance_from_home=%.1f reached=%s"),
            bReturningHome ? TEXT("HOME_REACHED") : TEXT("NAV_REACHED"),
            *GetName(),
            DistanceFromHome,
            bReachedTarget ? TEXT("true") : TEXT("false"));
        ScheduleNextMove();
    }
}

bool AOutantPatrolDummy::FindSafeLocalTarget(FVector& OutTarget) const
{
    if (!GetWorld())
    {
        return false;
    }

    FCollisionQueryParams QueryParams(SCENE_QUERY_STAT(OutantPatrolGroundCheck), false, this);
    FCollisionObjectQueryParams WorldStaticObjects;
    WorldStaticObjects.AddObjectTypesToQuery(ECC_WorldStatic);
    const float CapsuleHalfHeight = GetCapsuleComponent()->GetScaledCapsuleHalfHeight();
    const float CapsuleRadius = GetCapsuleComponent()->GetScaledCapsuleRadius();
    const FCollisionShape RouteCapsule = FCollisionShape::MakeCapsule(
        CapsuleRadius - 2.0f,
        CapsuleHalfHeight * 0.65f);
    const FCollisionShape DestinationCapsule = FCollisionShape::MakeCapsule(
        CapsuleRadius - 2.0f,
        CapsuleHalfHeight - 3.0f);
    int32 GroundMissCount = 0;
    int32 SlopeRejectCount = 0;
    int32 RouteBlockCount = 0;
    int32 DestinationBlockCount = 0;

    for (int32 Attempt = 0; Attempt < 64; ++Attempt)
    {
        const float Angle = FMath::FRandRange(0.0f, 2.0f * PI);
        const float Distance = FMath::FRandRange(PatrolRadius * 0.25f, PatrolRadius * 0.75f);
        const FVector FlatOffset(FMath::Cos(Angle) * Distance, FMath::Sin(Angle) * Distance, 0.0f);
        FVector Candidate = HomeLocation + FlatOffset;
        FVector PreviousGroundedPoint = HomeLocation;
        bool bRouteSafe = true;

        for (int32 Sample = 1; Sample <= 4; ++Sample)
        {
            const float Alpha = static_cast<float>(Sample) / 4.0f;
            FVector ProbeCenter = HomeLocation + FlatOffset * Alpha;
            FHitResult GroundHit;
            const FVector TraceStart = ProbeCenter + FVector(0.0f, 0.0f, 180.0f);
            const FVector TraceEnd = ProbeCenter - FVector(0.0f, 0.0f, 260.0f);
            if (!GetWorld()->LineTraceSingleByObjectType(
                    GroundHit,
                    TraceStart,
                    TraceEnd,
                    WorldStaticObjects,
                    QueryParams))
            {
                ++GroundMissCount;
                bRouteSafe = false;
                break;
            }

            if (GroundHit.ImpactNormal.Z < 0.78f)
            {
                ++SlopeRejectCount;
                bRouteSafe = false;
                break;
            }

            const float GroundedZ = GroundHit.ImpactPoint.Z + CapsuleHalfHeight;
            if (Sample == 4)
            {
                Candidate.Z = GroundedZ;
            }


            const FVector GroundedPoint(ProbeCenter.X, ProbeCenter.Y, GroundedZ);
            FHitResult RouteHit;
            if (GetWorld()->SweepSingleByObjectType(
                    RouteHit,
                    PreviousGroundedPoint,
                    GroundedPoint,
                    FQuat::Identity,
                    WorldStaticObjects,
                    RouteCapsule,
                    QueryParams))
            {
                ++RouteBlockCount;
                bRouteSafe = false;
                break;
            }
            PreviousGroundedPoint = GroundedPoint;
        }

        if (!bRouteSafe)
        {
            continue;
        }

        if (!GetWorld()->OverlapAnyTestByObjectType(
                Candidate,
                FQuat::Identity,
                WorldStaticObjects,
                DestinationCapsule,
                QueryParams))
        {
            OutTarget = Candidate;
            return true;
        }
        ++DestinationBlockCount;
    }

    UE_LOG(
        LogTemp,
        Warning,
        TEXT("[OutantPatrol] TARGET_DIAGNOSTIC name=%s ground=%d slope=%d route=%d destination=%d"),
        *GetName(),
        GroundMissCount,
        SlopeRejectCount,
        RouteBlockCount,
        DestinationBlockCount);

    return false;
}

void AOutantPatrolDummy::ScheduleNextMove()
{
    if (!bPatrolEnabled)
    {
        return;
    }

    if (bReturningHome)
    {
        GetWorldTimerManager().SetTimer(WaitTimer, this, &AOutantPatrolDummy::StartPatrol, WaitTime, false);
    }
    else
    {
        GetWorldTimerManager().SetTimer(WaitTimer, this, &AOutantPatrolDummy::ReturnHome, WaitTime, false);
    }
}
