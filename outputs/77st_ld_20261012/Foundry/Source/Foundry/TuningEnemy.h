#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "TuningEnemy.generated.h"

class USphereComponent;
class UStaticMeshComponent;
class ATuningRunDirector;

UCLASS()
class FOUNDRY_API ATuningEnemy : public AActor
{
    GENERATED_BODY()

public:
    ATuningEnemy();
    virtual void Tick(float DeltaSeconds) override;

    void Configure(ATuningRunDirector* InDirector, FName InRoom, int32 InHealth, float InDamage);
    void AddEscalation();
    void TakePlayerHit();
    bool IsAlive() const { return Health > 0; }
    int32 GetHitPoints() const { return Health; }
    FName GetRoom() const { return Room; }

private:
    UPROPERTY(VisibleAnywhere)
    TObjectPtr<USphereComponent> Collision;

    UPROPERTY(VisibleAnywhere)
    TObjectPtr<UStaticMeshComponent> Body;

    TWeakObjectPtr<ATuningRunDirector> Director;
    FName Room;
    int32 Health = 2;
    float Damage = 8.0f;
    float AttackTimer = 0.0f;
};
