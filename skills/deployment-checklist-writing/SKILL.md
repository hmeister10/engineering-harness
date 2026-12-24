---
name: deployment-checklist-writing
description: Write or revise deployment documentation for any repository or system. Use for deployment guides, Deployment 101 or for-dummies walkthroughs, and deployment checklists. By default, produce a linked Markdown guide, tick-off checklist, and supporting setup documents for the stack.
---

# Deployment Guide Writing

Write for someone who can edit an HTML file and open it in a browser. Assume they are seeing this deployment setup for the first time. A reader should be able to find the next step, know who owns it, and tell when it worked.

## Read the system first

- Check the repository instructions, existing deployment docs and checklist, workflow definitions, deployment scripts, and infrastructure config as applicable. Trace the supported deployment path from its entry point to a working release. Confirm where each action actually happens and which values it requires.
- Identify the target environment, permissions, and role that owns each handoff. If a detail is unknown, say where to find it or which role to ask and what to request. Ask the user when a missing decision changes the deployment path, such as which of two production targets to document. Record other missing details in the worksheet.
- Put steps in dependency order. Group them into phases with a clear outcome. Put reusable setup in its own phase when it exists. Keep environment-specific inputs and actions in their own steps. If a shared resource can be reused, explain how to tell it qualifies and where to go if one must be created.
- Follow the system's actual division of work between automation and manual actions. Name the workflow, command, or screen the reader uses and explain what it handles.

## Deliver the documentation set

Treat a request for a deployment guide or deployment checklist as a request for the full set. Honor an explicit request for just one document. Follow the repository's filenames and locations when they exist.

1. **Deployment 101** (default `DEPLOYMENT_GUIDE.md`). Teach the first deployment from prerequisites through a working test.
2. **Deployment checklist** (default `DEPLOYMENT_CHECKLIST.md`). Give the operator a tick list for this deployment, with a worksheet and observable checks.
3. **Supporting setup guides**. Write the setup pages needed to complete the steps, or update the existing equivalents. For AWS deployments that use Terraform, include a separate `AWS_TERRAFORM_SETUP.md`. For other stacks, cover their actual supporting setup, such as DNS or signing in from CI, when it needs its own walkthrough.

Keep private worksheet values in the project's ignored local copy. Verify the ignore rule before recording them. Keep published guides usable with placeholder values and instructions for finding the real values.

## Write for someone scanning the page

- In a walkthrough or setup guide, put **Start here** near the top. Give one concrete first action, where to do it, and who to ask if access or a decision is missing. Keep background below the first action.
- Start each numbered section with **Do this** and **Where**. Use **Who can help** for a handoff, **Record** for a value the reader will need later, and **Done when** for visible proof. Use **Next** if the reader needs to jump to another document.
- Use short sentences and whitespace between actions. Put clicks in order. Use nested bullets for exceptions, short tables for exact fields or settings, and separate bold headings for paths such as **Use an existing resource** and **Create a resource**. Keep instructions out of long table cells.
- Define a term in one sentence beside the action that needs it. Put reference material, policy details, and longer explanations below the action path or behind a clearly named link. Keep any prerequisite or decision the reader needs before acting in the step itself.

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
- When producing both files, give them matching phase names and step numbers. Put each step’s full instructions in one place. Link the checklist row to the exact section of the 101 guide or supporting guide. Give checklist rows stable anchors such as `check-step-1`. Link from the guide back to the relevant row when the reader needs a recorded value or wants to track progress. For a private checklist, only link when its path is appropriate for that audience. Give other readers a way to continue with their own copy.
- Put any relevant preview, cost check, or confirmation before the action that creates resources, incurs charges, or affects users. Explain what starts the change and what can keep billing after a test stops. Finish with a small end-to-end test and the supported shutdown or handoff if the setup calls for one.

## Write the supporting guides

Use the [supporting setup template](assets/supporting-setup.md). Explain what the tool or service does, who can grant access, and which parts the project actually uses. Give a complex setup its own page if readers must do it before continuing or another project could reuse it.

- Keep one-time shared setup separate from steps repeated for each project or environment. Explain how to check whether an existing resource can be reused and give exact instructions for the applicable create path. Specify where to verify each result.
- For AWS with Terraform, explain the Terraform state record, the S3 bucket that holds it, and the state key that identifies its object within the bucket. Confirm the backend, locking, access, and workflow inputs against the repo. Use a distinct state key for each independently applied root Terraform configuration and environment. Child modules called by the same root share its state. Explain any differences in how the repo handles shared AWS sign-in, environment-specific roles, and workflow settings.
- Use project step numbers on the checklist and the 101 guide. If a supporting guide serves several systems, give its sections stable names and anchors independent of any one checklist. In the 101 guide, show which project steps the supporting sections cover and where to resume. Link each delegated checklist row directly to the supporting section that completes it.

## Verify before handing it over

- Scan just the headings, bold cues, and tables as a first-time reader. Check that the first action, screen or command, decision path, value to save, and completion check are easy to spot.
- Walk through the checklist in order. Confirm that each required input or permission is available before a step uses it. Check the phase ranges and step mappings. Follow each link across the guide, checklist, and supporting pages, including the way back to the next deployment phase.
- Check that the written commands and workflow names match the repository. Make prerequisites, environment selection, and the point that starts the deployment clear. If the system supports a preview, put it before deployment. After deployment, include a check that exercises the result a user depends on.
- Check that revised rows preserve confirmed progress and values. Keep examples and reusable templates free of private deployment data. Treat checklist writing as documentation work. Executing deployment steps or changing external systems needs separate authorization.
