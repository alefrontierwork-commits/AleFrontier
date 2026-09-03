# TASK-2026-CALENDAR-OBSIDIAN-ALIGNMENT

## Goal

Align the Obsidian sales, GitHub, and hackathon plans with the verified channel model and prepare a replacement Google Calendar plan through 2026-11-10.

## Scope

- Confirm ten overseas Gig channels and three blog-linked sales channels.
- Schedule account/KYC checks for October.
- Keep only general-public hackathons and prepare every eligible event.
- Keep Sundays free of planned work.
- Add initial and recurring GitHub portfolio maintenance.
- Produce a replacement ICS; calendar deletion/import remains an external action requiring approval.

## Acceptance criteria

- [x] Ten overseas Gig channels and Kmong/Gumroad/O2job are explicit.
- [x] Listing targets distinguish official limits, unlimited limits, and unpublished limits.
- [x] Product roadmap excludes the game-studio research product.
- [x] Revised ICS contains no Sunday work events.
- [x] GitHub portfolio maintenance is recurring and includes product and data-career work.
- [x] Harness and repository verification pass.

## Result

- Obsidian replacement files prepared and copied after creating dated backups.
- Revised calendar generated at `alefrontier_revised_plan_2026.ics` with 83 VEVENT blocks. Every title uses the `프로젝트 A`, `A-1` hierarchy and every event has a detailed description.
- Google Calendar replacement completed: 83 of 83 revised events imported and all 91 prior imported titles removed. Read-only searches found no old-title leftovers.
- Live UI verification (before 2026-09-01 schedule change): `프로젝트 B-1` showed the KYC task, deliverable, daily/overall completion criteria, and approval rule; its 2026-09-01 through 2026-09-19 recurrence had 17 occurrences, excluding the two Sundays. The plan was subsequently rescheduled to 2026-10-12 through 2026-10-19, excluding Sunday; 2026-10-20 through 2026-10-24 is the KYC and listing-allocation buffer. Google Calendar must be updated separately before treating the live schedule as changed.
- The rescheduled local ICS was regenerated with 164 VEVENT blocks and no Sunday DTSTART values. Read-only inspection of the connected Google Calendar did not show the prior B-1 recurrence in either the 2026-10-01 or 2026-10-12 week, so no replacement event was created.
- Verification: `scripts/harness_check.ps1` passed; `scripts/verify.ps1` passed with 160 passed and 1 skipped.
