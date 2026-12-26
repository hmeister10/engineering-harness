# Scanning and writing a capability map

## Scan for evidence

- Start with a navigation definition, route table, API entry point, or command registry. Use it to find which workflows a user can reach.
- Read the page or command that owns the workflow. Check the handler, service, or data model when the distinction between visible, working, and persisted matters.
- A visible label supports naming an area. A reachable call and its implementation support claims such as saving, publishing, or linking accounts. Clarify prototypes and placeholders in `notes`.
- Follow the selected branch. Leave unrelated routes, fixtures, generated files, local credentials, and database backups outside the scan. A short list of useful excerpts is enough for the first pass.

## Read the schema and write the JSON

The [schema](../assets/capability-map/capability-map.schema.json) defines the root under `properties` and the two node types under `definitions.node.oneOf`. Keys inside `capabilities` and `children` are display names and URL segments. Preserve existing keys when the capability still means the same thing.

| Where | What to write |
| --- | --- |
| Branch `children` | The next level of capability groups, keyed by what people manage or do. |
| Leaf `appliesTo`, `fields` | The scope and the related fields or inputs. Put fields that people manage together on the same leaf. |
| Leaf `states`, `rule` | The possible states and how they are decided. Use a code-backed rule or label an agreed proposal as a draft. |
| `description`, `summary` | An explanation for the focused view and, if useful, a shorter line for the card. The viewer falls back to the description or fields when the summary is omitted. |
| `notes` | An open decision, a placeholder, or a difference between current and proposed behavior. |
| `evidence` | A repository label, repo-relative file path, and optional 1-based line number. Prefer one or two useful references to long lists. |

A state or KPI can appear in more than one view. Keep one underlying definition. For example, a data-quality queue can show the artists who need a profile photo, and the KPI card can track the photo completion rate over time using those same records.

A branch groups child capabilities. A leaf opens a quick view with what it covers, its states and rules, and any notes or evidence. Example leaf:

```json
{
  "summary": "Count the works linked to an artist.",
  "appliesTo": "Artist portfolio",
  "fields": "Eligible artwork records linked to the artist",
  "states": "Empty | 1–2 | 3–9 | 10+",
  "rule": "Count linked artworks in the agreed statuses and place the total in one band.",
  "notes": "Draft size bands. Decide which artwork statuses count.",
  "evidence": [
    { "source": "gallery-admin", "path": "src/services/artists.ts", "line": 80 }
  ]
}
```

The source path in the example is illustrative. In a real map, use the source you inspected and pass its directory as `--source gallery-admin=/path/to/repo` during validation. Keep the `$schema` path relative so the three artifacts work together wherever the folder is copied.


## Roadmap planning

Store plans and decision history in the optional root `roadmap` array. Keep current behavior in `capabilities`. Every roadmap entry has a stable unique `id`, a `title`, an `anchor` array of existing path segments (empty means product-wide), a `description`, a `horizon`, and a `status`. Optional `rationale` records why; `dependencies` lists blockers or prerequisites; `decisionDate` is an ISO date when known.

| Horizon | Statuses | Meaning |
| --- | --- | --- |
| tomorrow | planned, in-progress, blocked | Prioritised by the user; not yet verified implemented. |
| future | considered, deferred, vision, rejected | Ideas or decisions preserved for later review; no implementation commitment. |
| today | implemented | Historical roadmap item, anchored to a leaf with current source evidence. |

Example:

```json
{
  "id": "portfolio-offline-sync",
  "title": "Cross-device workspace sync",
  "anchor": ["Artist", "Portfolio"],
  "description": "Synchronize a workspace across signed-in devices.",
  "horizon": "future",
  "status": "considered",
  "rationale": "May reduce the risk of losing local-only drafts.",
  "dependencies": ["Account identity", "Conflict resolution"]
}
```

The viewer uses one functional hierarchy, not three separate maps: Today leaves appear in green, Tomorrow cards in blue, Future cards in violet; branch indicators show the mix below. Use independent horizon filters to narrow the view. A proposal attached to a current leaf displays beside it while preserving the exact anchor for editing.

Use a decision date only when the decision was actually made. Do not invent backlog priorities from code or prior notes. When migrating mixed current/proposed descriptions, split explicit proposals into Future/considered and preserve the verified current behavior, limitations and unverified notes. A node without evidence can be retained as an explicitly unverified inventory item, not counted as verified implementation.

When a browser draft is exported, review the full JSON diff before replacing the canonical map, validate the schema and anchors, and reconcile concurrent roadmap edits. Do not overwrite the current-state tree with a stale export. A local draft is not a shared hosted record until the canonical JSON is updated and published.
