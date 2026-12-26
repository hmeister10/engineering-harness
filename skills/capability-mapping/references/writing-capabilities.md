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
