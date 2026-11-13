#pragma once

#include "CoreMinimal.h"
#include "GameFramework/PlayerController.h"
#include "BlogPauseController.generated.h"

class UUserWidget;

UCLASS()
class BLOGPROJECTS_API ABlogPauseController : public APlayerController
{
    GENERATED_BODY()

public:
    UFUNCTION(BlueprintCallable, Category = "Pause")
    void SetBlogPaused(bool bPaused);

protected:
    UPROPERTY(EditDefaultsOnly, Category = "Pause")
    TSubclassOf<UUserWidget> PauseWidgetClass;

private:
    UPROPERTY()
    TObjectPtr<UUserWidget> PauseWidget;
};
