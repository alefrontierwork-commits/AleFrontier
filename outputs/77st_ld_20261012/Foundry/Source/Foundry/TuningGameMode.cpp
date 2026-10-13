#include "TuningGameMode.h"

#include "TuningHUD.h"
#include "TuningRunDirector.h"
#include "TuningPlayerController.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "UObject/ConstructorHelpers.h"

ATuningGameMode::ATuningGameMode()
{
    HUDClass = ATuningHUD::StaticClass();
    static ConstructorHelpers::FClassFinder<APawn> PawnBlueprint(
        TEXT("/Game/TopDown/Blueprints/BP_TopDownCharacter"));
    if (PawnBlueprint.Succeeded())
    {
        DefaultPawnClass = PawnBlueprint.Class;
    }
    PlayerControllerClass = ATuningPlayerController::StaticClass();
}

void ATuningGameMode::BeginPlay()
{
    Super::BeginPlay();
    GetWorld()->SpawnActor<ATuningRunDirector>(FVector::ZeroVector, FRotator::ZeroRotator);
}
