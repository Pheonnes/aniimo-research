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
