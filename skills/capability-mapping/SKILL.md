---
name: capability-mapping
description: Build or expand a zoomable capability map from a codebase. Use when mapping a product, module, or capability to evidence-backed JSON with a reusable HTML preview.
---

# Capability mapping

The map JSON is the working artifact. The [HTML viewer](assets/capability-map/capability-map.html) and [JSON Schema](assets/capability-map/capability-map.schema.json) are standardized artifacts. Keep them beside the JSON in one folder, usually `docs/capability-map/`. The initializer copies both artifacts. Routine mapping work edits only the JSON.

The preview shows a parent above two levels of capabilities. Click a branch to zoom in. Hover over a leaf, focus it with the keyboard, or tap it to open its quick view. **Show summaries** toggles the extra text on cards. Serve the output folder with Vite for live JSON updates that preserve the active view.

## Workflow

Run [scripts/capability_map.py](scripts/capability_map.py) with Python 3.9+. Validation uses Node with Ajv, or npm's `npx` to run `ajv-cli`.

1. Identify the repository, output map, and capability path to expand, for example `/Artist/Portfolio`. Reuse the existing map or run `init docs/capability-map --title "Product name"`. Use `show MAP /PATH --summary` to read the neighboring names cheaply. Ask only if the source repo or target branch cannot be resolved.
2. Run `scan REPO --focus "AREA TERMS" --limit 20`. Start with navigation, routes, or public entry points and read focused excerpts from up to six source files on the first pass. Follow a handler or service when you need to confirm a save, integration, or rule. Extend the scan only to answer a specific question.
3. Draft the selected node. A **branch** has `children`; a **leaf** has `appliesTo` and `fields` and may specify `states`, `rule`, and `notes`. Either can have `summary`, `description`, and `evidence`. Use [the writing guide](references/writing-capabilities.md) for examples and [the schema](assets/capability-map/capability-map.schema.json) to check exact keys. Cite representative repo-relative paths and lines.
4. Save the proposed node to a temporary JSON file. Run `replace MAP /PATH NODE_JSON --source LABEL=REPO` to validate the map and source references before changing the selected branch. Review the diff. Use `check MAP --source LABEL=REPO` to validate without writing.

Use the model selected in the IDE. Keep each pass small by mapping one branch from one repository. Leave unrelated branches and the reusable artifacts alone during a map update.
