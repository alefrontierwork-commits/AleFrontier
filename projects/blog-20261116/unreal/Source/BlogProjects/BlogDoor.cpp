#include "BlogDoor.h"

ABlogDoor::ABlogDoor()
{
    PrimaryActorTick.bCanEverTick = false;
}

bool ABlogDoor::TryOpen(bool bHasKey)
{
    if (!bHasKey) return false;
    bOpen = true;
    return true;
}
