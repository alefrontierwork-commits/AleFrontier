import { createHandler } from '@/lib/ai-service';

export const runtime = 'nodejs';
export const maxDuration = 60;

export const POST = createHandler(() => {
  return {
    remoteAnalysisEnabled: process.env.EVIDENCEFIT_AI_ENABLED === 'true',
    apiKey: process.env.GEMINI_API_KEY,
    model: process.env.GEMINI_MODEL,
  };
});
