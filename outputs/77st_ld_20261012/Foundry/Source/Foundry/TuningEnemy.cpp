#include "TuningEnemy.h"

#include "TuningRunDirector.h"
#include "Components/SphereComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "Materials/MaterialInterface.h"
#include "GameFramework/Pawn.h"
#include "Kismet/GameplayStatics.h"
#include "UObject/ConstructorHelpers.h"

ATuningEnemy::ATuningEnemy()
{
    PrimaryActorTick.bCanEverTick = true;
    Collision = CreateDefaultSubobject<USphereComponent>(TEXT("Collision"));
    Collision->InitSphereRadius(48.0f);
    Collision->SetCollisionProfileName(TEXT("Pawn"));
    RootComponent = Collision;

    Body = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Body"));
    Body->SetupAttachment(Collision);
    Body->SetRelativeLocation(FVector(0, 0, -90));
    Body->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    static ConstructorHelpers::FObjectFinder<UStaticMesh> RobotMesh(
        TEXT("/Game/TuningShop/Meshes/SM_RogueMechanic.SM_RogueMechanic"));
    if (RobotMesh.Succeeded())
    {
        Body->SetStaticMesh(RobotMesh.Object);
        const TCHAR* SlotNames[] = {TEXT("BodyRed"), TEXT("DarkMetal"), TEXT("Screen"),
                                    TEXT("Orange"), TEXT("Metal"), TEXT("Rubber")};
        for (int32 Index = 0; Index < UE_ARRAY_COUNT(SlotNames); ++Index)
        {
            const FString Path = FString::Printf(TEXT("/Game/TuningShop/Materials/M_%s.M_%s"),
                                                 SlotNames[Index], SlotNames[Index]);
            if (UMaterialInterface* Material = LoadObject<UMaterialInterface>(nullptr, *Path))
            {
                Body->SetMaterial(Index, Material);
            }
        }
    }
}

void ATuningEnemy::Configure(ATuningRunDirector* InDirector, FName InRoom, int32 InHealth, float InDamage)
{
    Director = InDirector;
    Room = InRoom;
    Health = InHealth;
    Damage = InDamage;
}

void ATuningEnemy::AddEscalation()
{
    if (IsAlive() && Room != TEXT("Final"))
    {
        ++Health;
        Damage += 2.0f;
    }
}

void ATuningEnemy::TakePlayerHit()
{
    if (!IsAlive())
    {
        return;
    }
    --Health;
    if (Health <= 0)
    {
        if (Director.IsValid())
        {
            Director->OnEnemyDefeated(Room);
        }
        Destroy();
    }
}

void ATuningEnemy::Tick(float DeltaSeconds)
{
    Super::Tick(DeltaSeconds);
    if (!IsAlive() || !Director.IsValid() || !Director->CanEnemiesAct())
    {
        return;
    }

    APawn* Player = UGameplayStatics::GetPlayerPawn(this, 0);
    if (!Player)
    {
        return;
    }
    const FVector Delta = Player->GetActorLocation() - GetActorLocation();
    const float Distance = FVector::Dist2D(Player->GetActorLocation(), GetActorLocation());
    if (Distance > 650.0f)
    {
        return;
    }

    AttackTimer = FMath::Max(0.0f, AttackTimer - DeltaSeconds);
    if (Distance > 145.0f)
    {
        const FVector Direction = FVector(Delta.X, Delta.Y, 0).GetSafeNormal();
        AddActorWorldOffset(Direction * 125.0f * DeltaSeconds, true);
        SetActorRotation(Direction.Rotation());
    }
    else if (AttackTimer <= 0.0f)
    {
        Director->ApplyPlayerDamage(Damage);
        AttackTimer = 1.6f;
    }
}
