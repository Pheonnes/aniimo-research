import test from "node:test";
import assert from "node:assert/strict";
import { findEligibleWorkers, findDistinctAssignments } from "./optimizer.js";

const roster = [
  { id: "a", form: "Form A", owned: true, level: 30, personality: "Nimble", food: "fed", abilities: { Wind: 2, Fire: 1 } },
  { id: "b", form: "Form B", owned: true, level: 20, personality: "Practical", food: "empty", abilities: { Fire: 3 } },
  { id: "c", form: "Form C", owned: false, level: 40, personality: "Nimble", food: "fed", abilities: { Wind: 4 } }
];

test("eligibility respects ownership and required ability level", () => {
  const result = findEligibleWorkers(roster, { ability: "wind", requiredLevel: 2 });
  assert.equal(result.status, "CANDIDATES_FOUND");
  assert.deepEqual(result.candidates.map(x => x.workerId), ["a"]);
});

test("eligibility exposes personality match without inventing a speed score", () => {
  const result = findEligibleWorkers(roster, { ability: "Fire", requiredLevel: 1, personality: "Nimble" });
  assert.equal(result.candidates[0].personalityMatch, true);
  assert.equal(result.candidates[0].speedRank, null);
});

test("assigned workers are excluded from further simultaneous roles", () => {
  const result = findEligibleWorkers(roster, { ability: "Fire", requiredLevel: 1 }, ["a"]);
  assert.deepEqual(result.candidates.map(x => x.workerId), ["b"]);
});

test("multi-ability Aniimo cannot fill two simultaneous roles", () => {
  const result = findDistinctAssignments(roster, [
    { id: "wind-post", ability: "Wind", requiredLevel: 2 },
    { id: "fire-post", ability: "Fire", requiredLevel: 1 }
  ]);
  assert.equal(result.status, "CANDIDATE_ASSIGNMENTS");
  assert.equal(result.assignments.length, 1);
  assert.deepEqual(new Set(Object.values(result.assignments[0]).map(x => x.workerId)), new Set(["a", "b"]));
});

test("returns no complete assignment when one role has no owned candidate", () => {
  const result = findDistinctAssignments(roster, [
    { id: "water-post", ability: "Water", requiredLevel: 1 }
  ]);
  assert.equal(result.status, "NO_COMPLETE_ASSIGNMENT");
});


import { calculatePolisherRecipe } from "./optimizer.js";

test("Polisher ranks eligible Lightning workers using recipe-specific rates", () => {
  const result = calculatePolisherRecipe("growth_bud", [
    { id: "l1", form: "L1", owned: true, food: "fed", abilities: { Lightning: 1 } },
    { id: "l4", form: "L4", owned: true, food: "fed", abilities: { Lightning: 4 } },
    { id: "unowned", form: "Unowned", owned: false, food: "fed", abilities: { Lightning: 4 } }
  ]);
  assert.equal(result.status, "PROVISIONAL_CALCULATED");
  assert.deepEqual(result.candidates.map(x => x.workerId), ["l4", "l1"]);
  assert.equal(result.candidates[0].fedSeconds, 480);
  assert.equal(result.candidates[1].fedSeconds, 1200);
});

test("Polisher excludes below-requirement workers and exposes empty-bowl penalty", () => {
  const result = calculatePolisherRecipe("growth_flower", [
    { id: "low", form: "Low", owned: true, food: "fed", abilities: { Lightning: 1 } },
    { id: "empty", form: "Empty", owned: true, food: "empty", abilities: { Lightning: 2 } },
    { id: "unknown", form: "Unknown", owned: true, food: "unknown", abilities: { Lightning: 3 } }
  ]);
  assert.deepEqual(result.candidates.map(x => x.workerId), ["unknown", "empty"]);
  assert.equal(result.candidates[1].fedSeconds, 2400);
  assert.equal(result.candidates[1].estimatedSeconds, 12000);
  assert.equal(result.candidates[0].estimatedSeconds, null);
});

test("Polisher Electric comparison uses 100 and 120 percent timers", () => {
  const result = calculatePolisherRecipe("growth_fruit", []);
  assert.equal(result.electric.secondsAt100, 3600);
  assert.equal(result.electric.secondsAt120, 3000);
  assert.equal(result.status, "NO_ELIGIBLE_OWNED_WORKER");
});


import polisherRateModel from "./polisher-rates.json" with { type: "json" };

test("Polisher runtime model matches the documented facility rates", () => {
  assert.deepEqual(polisherRateModel.recipes.growth_bud.work_per_minute_by_lightning_level, [60, 90, 120, 150]);
  assert.deepEqual(polisherRateModel.recipes.growth_flower.work_per_minute_by_lightning_level, [45, 75, 105, 135]);
  assert.deepEqual(polisherRateModel.recipes.growth_fruit.work_per_minute_by_lightning_level, [30, 60, 90, 120]);
  assert.equal(polisherRateModel.empty_food_bowl_multiplier, 0.2);
  assert.equal(polisherRateModel.electric_max_supply_multiplier, 1.2);
});
