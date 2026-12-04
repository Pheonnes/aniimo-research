/**
 * Aniimo roster eligibility engine.
 *
 * This module deliberately checks hard constraints only. It does not invent
 * facility throughput, personality bonuses, food multipliers, or speed scores.
 * Recipe-specific speed ranking stays blocked until the relevant station-class
 * rate tables are represented in canonical research data.
 */

const normalize = value => String(value ?? "").trim().toLocaleLowerCase();

export function findEligibleWorkers(roster, requirement, assignedIds = []) {
  const assigned = new Set(assignedIds);
  const ability = normalize(requirement.ability);
  const requiredLevel = Number(requirement.requiredLevel ?? 1);

  if (!ability || !Number.isInteger(requiredLevel) || requiredLevel < 1 || requiredLevel > 4) {
    return { status: "BLOCKED_BY_DATA", candidates: [], reason: "A valid ability and required level (1–4) are required." };
  }

  const candidates = (Array.isArray(roster) ? roster : [])
    .filter(worker => worker && worker.owned !== false && worker.id && !assigned.has(worker.id))
    .map(worker => {
      const entry = Object.entries(worker.abilities ?? {})
        .find(([name]) => normalize(name) === ability);
      if (!entry || Number(entry[1]) < requiredLevel) return null;

      const expectedPersonality = normalize(requirement.personality);
      const actualPersonality = normalize(worker.personality);
      return {
        workerId: worker.id,
        form: worker.form,
        nickname: worker.nickname ?? "",
        abilityLevel: Number(entry[1]),
        personalityMatch: Boolean(expectedPersonality && actualPersonality && expectedPersonality === actualPersonality),
        personalityKnown: Boolean(actualPersonality),
        food: worker.food ?? "unknown",
        level: Number(worker.level ?? 1),
        eligibility: "CANDIDATE",
        speedRank: null
      };
    })
    .filter(Boolean);

  return {
    status: candidates.length ? "CANDIDATES_FOUND" : "NO_ELIGIBLE_OWNED_WORKER",
    candidates,
    reason: "Eligibility only. Candidates are not speed-ranked; station-class rates and controlled verification are required."
  };
}

/**
 * Find distinct-worker combinations for simultaneous posts.
 * Each requirement is one concurrent role; a multi-ability Aniimo can fill
 * only one role in any returned assignment.
 */
export function findDistinctAssignments(roster, requirements, options = {}) {
  const limit = Math.max(1, Math.min(100, Number(options.limit ?? 20)));
  if (!Array.isArray(requirements) || !requirements.length) {
    return { status: "BLOCKED_BY_DATA", assignments: [], reason: "At least one role requirement is required." };
  }

  const prepared = requirements.map((requirement, index) => ({
    requirement,
    index,
    result: findEligibleWorkers(roster, requirement).candidates
  }));

  const impossible = prepared.find(item => item.result.length === 0);
  if (impossible) {
    return {
      status: "NO_COMPLETE_ASSIGNMENT",
      assignments: [],
      blockedRole: impossible.requirement.id ?? impossible.requirement.ability,
      reason: "At least one simultaneous role has no eligible owned worker."
    };
  }

  // Solve the most constrained role first, but preserve original role IDs in output.
  prepared.sort((a, b) => a.result.length - b.result.length);
  const solutions = [];
  const used = new Set();
  const current = [];

  function visit(position) {
    if (solutions.length >= limit) return;
    if (position === prepared.length) {
      const assignment = {};
      current.forEach(item => { assignment[item.roleId] = item.candidate; });
      solutions.push(assignment);
      return;
    }
    const item = prepared[position];
    const roleId = String(item.requirement.id ?? item.index);
    for (const candidate of item.result) {
      if (used.has(candidate.workerId)) continue;
      used.add(candidate.workerId);
      current.push({ roleId, candidate });
      visit(position + 1);
      current.pop();
      used.delete(candidate.workerId);
      if (solutions.length >= limit) return;
    }
  }

  visit(0);
  return {
    status: solutions.length ? "CANDIDATE_ASSIGNMENTS" : "NO_COMPLETE_ASSIGNMENT",
    assignments: solutions,
    truncated: solutions.length === limit,
    reason: "Distinct-worker feasibility only. No assignment is a verified or speed-optimized recommendation."
  };
}


const POLISHER_RECIPES = {
  growth_bud: { label: "Growth Bud", workload: 1200, requiredLevel: 1, input: "Potato ×23", output: "Growth Bud ×3", exp: 3000, rates: [60, 90, 120, 150], electricSeconds: 1200 },
  growth_flower: { label: "Growth Flower", workload: 3000, requiredLevel: 2, input: "Soybean ×16", output: "Growth Flower ×2", exp: 10000, rates: [45, 75, 105, 135], electricSeconds: 2400 },
  growth_fruit: { label: "Growth Fruit", workload: 5400, requiredLevel: 3, input: "Rose ×8", output: "Growth Fruit ×1", exp: 25000, rates: [30, 60, 90, 120], electricSeconds: 3600 }
};

export function calculatePolisherRecipe(recipeId, roster, options = {}) {
  const recipe = POLISHER_RECIPES[recipeId];
  if (!recipe) return { status: "BLOCKED_BY_DATA", reason: "Unknown Polisher recipe." };
  const assigned = new Set(options.assignedIds ?? []);
  const candidates = [];
  for (const worker of Array.isArray(roster) ? roster : []) {
    if (!worker?.id || worker.owned === false || assigned.has(worker.id)) continue;
    const ability = Object.entries(worker.abilities ?? {}).find(([name]) => normalize(name) === "lightning");
    if (!ability) continue;
    const level = Number(ability[1]);
    if (!Number.isInteger(level) || level < recipe.requiredLevel || level > 4) continue;
    const workPerMinute = recipe.rates[level - 1];
    const fedSeconds = recipe.workload / workPerMinute * 60;
    const food = worker.food ?? "unknown";
    candidates.push({
      workerId: worker.id, form: worker.form, nickname: worker.nickname ?? "",
      lightningLevel: level, food, workPerMinute, fedSeconds,
      emptyBowlSeconds: fedSeconds / 0.2,
      estimatedSeconds: food === "fed" ? fedSeconds : food === "empty" ? fedSeconds / 0.2 : null,
      personalityBonus: false, evidence: "E3_SOURCE_RATE_E4_CALCULATION"
    });
  }
  candidates.sort((a, b) => (a.estimatedSeconds ?? a.fedSeconds) - (b.estimatedSeconds ?? b.fedSeconds));
  return {
    status: candidates.length ? "PROVISIONAL_CALCULATED" : "NO_ELIGIBLE_OWNED_WORKER",
    recipe: { ...recipe }, candidates,
    electric: { secondsAt100: recipe.electricSeconds, secondsAt120: recipe.electricSeconds / 1.2, powerDrawByFacilityLevel: [30, 60, 90] },
    caveats: [
      "Published Polisher rates are applied to the exact recipe requirement; Aniimo level does not replace Lightning ability level.",
      "No matching personality bonus is listed for this facility.",
      "Unknown food state is not assumed fed or empty; both timing scenarios are shown.",
      "Crop supply, output-buffer collection, power availability and queue downtime are excluded.",
      "Player assistance is excluded because it requires active play."
    ]
  };
}
