#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "OutantPatrolDummy.generated.h"

class UStaticMeshComponent;

UCLASS(Blueprintable)
class OUTANTLEVELDEMO_API AOutantPatrolDummy : public ACharacter
{
    GENERATED_BODY()

public:
    AOutantPatrolDummy();

    virtual void Tick(float DeltaSeconds) override;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Display")
    TObjectPtr<UStaticMeshComponent> MarkerMesh;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Patrol", meta = (ClampMin = "50.0", ClampMax = "250.0"))
    float PatrolRadius = 100.0f;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Patrol", meta = (ClampMin = "0.5", ClampMax = "10.0"))
    float WaitTime = 2.0f;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Patrol", meta = (ClampMin = "30.0", ClampMax = "300.0"))
    float MoveSpeed = 90.0f;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Patrol")
    bool bPatrolEnabled = true;

    UPROPERTY(VisibleInstanceOnly, BlueprintReadOnly, Category = "Patrol")
    FVector HomeLocation = FVector::ZeroVector;

protected:
    virtual void BeginPlay() override;

private:
    FTimerHandle PollTimer;
    FTimerHandle WaitTimer;
    FVector CurrentTarget = FVector::ZeroVector;
    bool bReturningHome = false;
    bool bMoveIssued = false;
    bool bSafeLocalMovement = false;
    float SafeMoveElapsed = 0.0f;

    void StartPatrol();
    void ReturnHome();
    void IssueMove(const FVector& Destination);
    void IssueSafeLocalMove(const FVector& Destination);
    void PollMovement();
    void ScheduleNextMove();
    bool FindSafeLocalTarget(FVector& OutTarget) const;
};
