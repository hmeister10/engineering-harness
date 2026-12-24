# `<System>` deployment checklist

**Target** `<environment>`

**Status** `<what has been confirmed or what is blocking progress>`

**Next step** [1. Confirm the deployment target](#step-1)

## Index

| Phase | Steps | What you get |
| --- | --- | --- |
| [1. Gather deployment details](#phase-1-gather-deployment-details) | 1–2 | You know where to deploy and have access. |
| [2. Set up this environment](#phase-2-set-up-this-environment) | 3 | The deployment workflow knows its target. |
| [3. Deploy and verify](#phase-3-deploy-and-verify) | 4–5 | You can open the release at its expected URL. |

## Phase 1. Gather deployment details

Confirm the target and get the access you need before you touch the deployment settings.

| Step | Where | What to do | Worksheet | Done when |
| --- | --- | --- | --- | --- |
| <a id="check-step-1"></a>☐ [1](#step-1) | `<project settings or release owner>` | Confirm the deployment target. | Target name **Fill in** | The target name is recorded and matches the release plan. |
| <a id="check-step-2"></a>☐ [2](#step-2) | `<hosting dashboard in the target account>` | Check your access to the target. | Access owner `<role or team>` | You can open the target with the role required for these steps. |

## Phase 2. Set up this environment

Connect the deployment workflow to the target you confirmed.

| Step | Where | What to do | Worksheet | Done when |
| --- | --- | --- | --- | --- |
| <a id="check-step-3"></a>☐ [3](#step-3) | `<deployment settings screen or config file>` | Set the workflow's target. | Use the target from [step 1](#step-1). | The saved setting shows the target name from step 1. |

## Phase 3. Deploy and verify

Start the release and check what a visitor sees.

| Step | Where | What to do | Worksheet | Done when |
| --- | --- | --- | --- | --- |
| <a id="check-step-4"></a>☐ [4](#step-4) | `<repository → workflows → workflow name>` | Run the release workflow for `<branch or tag>`. | Release URL **Fill in** | The run succeeds and reports the release URL. |
| <a id="check-step-5"></a>☐ [5](#step-5) | Browser | Open the release URL. | Use the URL from [step 4](#step-4). | The expected page loads and shows `<visible release check>`. |

## Step instructions

<a id="step-1"></a>

### Step 1. Confirm the deployment target

You need the target name so later steps point to the right environment.

- Open `<exact settings path>` and find `<field label>`.
  - If more than one target could apply, ask `<release owner>` which environment this release should use.
- Record the name in the worksheet cell for step 1.

<a id="step-2"></a>

### Step 2. Check your access

You need `<role>` to run the deployment in this environment.

- Sign in to `<hosting dashboard>` and open `<exact screen>`.
  - If the target is missing or you lack the required role, ask `<access owner>` for `<role>` on the target from step 1.
- Confirm that `<specific screen or permission indicator>` is visible before continuing.

<a id="step-3"></a>

### Step 3. Set the workflow's target

This setting tells the workflow where to publish.

- Open `<exact settings path or config file>`.
- Set `<field name>` to the target from step 1.
- Check that the saved value matches the worksheet.

<a id="step-4"></a>

### Step 4. Run the release workflow

This step publishes the selected release to the configured target.

- Open `<exact workflow path>`.
- Select `<branch or tag>` and confirm the target before starting the run.
- Record the release URL from `<exact location in the workflow output>` in the worksheet.
  - If the run fails, share the run link with `<role that owns the workflow>`.

<a id="step-5"></a>

### Step 5. Open the release URL

This checks that a visitor can reach the release.

- Open the URL from step 4 in a browser.
- Look for `<specific page, text, or other visible result>`.
  - If it differs, share the URL and the result you see with `<release owner>`.
