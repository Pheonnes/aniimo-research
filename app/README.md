# Aniimo Optimization Companion

Static, evidence-aware gameplay optimization prototype. Canonical research data remains in the repository; the user's personal roster is stored locally in their browser.

## Open the app

- `index.html` — progression and research dashboard.
- `roster.html` — local Aniimo roster manager with JSON import/export.
- `recipe-planner.html` — roster-aware Dance Pad Polisher calculator.

## Calculation engine

- `optimizer.js` — eligibility, distinct-worker assignment and recipe-specific calculator functions.
- `polisher-rates.json` — source-linked recipe rate model for the Dance Pad Polisher.
- `optimizer.test.js` — automated model and assignment tests.
- `package.json` — test command (`npm test`).

## Current calculation coverage

The Polisher calculator ranks owned Lightning workers for Growth Bud, Growth Flower and Growth Fruit using the documented recipe-specific work/minute table. It accounts for the empty-food-bowl ×0.2 multiplier, unknown food state, and Electric timers at 100% / 120% grid supply.

The Polisher outputs are provisional calculations from published source rates. They are not controlled-client verified. Crop growth/supply, harvest, hauling, storage saturation, queue downtime and active player assistance are not yet included.

Generic processing-station speed ranking is blocked pending resolution of the documented Lv4 / Step3 efficiency discrepancy. See [calculation model audit](../docs/app/polisher-calculator-and-efficiency-conflict-2026-12-04.md).

## Privacy

Roster data uses browser localStorage under `aniimo-optimizer-roster-v1`. It is not uploaded to the repository or an external service. Export JSON backups before clearing browser data or moving devices.

## Build and deployment

The test workflow runs `npm test` on app changes. GitHub Pages deployment is configured separately; check the Actions run before treating the site as live. At the latest check, Configure Pages failed and deployment did not complete.

## Roadmap

1. Normalize all facility-specific work-rate tables and recipe formulas.
2. Build complete supply-chain and target-quantity planning.
3. Add assignment optimization with unique workers, personality, food, Electric mode and hauling opportunity cost.
4. Add RV upgrade readiness and progression planning.
5. Add controlled-test capture and model-versus-client validation.
