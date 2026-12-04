# Homeland External Source Crosswalks

These records preserve mappings from external references into canonical Homeland identities. They are supporting evidence and reconciliation aids, not replacements for canonical datasets.

## Current crosswalks

- [OPIEST named item and facility crosswalk](opiest-named-item-facility-crosswalk-2026-12-04.json) — 27 named item examples, 26 exact item-ID matches and nine facility mappings.

## Rules

- Exact identity matches only; no fuzzy name matching.
- Every matched item ID must resolve to the canonical production graph.
- Every matched facility ID must resolve to the facility navigation registry.
- Unmatched names remain null and are not silently assigned an ID.
- External values remain source claims until independently reconciled.
- Preserve source, method, snapshot date and caveats with each crosswalk.
