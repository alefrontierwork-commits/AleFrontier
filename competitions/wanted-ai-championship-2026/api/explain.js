// Vercel serverless function: the only AI call in this project.
// Accepts only the aggregate agent_input contract (never raw CSV rows) and
// returns a short risk explanation. Free-tier Gemini only — see DEPLOYMENT.md
// for why no billing account may ever be attached to this project's key.

const { validateAgentInput, validateExplanationText, MAX_EXPLANATION_LENGTH } = require("./_validate");

const MODEL = "gemini-2.0-flash";
const MAX_OUTPUT_TOKENS = 220;

function buildPrompt(agentInput) {
  const { diagnostic, purpose, columns, instruction } = agentInput;
  return [
    "You are explaining order-import data risk to a small-business operator.",
    `Declared intended use: ${purpose}. Columns: ${columns.join(", ")}.`,
    `Aggregate diagnostic (no source rows were sent): ${JSON.stringify(diagnostic)}.`,
    instruction,
    "Write at most 120 words. Reference only the numbers and flags given above.",
    "Do not invent specific order values, dates, or IDs. Do not ask for the raw CSV.",
  ].join("\n");
}

module.exports = async function handler(request, response) {
  if (request.method !== "POST") {
    response.status(405).json({ error: "POST only" });
    return;
  }

  const apiKey = process.env.GEMINI_API_KEY;
  if (!apiKey) {
    response.status(503).json({ error: "AI adapter is not configured yet" });
    return;
  }

  let agentInput;
  try {
    agentInput = validateAgentInput(request.body);
  } catch (error) {
    response.status(400).json({ error: error.message });
    return;
  }

  try {
    const upstream = await fetch(
      `https://generativelanguage.googleapis.com/v1beta/models/${MODEL}:generateContent?key=${apiKey}`,
      {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({
          contents: [{ parts: [{ text: buildPrompt(agentInput) }] }],
          generationConfig: { maxOutputTokens: MAX_OUTPUT_TOKENS, temperature: 0.2 },
        }),
      },
    );
    const rawBody = await upstream.text();
    if (!upstream.ok) {
      response.status(502).json({ error: "AI provider request failed", upstream_status: upstream.status, upstream_body: rawBody.slice(0, 500) });
      return;
    }
    const payload = JSON.parse(rawBody);
    const text = payload?.candidates?.[0]?.content?.parts?.[0]?.text;
    const explanation = validateExplanationText(text);
    response.status(200).json({ schema_version: 1, explanation });
  } catch (error) {
    response.status(502).json({ error: "AI provider response was invalid", detail: error.message });
  }
};

module.exports.MAX_EXPLANATION_LENGTH = MAX_EXPLANATION_LENGTH;
