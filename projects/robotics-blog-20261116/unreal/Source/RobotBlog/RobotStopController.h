#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "RobotStopController.generated.h"

class UUserWidget;

UCLASS()
class ROBOTBLOG_API ARobotStopController : public APlayerController
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintCallable, Category = "Robot")
    void TriggerEmergencyStop();

    UFUNCTION(BlueprintCallable, Category = "Robot")
    bool TryResetEmergencyStop(float ObstacleDistanceCm, float StopDistanceCm);

    UFUNCTION(BlueprintPure, Category = "Robot")
    bool IsEmergencyStopped() const { return bEmergencyStopped; }

protected:
    UPROPERTY(EditDefaultsOnly, Category = "Robot")
    TSubclassOf<UUserWidget> StopWidgetClass;

private:
    UPROPERTY(VisibleAnywhere, Category = "Robot")
    bool bEmergencyStopped = false;

    UPROPERTY()
    TObjectPtr<UUserWidget> StopWidget;
};
