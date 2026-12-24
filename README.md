# Engineering Harness

My collection of reusable skills for engineering work. Each skill captures a process I want to use again across projects.

## Skills

| Skill | What it does |
| --- | --- |
| [Deployment Guide Writing](skills/deployment-checklist-writing/SKILL.md) | Writes a linked Deployment 101 guide, a tick-off checklist, and supporting setup pages. |

The deployment documentation is written for someone who can edit an HTML file and open it in a browser. Each step says where to go, what to do, and who to ask if you get stuck. [Checklist template](skills/deployment-checklist-writing/assets/deployment-checklist.md) · [Beginner guide template](skills/deployment-checklist-writing/assets/deployment-guide.md) · [Supporting setup template](skills/deployment-checklist-writing/assets/supporting-setup.md)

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

> Use $deployment-checklist-writing to write the deployment guide for this repository.

You’ll get a 101 walkthrough, a checklist, and the setup pages the project needs. For a project using AWS and Terraform, the set includes a separate AWS and Terraform setup guide.
