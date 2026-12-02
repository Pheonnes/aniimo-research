# Farmland — Watering, Growth & Staffing

## Separate the stages

A Farmland cycle is not just the growth timer. Record seed preparation, planting/tending jobs, growth timer, harvest/reaping job, environmental requirements, storage cap and Hauling transfer independently. The published crop table provides growth timers and tending abilities but no universal workload-to-elapsed-time model for each stage.

## Pre-patch source snapshot

The 23 Nov recipe table describes crop rows as “one plot, watered twice”. This is a pre-26-Nov snapshot; do not carry its watering assumption forward as current fact.

## Official 26 November change

The official update states rain now waters crops at Home automatically without player or Aniimo action. It does not specify whether rain is continuous or weather-state dependent, whether all crops receive identical watering, whether Water remains in any formula's Ability Distribution for other work, or whether base growth timers, yields or mutation probabilities changed.

## Required live verification
1. Open each crop formula after the update and capture its displayed Ability Distribution.
2. Compare behavior during rain and non-rain conditions.
3. Time planting, growth, harvest/reaping and storage transfer separately.
4. Check offline growth and whether rain state affects the cycle.
5. Preserve pre-patch measurements with build/date; do not overwrite history.

## Environment gates
Source-listed Farmland requirements include Cool (Rose, Strawberry, Ginseng), Scorching (Sugarcane, Agave), Freeze (Cranberry), and Adequate/artificial light (Lavender, Grapes, Sorghum and seasonal crops). Units serve only plots in their displayed range. Verify exact target/range and effect in client.

Sources: https://aniimoguide.com/homeland/facilities/farmland · https://aniimoguide.com/homeland/recipes (23 Nov 2026; build 1.1.3846247); official update https://store.steampowered.com/news/app/4126040/view/686396970470736784 (26 Nov 2026).

Status: patch claim confirmed; current formula-level Water requirements and post-patch timings remain unverified.
