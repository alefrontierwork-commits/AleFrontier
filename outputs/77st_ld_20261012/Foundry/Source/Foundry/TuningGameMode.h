#pragma once

#include "CoreMinimal.h"
#include "GameFramework/GameModeBase.h"
#include "TuningGameMode.generated.h"

UCLASS()
class FOUNDRY_API ATuningGameMode : public AGameModeBase
{
    GENERATED_BODY()

public:
    ATuningGameMode();
    virtual void BeginPlay() override;
};
