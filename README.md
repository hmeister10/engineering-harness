# Engineering Harness

My collection of reusable skills for engineering work. Each skill captures a process I want to use again across projects.

## Skills

| Skill | What it does |
| --- | --- |
| [Deployment Guide Writing](skills/deployment-checklist-writing/SKILL.md) | Writes a linked Deployment 101 guide, a tick-off checklist, and supporting setup pages. |
| [Capability Mapping](skills/capability-mapping/SKILL.md) | Expands one capability at a time from source code, with an editable JSON map, schema, and zoomable HTML preview. |

The deployment documentation is written for someone who can edit an HTML file and open it in a browser. Each step says where to go, what to do, and who to ask if you get stuck. [Checklist template](skills/deployment-checklist-writing/assets/deployment-checklist.md) · [Beginner guide template](skills/deployment-checklist-writing/assets/deployment-guide.md) · [Supporting setup template](skills/deployment-checklist-writing/assets/supporting-setup.md)

## Use the skill in Codex

Clone this repository and copy the skills you want into your personal skills folder. The copy command skips existing installations.

```sh
git clone https://github.com/hmeister10/engineering-harness.git
cd engineering-harness

skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_dir"
for skill in deployment-checklist-writing capability-mapping; do
  if [ ! -e "$skills_dir/$skill" ]; then
    cp -R "skills/$skill" "$skills_dir/"
  fi
done
```

Start a Codex session in the repository you want to document and ask:

> Use $deployment-checklist-writing to write the deployment guide for this repository.

You’ll get a 101 walkthrough, a checklist, and the setup pages the project needs. For a project using AWS and Terraform, the set includes a separate AWS and Terraform setup guide.

## Map capabilities from a repository

Point your IDE at the repository you want to map. Use a lightweight model for this pass and ask:

> Use $capability-mapping to expand the Artist branch in my capability map from this repository. Cite the source paths and flag placeholders.

The skill shortlists entry points, validates the JSON, and updates only that branch. New maps keep the working data beside the copied artifacts:

```text
docs/capability-map/
  capability-map.html         Reusable viewer
  capability-map.schema.json  JSON Schema
  capability-map.json         Project data to edit
```

Use the [writing guide](skills/capability-mapping/references/writing-capabilities.md) for scanning and JSON examples. Run `npx vite docs/capability-map` and open `/capability-map.html` for live updates. Branches zoom in, leaves open quick views, and **Show summaries** toggles the extra text. The same skill instructions and scripts can be used from another IDE by pointing it at the skill folder.

## Where the deployment files go

The skill creates the Markdown files in the target repo. Start with `docs/deployment/README.md`, or the repo’s existing deployment docs index.

```text
docs/deployment/
  README.md                  Start here
  DEPLOYMENT_GUIDE.md        First-time walkthrough
  DEPLOYMENT_CHECKLIST.md    Steps to tick off
  setup/                     Separate pages for supporting setup
    AWS_TERRAFORM_SETUP.md   Example for AWS with Terraform
```

A filled checklist with private values goes in an ignored `DEPLOYMENT_CURRENT.local.md` beside the shareable checklist.
