#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "TuningPlayerController.generated.h"

class ATuningRunDirector;

UCLASS()
class FOUNDRY_API ATuningPlayerController : public APlayerController
{
    GENERATED_BODY()

public:
    ATuningPlayerController();
    virtual void BeginPlay() override;

protected:
    virtual void SetupInputComponent() override;

private:
    TWeakObjectPtr<ATuningRunDirector> Director;
    FVector MoveSmokeStart = FVector::ZeroVector;
    int32 GateSmokeIndex = 0;
    TArray<FVector> LayoutRoute;
    int32 LayoutStep = 0;
    float LayoutDeadline = 0;
    void StartLayoutSmoke();
    void CheckLayoutSmoke();

    ATuningRunDirector* GetDirector();
    void MoveToCursor();
    void MoveToLocation(const FVector& Destination);
    void StartMoveSmokeTest();
    void CheckMoveSmokeTest();
    void StartGateMoveSmokeTest();
    void UnlockGateMoveSmokeTest();
    void CheckGateMoveSmokeTest();
    void Attack();
    void Interact();
    void Rest();
};
