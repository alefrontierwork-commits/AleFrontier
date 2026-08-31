---
name: career-toolchain
description: Route Ahn Seongchan's job-search, resume, portfolio, and career-history requests across the installed career skills without duplicating facts or mixing ATS and designed outputs.
---

# Career Toolchain

Use this skill to choose the smallest set of career-document skills for Ahn
Seongchan. It coordinates work; it does not replace the specialist skills.

## Source of truth

`career-brand-docs` owns professional identity, proof pillars, factual claims,
and career-history narrative. Do that work first whenever the request creates
or substantially changes a resume, portfolio, or career-history document.

Keep one canonical fact record. A target-role version may reorder, shorten, or
rephrase verified facts, but must not add unsupported scope, metrics, or
outcomes.

## Routing

- A JD, application decision, job search, or behavioral interview request:
  use `offer-toolkit`. For a resume or portfolio result, preserve the source of
  truth from `career-brand-docs`.
- An ATS portal submission resume: use `career-brand-docs` for content, then
  `vibe-resume-bridge` for an ATS-safe, single-column HTML/PDF version. Do not use
  sidebars, visual grids, avatars, QR codes, or decorative templates unless
  the user explicitly says ATS parsing is not required.
- A portfolio, direct-share resume, or recruiter-facing visual document: use
  `career-brand-docs` for story and proof, then `kami` only if its visual
  system fits the chosen audience tone. New or substantially rewritten
  portfolios and career-history documents use Canva under the design-tool
  policy in `career-brand-docs`; no Figma composition is required.
- A data or engineering role: run the relevant installed career-doc skill as a
  final evidence-and-claim review. A creative-role resume should also preserve
  the ATS-versus-designed two-version strategy.

## Boundaries

- Do not use Figma or Notion to create or revise Seongchan's portfolios,
  career-history documents, or resumes. Do not block these tasks on either
  tool. This is a career-document preference, not a request to uninstall
  integrations or restrict unrelated work.
- Do not edit installed third-party skill files to enforce this routing; they
  may be replaced on update.
- `vibe-resume-bridge` uses the installed `vibe-resume` source, which is licensed
  CC BY-NC 4.0. Use it for
  Seongchan's personal, non-commercial job-search materials only; do not use
  it to create paid client deliverables or saleable templates.
- Do not invoke every skill for every request. Stop after the smallest route
  that produces the requested artifact.
