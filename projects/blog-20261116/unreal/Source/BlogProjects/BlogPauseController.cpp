#include "BlogPauseController.h"
#include "Blueprint/UserWidget.h"
#include "Kismet/GameplayStatics.h"

void ABlogPauseController::SetBlogPaused(bool bPaused)
{
    UGameplayStatics::SetGamePaused(this, bPaused);
    if (bPaused)
    {
        if (!PauseWidget && PauseWidgetClass)
            PauseWidget = CreateWidget<UUserWidget>(this, PauseWidgetClass);
        if (PauseWidget && !PauseWidget->IsInViewport()) PauseWidget->AddToViewport();
        bShowMouseCursor = true;
        SetInputMode(FInputModeUIOnly());
    }
    else
    {
        if (PauseWidget) PauseWidget->RemoveFromParent();
        bShowMouseCursor = false;
        SetInputMode(FInputModeGameOnly());
    }
}
