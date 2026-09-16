# RaphaelsScienceFacility mint visual override

This is a CSS-only redesign for the currently public, Essential-based Blogger theme. It changes presentation only: it does not edit posts, widgets, advertising slots, URLs, or Blogger settings.

## Apply in Blogger

1. In Blogger, download the current theme backup: **Theme -> More -> Backup**.
2. Open **Theme -> Customize -> Advanced -> Add CSS**.
3. Paste the complete contents of `ochosblogg-mint-override.css` and preview on desktop and mobile.
4. Apply only after confirming the header, featured post, post listing, archive, and advertisements are intact.

## Expected result

- Mint (`#14B8A6`) is the primary accent for controls and links.
- The featured post uses a pale mint panel.
- The home post index becomes a three-column desktop card grid, two columns on tablet, and one column on mobile.
- Article pages gain a restrained white reading surface and mint callouts.

## Preview correction

The v2 CSS includes an Essential-specific correction that prevents the auto-generated post snippet from wrapping beside a thumbnail. The home cards show their title, date, thumbnail, and existing "read more" link without the redundant snippet text.

## Recommended paste file

Use `ochosblogg-mint-paste-v3.css` for the current target theme. It is a self-contained stylesheet that restores the mint styles if only a previous correction fragment was pasted, and it uses `!important` only where Blogger Essential's built-in float and width rules would otherwise override the cards.

## Limitation

The public HTML proves the CSS selectors used here, but only the Blogger administrator can preview the actual authenticated theme configuration. A full structural match to the approved mockup (persistent desktop sidebar, navigation edits, and custom hero copy) requires the exported Blogger theme XML and a separate preview before publication.
