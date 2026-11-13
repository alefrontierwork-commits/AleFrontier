#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "BlogDoor.generated.h"

UCLASS()
class BLOGPROJECTS_API ABlogDoor : public AActor
{
    GENERATED_BODY()

public:
    ABlogDoor();
    UFUNCTION(BlueprintCallable, Category = "Door")
    bool TryOpen(bool bHasKey);
    UFUNCTION(BlueprintPure, Category = "Door")
    bool IsOpen() const { return bOpen; }

private:
    UPROPERTY(VisibleAnywhere, Category = "Door")
    bool bOpen = false;
};
