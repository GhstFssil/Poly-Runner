# Handoff (2026-11-28, afternoon)

## Goal
Ricky's chosen backlog items: Comet's Lock Heading, mirrored faceting, Tavern step 1 (Downloads page). All on `next`, not published (v200 when it is).

## Done
- Comet Lock Heading: `isComet()` skip removed from `lockHeadingTry`; works on her feet and in Hover; a trip ends Hover (`setHover(false, true)`) and she Faceplants. Leaving Hover faster than 40 Zips (`HOV_FP`, comet.js) trips her too, including when Power runs out. `tests/lh1.py` covers Comet.
- Molly: Mirror Bulge 1 on for both torso parts in `molly-settings.json` (bulge 2 values written mirrored too), molly.glb re-baked; comet.glb kept as it was. `tests/fu/bmir1.py` now starts from the old lopsided bulges. Backlog item deleted.
- Downloads page: `site/index.html` (opening-screen checks, logo, card, buttons), `.github/workflows/pages.yml` (after `Build downloads`, on `site/` changes, or by hand: zips to `files/`, `latest.json`). Checked at 390 / 1280 px against the real v199 release data.
- Tavern-Landing `next`: Poly Runner door -> https://poly-runner.theunassumingtavern.dev/.
- CHANGELOG v200 entry: Comet's Lock Heading, Hover Faceplant, mirrored Molly.

## In progress
- Nothing.

## Decisions
- Ricky: Comet's Lock Heading works the same as Molly's; Hover exit over 40 Zips Faceplants; Mirror Bulge 1 on for Molly.
- Mine: the Downloads page hosts the zips itself (same origin, CORS-free) so the Update button (step 2) can read `latest.json` and fetch from there.

## Next steps
1. Ricky: Cloudflare CNAME `poly-runner` -> ghstfssil.github.io; poly-runner Settings > Pages: Source GitHub Actions, custom domain poly-runner.theunassumingtavern.dev.
2. Publish poly-runner `next` as v200 (page deploys after the release), then the Tavern as v5.
3. Possibly Mirror Bulge 1 for Comet's torso too (same lopsided values as Molly had). Tavern step 2: Update button.

## Gotchas
- `bake_models.py` re-bakes comet.glb as well; it came out 8 KB different with no settings change, so it was reverted.
- `site/` is not built from `src/`; the Downloads page copies the game's menu CSS by hand.
- Shallow clone: `git -c push.negotiate=true push`. Tests leave `shots/` behind; don't commit it.
