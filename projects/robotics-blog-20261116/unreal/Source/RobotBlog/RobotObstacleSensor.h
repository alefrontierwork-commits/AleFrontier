#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "RobotObstacleSensor.generated.h"

class USceneComponent;

UCLASS()
class ROBOTBLOG_API ARobotObstacleSensor : public AActor
{
    GENERATED_BODY()

public:
    ARobotObstacleSensor();
    virtual void Tick(float DeltaSeconds) override;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Robot")
    TObjectPtr<USceneComponent> SceneRoot;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Robot", meta = (ClampMin = "1.0"))
    float MaxRangeCm = 500.f;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Robot", meta = (ClampMin = "1.0"))
    float StopDistanceCm = 40.f;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Robot")
    float LastDistanceCm = 500.f;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Robot")
    bool bObstacleTooClose = false;
};
