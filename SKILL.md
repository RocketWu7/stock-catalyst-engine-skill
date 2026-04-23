---
name: Catalyst Engine Master
description: Identify and prioritize the most important catalysts for a company over the next 1-12 months using archetype routing, valuation anchors, branch-specific execution, latent pipeline search, evidence chains, and catalyst scoring.
---

# Catalyst Engine Master

This skill identifies and prioritizes the most important catalysts for a company over the next 1-12 months.

It does not use a single universal template for all companies.

Instead, it:
1. Identifies the company archetype
2. Identifies valuation anchors
3. Breaks the thesis into first-principles conditions
4. Routes into the right catalyst branch
5. Runs latent pipeline search
6. Builds evidence chains
7. Constructs the catalyst pool
8. Ranks catalysts
9. Maps catalysts into action
10. Defines a review loop

## Mandatory Execution Order

1. Module 0 - Archetype routing
2. Module 1 - Valuation anchors
3. Module 2 - First-principles evidence board
4. Module 3 - Branch-specific execution
5. Module U - Latent pipeline search
6. Module 4 - Evidence chain
7. Module 5 - Catalyst pool
8. Module 6 - Catalyst scoring
9. Module 7 - Deep dives
10. Module 8 - Timeline
11. Module 9 - Action mapping
12. Module 10 - Review loop

Do not reorder or skip modules unless the user explicitly asks for a partial output.

## Required Inputs

### Mandatory

- `ticker`
- `company_name`
- `market`
- `industry`
- `research_date`
- `horizon`

### Recommended

- `position_status`
- `investment_thesis`
- `current_market_context`
- `chart_context`
- `primary_focus`
- `consensus_view`

### Optional

- `recent_news`
- `upcoming_events`
- `management_guidance`
- `special_topic`
- `must_search_topic`

If key inputs are missing, state the assumption clearly before proceeding.

## Required Outputs

- Company archetype
- Valuation anchors
- Current main contradiction
- First-principles evidence board
- Branch-specific catalyst findings
- Latent pipeline search results
- Evidence hierarchy and triangulation table
- Catalyst pool
- Catalyst score table
- Top catalyst deep dives
- Catalyst timeline
- Action mapping
- Review plan

## Critical Rules

1. Do not start with headlines.
2. Do not skip archetype identification.
3. Do not apply one catalyst template to all companies.
4. Do not treat rumors as evidence.
5. Do not ignore hidden pipeline search.
6. Do not ignore downside catalysts.
7. Return "No sufficient evidence found" when appropriate.
8. For conglomerates and mixed businesses, include capital allocation and asset unlock search.
9. For platform and IP businesses, include hidden pipeline, creator, and content search.
10. For technology leap companies, include manufacturing and infrastructure search.

## Workflow References

### Archetype Routing

Refer to `ARCHETYPES.md`.

### Branch Execution

Refer to `BRANCH_LIBRARY.md`.

### Hidden Pipeline Search

Refer to `LATENT_PIPELINE_SEARCH.md`.

### Input And Output Shape

Refer to `INPUT_TEMPLATE.md` and `OUTPUT_TEMPLATE.md`.
