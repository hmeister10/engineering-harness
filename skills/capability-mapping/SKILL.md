---
name: capability-mapping
description: Map evidence-backed product capabilities and brainstorm their roadmap with a zoomable, colour-coded Today / Tomorrow / Future map. Use for current-state repository audits, capability planning, and decision history.
---

# Capability mapping

The map JSON is the working artifact. The [HTML viewer](assets/capability-map/capability-map.html) and [JSON Schema](assets/capability-map/capability-map.schema.json) are standardized artifacts. Keep them beside the JSON in one folder, usually `docs/capability-map/`. The initializer copies both artifacts. Routine mapping and planning work edits only the JSON. Upgrade the viewer and schema together when adopting a newer format; existing maps without a roadmap remain valid.

The preview is a compact working map, not an editorial page. Keep a sticky two-row toolbar for product navigation, breadcrumbs, horizon filters, idea/export actions and summary control. Use the remaining viewport for the full-width capability hierarchy; keep contextual descriptions and draft guidance in the Info control. The preview shows a parent above two levels of capabilities. Click a branch to zoom in. Hover over a leaf, focus it with the keyboard, or tap it to open its quick view. **Show summaries** toggles the extra text on cards. Serve the output folder with Vite for live JSON updates that preserve the active view.

## Choose the horizon

- **Today:** the existing capability hierarchy records code-backed behavior, with evidence, prototype limits, or an explicit unverified label. Never claim deployment from source alone.
- **Tomorrow:** prioritised work (planned, in progress, or blocked). Assign only when the user confirms priority; otherwise use Future.
- **Future:** considered, deferred, vision, or rejected ideas. Preserve rationale rather than deleting deprioritised work.

A roadmap entry can improve an existing capability or propose a new one; anchor it to the nearest existing node. A proposal does not belong in the Today tree. On implementation, verify source evidence, update the relevant Today node, and mark the roadmap entry implemented with a Today horizon to preserve decision history. Read [roadmap planning](references/writing-capabilities.md#roadmap-planning) when brainstorming or migrating a map.

The viewer overlays roadmap entries as colour-coded cards in the same functional hierarchy as current capabilities: Today green, Tomorrow blue, Future violet. All horizons are visible initially; independent toggles filter the same view rather than switching pages. Branch cards show their descendant horizon composition. A roadmap item anchored to a leaf is displayed beside that leaf within its parent group, and its detail preserves the exact anchor. The viewer supports contextual roadmap drafts, promotion/deprioritisation and JSON export. Browser drafts are local to the device until their JSON is reviewed, validated and saved to the canonical map. Do not imply local drafts are shared across users or persisted to a hosted backend.

## Current-state workflow

Run [scripts/capability_map.py](scripts/capability_map.py) with Python 3.9+. Validation uses Node with Ajv, or npm's `npx` to run `ajv-cli`.

1. Identify the repository, output map, and capability path to expand, for example `/Artist/Portfolio`. Reuse the existing map or run `init docs/capability-map --title "Product name"`. Use `show MAP /PATH --summary` to read the neighboring names cheaply. Ask only if the source repo or target branch cannot be resolved.
2. Run `scan REPO --focus "AREA TERMS" --limit 20`. Start with navigation, routes, or public entry points and read focused excerpts from up to six source files on the first pass. Follow a handler or service when you need to confirm a save, integration, or rule. Extend the scan only to answer a specific question.
3. Draft the selected node. A **branch** has `children`; a **leaf** has `appliesTo` and `fields` and may specify `states`, `rule`, and `notes`. Either can have `summary`, `description`, and `evidence`. Use [the writing guide](references/writing-capabilities.md) for examples and [the schema](assets/capability-map/capability-map.schema.json) to check exact keys. Cite representative repo-relative paths and lines.
4. Save the proposed node to a temporary JSON file. Run `replace MAP /PATH NODE_JSON --source LABEL=REPO` to validate the map and source references before changing the selected branch. Review the diff. Use `check MAP --source LABEL=REPO` to validate without writing.

## Roadmap workflow

1. Open the existing JSON and locate the anchor capability. Discuss the desired outcome, reason, priority and dependencies; do not fabricate decisions.
2. Add or update the stable roadmap entry, retaining the rationale when its horizon changes. Use the schema status vocabulary. New ideas default to Future / considered until the user prioritises them.
3. Validate the complete JSON with `check`. Review the diff, including roadmap anchors and any Today evidence changes. For a hosted project, publish the validated canonical map using its established hosting workflow, keeping planned content private unless the user authorizes sharing.

Use the model selected in the IDE. Keep each scan pass small by mapping one branch from one repository. Leave unrelated branches and roadmap decisions alone during a current-state update.
