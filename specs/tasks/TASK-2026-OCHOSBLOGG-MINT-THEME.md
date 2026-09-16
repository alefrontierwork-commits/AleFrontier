# TASK-2026-OCHOSBLOGG-MINT-THEME: Blogger mint theme override

## Goal

Provide a paste-ready, mint-forward visual override for ochosblogg.blogspot.com that preserves the existing Blogger Essential widgets, posts, and advertising placements.

## Scope

- In scope: CSS-only visual redesign for the publicly observed Blogger Essential markup.
- Out of scope: Publishing to Blogger, editing posts, changing widgets, ad configuration, or replacing the XML template.

## Inputs and evidence

- Relevant source: public homepage HTML observed 2026-09-14.
- Required evidence: CSS syntax check; repository harness checks.

## Acceptance criteria

- [ ] Uses mint as the primary interactive color without orange accents.
- [ ] Styles the header, featured post, post cards, typography, and sidebar widgets.
- [ ] Leaves Blogger widget markup and ad slots intact.
- [ ] `scripts/harness_check.ps1` passes.
- [ ] `scripts/verify.ps1` passes.

## Risk and authority

- Risk level: LOW
- External action required: YES (Blogger publication requires human approval)
- Sensitive-data handling: None

## Forbidden

- Do not bypass tests or validation.
- Do not access credentials or SECRET data.
- Do not change unrelated behavior.

## Completion record

- Files changed: `outputs/ochosblogg-mint-theme/ochosblogg-mint-theme-v1.xml`, `outputs/ochosblogg-mint-theme/ochosblogg-mint-override.css`, `outputs/ochosblogg-mint-theme/ochosblogg-mint-paste-v3.css`, `outputs/ochosblogg-mint-theme/README.md`, this task record.
- Verification command and result: rebuilt XML parsed successfully with `page_body` and `b:skin` present; `scripts/harness_check.ps1` passed; `scripts/verify.ps1` exited 0 after discovering 41 test files (one skipped).
- Evidence produced: Public homepage inspection and the user-provided current XML confirmed Essential theme classes including `FeaturedPost`, `Blog`, post-card containers, and sidebar widgets. The reconstructed XML adds custom homepage markup without changing Blogger's existing widget contracts.
- Remaining risks: Blogger preview initially did not treat its page as `isHomepage`; the theme now renders the custom shell for the proven `isMultipleItems` listing view. It must be copied into the editor again and previewed. The custom category links use Blogger search queries rather than labels, and the visual app illustration is CSS-built until dedicated image assets are supplied. No publication was performed.
- Confidence: HIGH for the safe CSS artifact; MEDIUM for exact rendering until previewed in the target Blogger theme.
