#include "TuningHUD.h"

#include "TuningRunDirector.h"
#include "Engine/Canvas.h"
#include "Engine/Engine.h"
#include "EngineUtils.h"
#include "Engine/Font.h"
#include "Misc/Paths.h"
#include "GameFramework/PlayerController.h"

void ATuningHUD::DrawClearScreen()
{
    const double Now = GetWorld()->GetRealTimeSeconds();
    if (ClearStartedAt < 0.0)
        ClearStartedAt = Now;
    const float Elapsed = static_cast<float>(Now - ClearStartedAt);
    const float Fade = FMath::SmoothStep(0.0f, 1.5f, Elapsed);
    DrawRect(FLinearColor(0, 0, 0, Fade), 0, 0, Canvas->SizeX, Canvas->SizeY);
    const float TextAlpha = FMath::SmoothStep(0.6f, 1.5f, Elapsed);
    const float Scale = FMath::Clamp(Canvas->SizeY / 220.0f, 1.5f, 5.0f);
    float Width = 0, Height = 0;
    GetTextSize(TEXT("Clear"), Width, Height, GuideFont, Scale);
    DrawText(TEXT("Clear"), FLinearColor(1, 1, 1, TextAlpha),
             (Canvas->SizeX - Width) / 2, (Canvas->SizeY - Height) / 2,
             GuideFont, Scale);
    if (Director.IsValid() && Director->IsIntelRun())
    {
        const FString Reward=FString::Printf(TEXT("경험치 %d  |  재화 %d"),Director->GetRewardXP(),Director->GetRewardCurrency());
        GetTextSize(Reward,Width,Height,GuideFont,1.0f);
        DrawText(Reward,FLinearColor(1,.75,.3,TextAlpha),(Canvas->SizeX-Width)/2,Canvas->SizeY/2+65,GuideFont,1.0f);
        const FString Time=FString::Printf(TEXT("보스 진입 %.1f초  /  보스 처치 %.1f초"),Director->GetBossEntrySeconds(),Director->GetBossFightSeconds());
        GetTextSize(Time,Width,Height,GuideFont,.9f);
        DrawText(Time,FLinearColor(1,1,1,TextAlpha),(Canvas->SizeX-Width)/2,Canvas->SizeY/2+100,GuideFont,.9f);
    }
}

void ATuningHUD::DrawGuideMarker(AActor* Target, const FString& Label, bool bActive)
{
    if (!Target || !PlayerOwner) return;
    FVector2D Anchor;
    if (!PlayerOwner->ProjectWorldLocationToScreen(Target->GetActorLocation() + FVector(0, 0, 110), Anchor)) return;
    const FLinearColor Color = bActive ? FLinearColor(1.0f, .76f, .18f) : FLinearColor(.65f, .75f, .8f);
    float TextWidth, TextHeight;
    GetTextSize(Label, TextWidth, TextHeight, GuideFont, 1.0f);
    const float Width = TextWidth + 28;
    const float ReservedRight = Director.IsValid() && Director->HasMap() ? 285.0f : 16.0f;
    const float X = FMath::Clamp(Anchor.X - Width / 2, 16.0f,
                               FMath::Max(16.0f, Canvas->SizeX - Width - ReservedRight));
    const float Y = FMath::Clamp(Anchor.Y - 95, 210.0f, FMath::Max(210.0f, Canvas->SizeY - 165.0f));
    DrawLine(X + Width / 2, Y + 38, Anchor.X, Anchor.Y, Color, 2);
    DrawRect(FLinearColor(.015f, .025f, .035f, .94f), X, Y, Width, 38);
    DrawRect(Color, X, Y, bActive ? Width : 4, 3);
    DrawText(Label, Color, X + 14, Y + 8, GuideFont, 1.0f);
    DrawLine(Anchor.X - 10, Anchor.Y - 10, Anchor.X, Anchor.Y, Color, 3);
    DrawLine(Anchor.X + 10, Anchor.Y - 10, Anchor.X, Anchor.Y, Color, 3);
}

void ATuningHUD::DrawSymbol(int32 Index, float X, float Y)
{
    const FLinearColor Ink(0.11f, 0.16f, 0.18f, 1.0f);
    const float T = 4.0f;
    if (Index == 0) // Intake: triangular intake duct
    {
        DrawLine(X, Y - 20, X - 25, Y + 22, Ink, T);
        DrawLine(X - 25, Y + 22, X + 25, Y + 22, Ink, T);
        DrawLine(X + 25, Y + 22, X, Y - 20, Ink, T);
        DrawLine(X - 11, Y + 7, X + 11, Y + 7, Ink, T);
    }
    else if (Index == 1) // Parts: four-point gear mark
    {
        DrawLine(X, Y - 25, X + 24, Y, Ink, T);
        DrawLine(X + 24, Y, X, Y + 25, Ink, T);
        DrawLine(X, Y + 25, X - 24, Y, Ink, T);
        DrawLine(X - 24, Y, X, Y - 25, Ink, T);
        DrawLine(X - 15, Y, X + 15, Y, Ink, T);
    }
    else if (Index == 2) // Workshop: crossed tuning lines
    {
        DrawLine(X - 25, Y - 20, X + 25, Y + 20, Ink, T);
        DrawLine(X + 25, Y - 20, X - 25, Y + 20, Ink, T);
        DrawLine(X - 26, Y - 25, X - 13, Y - 25, Ink, T);
        DrawLine(X + 13, Y + 25, X + 26, Y + 25, Ink, T);
    }
    else // Dyno: measured pulse
    {
        DrawLine(X - 27, Y + 13, X - 12, Y + 13, Ink, T);
        DrawLine(X - 12, Y + 13, X - 2, Y - 24, Ink, T);
        DrawLine(X - 2, Y - 24, X + 10, Y + 20, Ink, T);
        DrawLine(X + 10, Y + 20, X + 27, Y + 20, Ink, T);
    }
}

void ATuningHUD::DrawHUD()
{
    Super::DrawHUD();
    if (!Canvas || !GEngine)
    {
        return;
    }
    if (!Director.IsValid())
    {
        for (TActorIterator<ATuningRunDirector> It(GetWorld()); It; ++It)
        {
            Director = *It;
            break;
        }
    }
    if (!Director.IsValid())
    {
        return;
    }

    if (!GuideFont)
    {
        GuideFont = NewObject<UFont>(this);
        GuideFont->FontCacheType = EFontCacheType::Runtime;
        GuideFont->LegacyFontSize = 16;
        GuideFont->GetMutableInternalCompositeFont() = FCompositeFont(
            FName(TEXT("Korean")), FPaths::EngineContentDir() / TEXT("Slate/Fonts/DroidSansFallback.ttf"),
            EFontHinting::Default, EFontLoadingPolicy::LazyLoad);
    }
    UFont* Font = GuideFont;
    if (Director->HasWon())
    {
        DrawClearScreen();
        return;
    }
    ClearStartedAt = -1.0;
    if (Director->IsIntelRun()) { DrawIntelHUD(); return; }
    const FLinearColor White(0.95f, 0.96f, 0.92f, 1.0f);
    const FLinearColor Orange(0.95f, 0.52f, 0.13f, 1.0f);
    DrawRect(FLinearColor(0.035f, 0.06f, 0.08f, 0.86f), 20, 20, 430, 145);
    DrawText(TEXT("ZERO CHOP SHOP"), Orange, 35, 30, Font, 1.35f);
    DrawText(Director->GetCurrentArea(), White, 35, 58, Font, 1.05f);
    DrawText(FString::Printf(TEXT("HP  %.0f / 100     ENERGY  %.0f / 100"),
             Director->GetHealth(), Director->GetEnergy()), White, 35, 83, Font, 0.95f);
    DrawText(FString::Printf(TEXT("SYMBOLS  %d / 4"), Director->GetMotifCount()),
             Orange, 35, 107, Font, 1.0f);
    DrawText(Director->AreRoomsUnlocked() ? TEXT("작업실 4개 해금 완료") : TEXT("작업실 잠김 · 지도 획득 후 단말 작동"),
             Director->AreRoomsUnlocked() ? White : Orange, 35, 131, Font, 0.9f);

    if (!Director->AreRoomsUnlocked())
    {
        DrawRect(FLinearColor(.015f, .025f, .035f, .94f), 20, 173, 490, 35);
        DrawText(Director->HasMap() ? TEXT("1 지도 획득 완료  >  2 단말에서 방 해금  >  3 탐색")
                                  : TEXT("1 작업대에서 지도 획득  >  2 단말에서 방 해금  >  3 탐색"),
                 Orange, 32, 182, Font, .85f);
        if (!Director->HasMap())
            DrawGuideMarker(Director->GetMapGuideTarget(), TEXT("1. 빈 지도 작업대 · 가까이 이동 후 [E]"), true);
        DrawGuideMarker(Director->GetUnlockGuideTarget(), Director->HasMap()
            ? TEXT("2. 방 해금 단말 · 가까이 이동 후 [E]")
            : TEXT("2. 방 해금 단말 · 지도를 먼저 획득"), Director->HasMap());
    }

    if (Director->HasMap())
    {
        const float X = Canvas->SizeX - 265.0f;
        const float Y = 28.0f;
        DrawRect(FLinearColor(0.88f, 0.84f, 0.70f, 0.94f), X, Y, 235, 267);
        DrawRect(FLinearColor(0.17f, 0.20f, 0.19f, 1.0f), X + 7, Y + 7, 221, 2);
        DrawText(TEXT("TUNING MAP"), FLinearColor(0.12f, 0.16f, 0.17f),
                 X + 52, Y + 17, Font, 1.15f);
        const TCHAR* Names[] = {TEXT("INTAKE"), TEXT("PARTS"), TEXT("WORKSHOP"), TEXT("DYNO")};
        for (int32 Index = 0; Index < 4; ++Index)
        {
            if (!Director->HasMotif(Index))
            {
                continue;
            }
            const float CellX = X + (Index % 2 == 0 ? 62.0f : 170.0f);
            const float CellY = Y + (Index < 2 ? 95.0f : 198.0f);
            DrawSymbol(Index, CellX, CellY);
            DrawText(Names[Index], FLinearColor(0.12f, 0.16f, 0.17f),
                     CellX - 29, CellY + 34, Font, 0.75f);
        }
    }

    const float Bottom = Canvas->SizeY - 85.0f;
    DrawRect(FLinearColor(0.035f, 0.06f, 0.08f, 0.86f), 20, Bottom, Canvas->SizeX - 40, 62);
    DrawText(Director->GetPrompt(), White, 36, Bottom + 9, Font, 1.08f);
    if (!Director->GetMessage().IsEmpty())
    {
        DrawText(Director->GetMessage(), Orange, 36, Bottom + 34, Font, 1.0f);
    }
}
