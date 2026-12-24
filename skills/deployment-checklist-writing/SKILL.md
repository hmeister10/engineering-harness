---
name: deployment-checklist-writing
description: Create, revise, or review Markdown deployment checklists and beginner deployment guides for any repository or system. Use for a go-live checklist, a deployment guide for dummies, or a linked guide and checklist with phased instructions, owners, recorded inputs, and observable completion checks.
---

# Deployment Checklist Writing

Write for someone who can edit an HTML file and open it in a browser. Assume they are seeing this deployment setup for the first time. A reader should be able to find the next step, know who owns it, and tell when it worked.

## Read the system first

- Check the repository instructions, existing deployment docs and checklist, workflow definitions, deployment scripts, and infrastructure config as applicable. Trace the supported deployment path from its entry point to a working release. Confirm where each action actually happens and which values it requires.
- Identify the target environment, permissions, and role that owns each handoff. If a detail is unknown, say where to find it or which role to ask and what to request. Ask the user when a missing decision changes the deployment path, such as which of two production targets to document. Record other missing details in the worksheet.
- Put steps in dependency order. Group them into phases with a clear outcome. Put reusable setup in its own phase when it exists. Keep environment-specific inputs and actions in their own steps. If a shared resource can be reused, explain how to tell it qualifies and where to go if one must be created.
- Follow the system's actual division of work between automation and manual actions. Name the workflow, command, or screen the reader uses and explain what it handles.

## Choose the output

- For a checklist request, write one Markdown checklist with linked instructions. For a beginner-guide request, write the full guide. When asked for both or when updating an existing guide-and-checklist pair, deliver both and keep them in sync.
- Follow the repository's naming and location conventions. For new files, use `DEPLOYMENT_GUIDE.md` for the walkthrough and `DEPLOYMENT_CHECKLIST.md` for progress and inputs. If a live copy contains private deployment details, follow the project's local-file convention and verify it is ignored before recording them.

## Write the checklist

Use the [checklist template](assets/deployment-checklist.md) for the layout. Adapt the phases, steps, and tools to the system.

- Start with status and a link to the next actionable step. Follow with an index that lists each phase, its step range, and what it gets the reader.
- Use one table per phase with `Step | Where | What to do | Worksheet | Done when`. Give every step a continuous number, a status marker, and a link to its exact instructions. Keep phase names and step numbers consistent across the index and any supporting guide.
  - **Step** uses ☐ until the check passes. Use ✓ for verified or user-confirmed progress. Preserve checked steps and recorded values when revising an existing checklist.
  - **Where** gives the starting point. Name the screen or menu path, the command's working directory, and the account or environment when it matters.
  - **What to do** starts with a verb and asks for one independently checkable action. Give separate rows to actions that can finish or fail independently, including collecting two different required values. Put clicks or command flags for the same action in its linked instructions.
  - **Worksheet** holds the input or result on the row where it is collected. For an unknown value, write **Fill in** and explain how to obtain it in the instructions. Link back to that row anywhere the value is needed again. Keep passwords, tokens, and other secrets in the system's secret store and record only their names or locations.
  - **Done when** gives visible evidence, such as an exact status, command result, URL that opens, or test message received.
- Use short sentences, whitespace, and nested bullets. Explain what each phase accomplishes and why each step matters. Define unfamiliar terms when the reader needs them. For a handoff, name the person if known or the responsible role, the access or information to request, and how the reader knows the handoff is complete.
- For linked instructions, use the relevant section of an existing guide when it is precise enough. Otherwise, put a short instructions section in the checklist. Give the exact click path or command, where to get inputs, and what to do if the expected result is missing. Label examples and placeholders. Mark conditional steps and explain when each path applies.

## Write the beginner guide

Use the [beginner guide template](assets/deployment-guide.md). Make it usable by a first-time reader starting at the top, even before they have a filled-in checklist.

- Open with what the reader will have at the end. List the accounts, tools, documentation, and access they need. Explain in one line what each is for. Say who can grant access when known.
- Give the guide its own index, with a step range and a plain-English outcome for every phase. Explain why each phase comes at that point. Use short numbered sections with exact click paths or commands, named inputs, and a visible result. Define each unfamiliar term beside the instruction that needs it.
- When producing both files, give them matching phase names and step numbers. Put the full instructions in the guide and link each checklist row to its exact guide section. Give checklist rows stable anchors such as `check-step-1`. Link from the guide back to the relevant row when the reader needs a recorded value or wants to track progress. For a private checklist, only link when its path is appropriate for that audience. Give other readers a way to continue with their own copy.
- When setup is reusable across systems, keep the project flow focused. Link to the exact section of a shared setup guide if one exists or is requested. Explain how to decide between reusing and creating a shared resource. Say which settings must be chosen separately for each deployment.
- Put any relevant preview, cost check, or confirmation before the action that creates resources, incurs charges, or affects users. Explain what starts the change and what can keep billing after a test stops. Finish with a small end-to-end test and the supported shutdown or handoff if the setup calls for one.

## Verify before handing it over

- Walk through the checklist in order. Confirm that each required input or permission is available before a step uses it. Check that phase ranges, step links, and any cross-document anchors resolve.
- Check that the written commands and workflow names match the repository. Make prerequisites, environment selection, and the point that starts the deployment clear. If the system supports a preview, put it before deployment. After deployment, include a check that exercises the result a user depends on.
- Check that revised rows preserve confirmed progress and values. Keep examples and reusable templates free of private deployment data. Treat checklist writing as documentation work. Executing deployment steps or changing external systems needs separate authorization.
