#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "TuningRunDirector.generated.h"

class AStaticMeshActor;
class ATuningEnemy;
class UBoxComponent;
class USceneComponent;

UCLASS()
class FOUNDRY_API ATuningRunDirector : public AActor
{
    GENERATED_BODY()

public:
    ATuningRunDirector();
    virtual void BeginPlay() override;
    virtual void Tick(float DeltaSeconds) override;
    void Attack();
    void Interact();
    void Rest();

    void OnEnemyDefeated(FName Room);
    void ApplyPlayerDamage(float Amount);
    bool CanEnemiesAct() const { return !bRunWon && !bRunLost && !bDoorCinematic; }
    bool IsIntelRun() const { return bIntelRun; }
    bool IsDoorCinematic() const { return bDoorCinematic; }
    bool HasIntel(int32 Index) const { return IntelCollected.IsValidIndex(Index) && IntelCollected[Index]; }
    bool HasSupport() const { return bSupportUsed; }
    bool IsBossUnlocked() const { return bBossUnlocked; }
    float GetRunSeconds() const { return IntelRunSeconds; }
    float GetBossEntrySeconds() const { return BossEntrySeconds; }
    float GetBossFightSeconds() const { return BossFightSeconds; }
    int32 GetRewardXP() const { return RewardXP; }
    int32 GetRewardCurrency() const { return RewardCurrency; }
    AActor* GetIntelTarget() const;

    bool HasMap() const { return bHasMap; }
    bool AreRoomsUnlocked() const { return bRoomsUnlocked; }
    AActor* GetMapGuideTarget() const { return MapTable.Get(); }
    AActor* GetUnlockGuideTarget() const { return UnlockConsole.Get(); }
    bool HasMotif(int32 Index) const;
    int32 GetMotifCount() const { return MotifCount; }
    int32 GetAliveCount(int32 Index) const;
    int32 GetFinalAliveCount() const { return FinalAlive; }
    bool HasEnteredFinal() const { return bFinalEntered; }
    bool HasWon() const { return bRunWon; }
    bool HasLost() const { return bRunLost; }
    float GetHealth() const { return Health; }
    float GetEnergy() const { return Energy; }
    FString GetMessage() const { return Message; }
    FString GetPrompt() const;
    FString GetCurrentArea() const;

private:
    bool bIntelRun = false;
    bool bDoorCinematic = false;
    bool bBossUnlocked = false;
    bool bSupportUsed = false;
    TArray<bool> IntelCollected;
    TArray<TWeakObjectPtr<AActor>> IntelPickups;
    TWeakObjectPtr<AActor> SupportStation;
    TWeakObjectPtr<AActor> BossDoor;
    TWeakObjectPtr<AActor> DoorCamera;
    TWeakObjectPtr<ATuningEnemy> BossEnemy;
    FVector DoorClosedLocation;
    float DoorElapsed = 0;
    float IntelRunSeconds = 0;
    float BossEntrySeconds = 0;
    float BossFightSeconds = 0;
    int32 RewardXP = 0;
    int32 RewardCurrency = 0;
    void BeginIntelRun();
    void TickIntelRun(float DeltaSeconds);
    void InteractIntel();
    void OpenBossDoor();
    void CompleteIntelRun();
    void RunIntelSmoke();
    void TickIntelNavigation(float Delta);
    int32 IntelNavStage = -1;
    float IntelNavElapsed = 0;
    bool bIntelNavMoving = false;
    FString IntelPrompt() const;
    UPROPERTY(VisibleAnywhere)
    TObjectPtr<USceneComponent> SceneRoot;

    UPROPERTY(VisibleAnywhere)
    TObjectPtr<UBoxComponent> GateBlocker;

    TArray<FName> RoomNames;
    TArray<FVector> RoomCenters;
    TArray<int32> AliveCounts;
    TArray<bool> Collected;
    TArray<TWeakObjectPtr<AActor>> MotifConsoles;
    TArray<TWeakObjectPtr<ATuningEnemy>> Enemies;
    TWeakObjectPtr<AActor> MapTable;
    TWeakObjectPtr<AActor> UnlockConsole;
    TArray<TWeakObjectPtr<AStaticMeshActor>> RoomGates;
    TWeakObjectPtr<AActor> ExitConsole;

    int32 FinalAlive = 0;
    int32 MotifCount = 0;
    bool bHasMap = false;
    bool bRoomsUnlocked = false;
    bool bFinalEntered = false;
    FVector FinalGatePosition = FVector(0, 4000, 100);
    FVector FinalArrival = FVector(0, 4750, 100);
    FVector FinalReturnGate = FVector(0, 4450, 100);
    bool bRunWon = false;
    bool bRunLost = false;
    float Health = 100.0f;
    float Energy = 100.0f;
    float AttackTimer = 0.0f;
    float MessageTimer = 0.0f;
    FString Message;

    void BuildActorsFromTags();
    void StartInputSmokeTest();
    void CheckAttackInputSmokeTest();
    void CheckInteractInputSmokeTest();
    TWeakObjectPtr<ATuningEnemy> InputSmokeTarget;
    int32 InputSmokeHealth = 0;
    void EnterFinalRoom();
    void SetMessage(const FString& Text, float Seconds = 3.0f);
    void RunSmokeTest();
    void PreviewRoom(int32 Index);
    void PreviewMap();
    void TickRecordedRun(float DeltaSeconds);
    int32 RoomAt(const FVector& Position) const;
    bool Near(const AActor* Target, float Range = 250.0f) const;
    bool bRecordRun = false;
    int32 RecordPhase = 0;
    int32 RecordRoomStep = 0;
    float RecordWait = 0.0f;
    float RecordElapsed = 0.0f;
};
