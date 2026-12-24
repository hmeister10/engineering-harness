# Engineering Harness

My collection of reusable skills for engineering work. Each skill captures a process I want to use again across projects.

## Skills

| Skill | What it does |
| --- | --- |
| [Deployment Checklist Writing](skills/deployment-checklist-writing/SKILL.md) | Reads a project's deployment setup and writes a Markdown checklist, a beginner's guide, or a linked pair. |

The deployment checklist is written for someone who can edit an HTML file and open it in a browser. Each step says where to go, what to do, and who to ask if you get stuck. [Checklist template](skills/deployment-checklist-writing/assets/deployment-checklist.md) · [Beginner guide template](skills/deployment-checklist-writing/assets/deployment-guide.md)

## Use the skill in Codex

Clone this repository and copy the skill into your personal skills folder. The copy command skips an existing installation.

```sh
git clone https://github.com/hmeister10/engineering-harness.git
cd engineering-harness

skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$skills_dir"
if [ ! -e "$skills_dir/deployment-checklist-writing" ]; then
  cp -R skills/deployment-checklist-writing "$skills_dir/"
fi
```

Start a Codex session in the repository you want to document and ask:

> Use $deployment-checklist-writing to build a deployment checklist for this repository.

The checklist defaults to `DEPLOYMENT_CHECKLIST.md`. For a full walkthrough and a checklist that links to it, ask:

> Use $deployment-checklist-writing to build a beginner deployment guide and linked checklist for this repository.
