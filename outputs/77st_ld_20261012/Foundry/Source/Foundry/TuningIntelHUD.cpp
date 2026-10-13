#include "TuningHUD.h"
#include "TuningRunDirector.h"
#include "Engine/Canvas.h"
#include "Engine/StaticMeshActor.h"
#include "Engine/TextureRenderTarget2D.h"
#include "Engine/SceneCapture2D.h"
#include "Components/StaticMeshComponent.h"
#include "Components/SceneCaptureComponent2D.h"
#include "TimerManager.h"
#include "GameFramework/PlayerController.h"

void ATuningHUD::CreateEngineCards()
{
    UStaticMesh* Mesh=LoadObject<UStaticMesh>(nullptr,TEXT("/Game/TuningShop/Meshes/SM_EnginePallet.SM_EnginePallet"));
    if (!Mesh) return;
    for(int32 I=0;I<2;++I)
    {
        const FVector Center(-20000-I*3000,-20000,1000);
        AStaticMeshActor* Model=GetWorld()->SpawnActor<AStaticMeshActor>(Center,FRotator::ZeroRotator);
        Model->GetStaticMeshComponent()->SetMobility(EComponentMobility::Movable);
        Model->GetStaticMeshComponent()->SetStaticMesh(Mesh);
        Model->SetActorEnableCollision(false);
        Model->GetStaticMeshComponent()->SetCanEverAffectNavigation(false);
        UTextureRenderTarget2D* RT=NewObject<UTextureRenderTarget2D>(this);
        RT->ClearColor=FLinearColor(.045,.065,.08); RT->InitAutoFormat(512,512);
        EngineCards.Add(RT);
        const FVector Aim=Center+FVector(0,0,65);
        const FVector Pos=Aim+(I==0?FVector(250,-280,230):FVector(-250,280,230));
        ASceneCapture2D* Capture=GetWorld()->SpawnActor<ASceneCapture2D>(Pos,(Aim-Pos).Rotation());
        auto* C=Capture->GetCaptureComponent2D();
        C->TextureTarget=RT; C->CaptureSource=ESceneCaptureSource::SCS_FinalColorLDR;
        C->PrimitiveRenderMode=ESceneCapturePrimitiveRenderMode::PRM_UseShowOnlyList;
        C->ShowOnlyActorComponents(Model); C->FOVAngle=40;
        C->PostProcessSettings.bOverride_AutoExposureMethod=true;
        C->PostProcessSettings.AutoExposureMethod=EAutoExposureMethod::AEM_Manual;
        C->PostProcessSettings.bOverride_AutoExposureBias=true;
        C->PostProcessSettings.AutoExposureBias=8;
        C->bCaptureEveryFrame=false; C->bCaptureOnMovement=false;
        FTimerHandle H;
        GetWorldTimerManager().SetTimer(H,[C](){C->CaptureScene();},1.0f,false);
    }
}

void ATuningHUD::DrawIntelHUD()
{
    if (EngineCards.IsEmpty()) CreateEngineCards();
    const FLinearColor White(.94,.96,.98), Gold(1,.72,.2), Green(.4,1,.55);
    const float U=FMath::Clamp(Canvas->SizeX/1280.0f,.80f,1.0f);
    auto Text=[&](const FString& Value,float X,float Y,float Scale,const FLinearColor& Color)
    { DrawText(Value,Color,X,Y,GuideFont,Scale*U); };
    if (Director->IsDoorCinematic())
    {
        DrawRect(FLinearColor(0,0,0,.85),0,0,Canvas->SizeX,48*U);
        Text(TEXT("엔진 정보 완성 · 보스룸 개방"),Canvas->SizeX*.30f,12*U,1.0f,Gold);
        DrawRect(FLinearColor(0,0,0,.85),0,Canvas->SizeY-44*U,Canvas->SizeX,44*U);
        Text(TEXT("연출 종료 후 직접 진입 · 재정비 구역을 먼저 이용해도 됩니다"),20*U,Canvas->SizeY-33*U,.8f,White);
        return;
    }
    const float Pad=12*U, StatusW=320*U, TopH=126*U;
    DrawRect(FLinearColor(.025,.045,.065,.72),Pad,Pad,StatusW,TopH);
    Text(FString::Printf(TEXT("제로 개조소 · %s"),*Director->GetCurrentArea()),24*U,20*U,.90f,Gold);
    Text(FString::Printf(TEXT("체력 %.0f / 100   공격력 %d"),Director->GetHealth(),Director->HasSupport()?2:1),24*U,45*U,.82f,White);
    Text(FString::Printf(TEXT("정보 %d / 2   %s"),Director->GetMotifCount(),Director->IsBossUnlocked()?TEXT("보스룸 개방"):TEXT("보스룸 잠김")),24*U,68*U,.82f,Gold);
    Text(FString::Printf(TEXT("진입 %.1f초 / 전투 %.1f초"),Director->HasEnteredFinal()?Director->GetBossEntrySeconds():Director->GetRunSeconds(),Director->GetBossFightSeconds()),24*U,91*U,.75f,White);
    Text(TEXT("클릭 이동 · F 공격 · E 상호작용"),24*U,114*U,.67f,White);
    const float CardW=110*U, CardGap=8*U;
    const float CardLeft=Canvas->SizeX-Pad-2*CardW-CardGap;
    for(int32 I=0;I<2;++I)
    {
        const float X=CardLeft+I*(CardW+CardGap);
        DrawRect(FLinearColor(.04,.07,.09,.72),X,Pad,CardW,TopH);
        if(Director->HasIntel(I) && EngineCards.IsValidIndex(I))
            DrawTexture(EngineCards[I],X+5*U,Pad+5*U,100*U,91*U,0,0,1,1,FLinearColor::White,BLEND_Opaque);
        else Text(TEXT("미획득"),X+30*U,Pad+39*U,.75f,FLinearColor(.6,.65,.7));
        Text(FString::Printf(TEXT("정보 %d · %s"),I+1,I==0?TEXT("전면"):TEXT("후면")),X+9*U,Pad+102*U,.68f,Director->HasIntel(I)?Gold:White);
    }
    // Only mark visible objectives; an off-screen target must not draw across the map or HUD.
    if (AActor* Target=Director->GetIntelTarget(); Target && PlayerOwner)
    {
        FVector2D P;
        if(PlayerOwner->ProjectWorldLocationToScreen(Target->GetActorLocation()+FVector(0,0,110),P)
           && P.X>80*U && P.X<Canvas->SizeX-80*U && P.Y>TopH+35*U && P.Y<Canvas->SizeY-90*U)
        {
            DrawRect(FLinearColor(.025,.045,.065,.8),P.X-55*U,P.Y-35*U,110*U,27*U);
            Text(TEXT("정보 획득 [E]"),P.X-47*U,P.Y-31*U,.68f,Gold);
        }
    }
    const FString Prompt=Director->GetPrompt();
    float TW=0,TH=0;
    GetTextSize(Prompt,TW,TH,GuideFont,.8f*U);
    const float BottomW=FMath::Min(Canvas->SizeX-2*Pad,TW+28*U);
    const float BottomX=(Canvas->SizeX-BottomW)*.5f;
    DrawRect(FLinearColor(.025,.045,.065,.78),BottomX,Canvas->SizeY-48*U,BottomW,36*U);
    const float Fit=FMath::Min(.8f,(BottomW-24*U)/FMath::Max(TW,1.0f)*.8f);
    Text(Prompt,BottomX+12*U,Canvas->SizeY-40*U,Fit,Director->HasSupport()?Green:White);
}
