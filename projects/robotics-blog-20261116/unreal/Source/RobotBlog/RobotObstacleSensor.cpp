#include "RobotObstacleSensor.h"
#include "RobotStopController.h"
#include "Components/SceneComponent.h"
#include "Engine/World.h"

ARobotObstacleSensor::ARobotObstacleSensor()
{
    PrimaryActorTick.bCanEverTick = true;
    SceneRoot = CreateDefaultSubobject<USceneComponent>(TEXT("SceneRoot"));
    RootComponent = SceneRoot;
}

void ARobotObstacleSensor::Tick(float DeltaSeconds)
{
    Super::Tick(DeltaSeconds);
    UWorld* World = GetWorld();
    if (!World) return;
    const FVector Start = GetActorLocation();
    const FVector End = Start + GetActorForwardVector() * MaxRangeCm;
    FHitResult Hit;
    FCollisionQueryParams Params;
    Params.AddIgnoredActor(this);
    const bool bHit = World->LineTraceSingleByChannel(Hit, Start, End, ECC_Visibility, Params);
    LastDistanceCm = bHit ? Hit.Distance : MaxRangeCm;
    bObstacleTooClose = bHit && LastDistanceCm < StopDistanceCm;
    if (bObstacleTooClose)
    {
        if (ARobotStopController* Controller = Cast<ARobotStopController>(World->GetFirstPlayerController()))
            Controller->TriggerEmergencyStop();
    }
}
