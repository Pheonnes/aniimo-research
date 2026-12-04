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
    const roleId = String(item.requirement.id ?? item.requirement.ability ?? item.index);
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
