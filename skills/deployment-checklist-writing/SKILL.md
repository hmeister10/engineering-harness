---
name: deployment-checklist-writing
description: Create, revise, or review a Markdown deployment checklist for any repository or system. Use when someone asks for a deployment checklist, a phased go-live checklist, or beginner-friendly deployment steps with an index, clear owners, recorded inputs, and observable completion checks.
---

# Deployment Checklist Writing

Write for someone who can edit an HTML file and open it in a browser. Assume they are seeing this deployment setup for the first time. A reader should be able to find the next step, know who owns it, and tell when it worked.

## Read the system first

- Check the repository instructions, existing deployment docs and checklist, workflow definitions, deployment scripts, and infrastructure config as applicable. Trace the supported deployment path from its entry point to a working release. Confirm where each action actually happens and which values it requires.
- Identify the target environment, permissions, and role that owns each handoff. If a detail is unknown, say where to find it or which role to ask and what to request. Ask the user when a missing decision changes the deployment path, such as which of two production targets to document. Record other missing details in the worksheet.
- Put steps in dependency order. Group them into phases with a clear outcome. Put reusable setup in its own phase when it exists. Keep environment-specific inputs and actions in their own steps. If a shared resource can be reused, explain how to tell it qualifies and where to go if one must be created.
- Follow the system's actual division of work between automation and manual actions. Name the workflow, command, or screen the reader uses and explain what it handles.

## Write the checklist

Use [the template](assets/deployment-checklist.md) for the layout. Adapt the phases, steps, and tools to the system. Create or update one Markdown file by default. Follow the repository's naming and location conventions or use `DEPLOYMENT_CHECKLIST.md` at its root. If a live copy contains private deployment details, follow the project's local-file convention and verify it is ignored before recording them.

- Start with status and a link to the next actionable step. Follow with an index that lists each phase, its step range, and what it gets the reader.
- Use one table per phase with `Step | Where | What to do | Worksheet | Done when`. Give every step a continuous number, a status marker, and a link to its exact instructions. Keep phase names and step numbers consistent across the index and any supporting guide.
  - **Step** uses ☐ until the check passes. Use ✓ for verified or user-confirmed progress. Preserve checked steps and recorded values when revising an existing checklist.
  - **Where** gives the starting point. Name the screen or menu path, the command's working directory, and the account or environment when it matters.
  - **What to do** starts with a verb and asks for one independently checkable action. Give separate rows to actions that can finish or fail independently, including collecting two different required values. Put clicks or command flags for the same action in its linked instructions.
  - **Worksheet** holds the input or result on the row where it is collected. For an unknown value, write **Fill in** and explain how to obtain it in the instructions. Link back to that row anywhere the value is needed again. Keep passwords, tokens, and other secrets in the system's secret store and record only their names or locations.
  - **Done when** gives visible evidence, such as an exact status, command result, URL that opens, or test message received.
- Use short sentences, whitespace, and nested bullets. Explain what each phase accomplishes and why each step matters. Define unfamiliar terms when the reader needs them. For a handoff, name the person if known or the responsible role, the access or information to request, and how the reader knows the handoff is complete.
- For linked instructions, use the relevant section of an existing guide when it is precise enough. Otherwise, put a short instructions section in the checklist. Give the exact click path or command, where to get inputs, and what to do if the expected result is missing. Label examples and placeholders. Mark conditional steps and explain when each path applies.

## Verify before handing it over

- Walk through the checklist in order. Confirm that each required input or permission is available before a step uses it. Check that phase ranges, step links, and any cross-document anchors resolve.
- Check that the written commands and workflow names match the repository. Make prerequisites, environment selection, and the point that starts the deployment clear. If the system supports a preview, put it before deployment. After deployment, include a check that exercises the result a user depends on.
- Check that revised rows preserve confirmed progress and values. Keep examples and reusable templates free of private deployment data. Treat checklist writing as documentation work. Executing deployment steps or changing external systems needs separate authorization.
