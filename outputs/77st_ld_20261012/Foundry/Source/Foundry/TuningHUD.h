#pragma once

#include "CoreMinimal.h"
#include "GameFramework/HUD.h"
#include "TuningHUD.generated.h"

class ATuningRunDirector;

UCLASS()
class FOUNDRY_API ATuningHUD : public AHUD
{
    GENERATED_BODY()

public:
    virtual void DrawHUD() override;

private:
    UPROPERTY(Transient)
    TObjectPtr<UFont> GuideFont;
    TWeakObjectPtr<ATuningRunDirector> Director;
    double ClearStartedAt = -1.0;
    void DrawClearScreen();
    void DrawGuideMarker(AActor* Target, const FString& Label, bool bActive);
    void DrawSymbol(int32 Index, float X, float Y);
    void DrawIntelHUD();
    void CreateEngineCards();
    UPROPERTY(Transient)
    TArray<TObjectPtr<class UTextureRenderTarget2D>> EngineCards;
};
