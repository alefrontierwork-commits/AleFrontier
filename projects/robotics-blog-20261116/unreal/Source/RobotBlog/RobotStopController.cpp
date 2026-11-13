#include "RobotStopController.h"
#include "Blueprint/UserWidget.h"

void ARobotStopController::TriggerEmergencyStop()
{
    bEmergencyStopped = true;
    if (!StopWidget && StopWidgetClass)
        StopWidget = CreateWidget<UUserWidget>(this, StopWidgetClass);
    if (StopWidget && !StopWidget->IsInViewport()) StopWidget->AddToViewport();
}

bool ARobotStopController::TryResetEmergencyStop(float ObstacleDistanceCm, float StopDistanceCm)
{
    if (!FMath::IsFinite(ObstacleDistanceCm) || !FMath::IsFinite(StopDistanceCm)
        || StopDistanceCm <= 0 || ObstacleDistanceCm < StopDistanceCm) return false;
    bEmergencyStopped = false;
    if (StopWidget) StopWidget->RemoveFromParent();
    return true;
}
