# Deploy `<system>` for the first time

By the end, you can open the released site in a browser and see the expected page.

## What you need

| What to open | What it's for | Who can help |
| --- | --- | --- |
| `<repository>` | Holds the source files and the workflow that publishes them. | `<repository owner>` |
| `<hosting dashboard>` | Shows where the site will run and who can publish it. | `<hosting account owner>` |
| `<hosting documentation>` | Shows where to find the relevant settings. | `<documentation link>` |

If you're tracking this installation, use the [deployment checklist](DEPLOYMENT_CHECKLIST.md) to record values and mark steps complete. Adjust this link to match the checklist in your project. For a guide-only output, remove this paragraph.

## Index

| Phase | Steps | What you get |
| --- | --- | --- |
| [1. Gather deployment details](#phase-1-gather-deployment-details) | 1–2 | You know where to deploy and have access. |
| [2. Set up this environment](#phase-2-set-up-this-environment) | 3 | The deployment workflow knows its target. |
| [3. Deploy and verify](#phase-3-deploy-and-verify) | 4–5 | You can open the release at its expected URL. |

## Phase 1. Gather deployment details

Confirm where the site should go and make sure you can access it before changing settings.

<a id="step-1"></a>

### Step 1. Confirm the deployment target

The target is where the workflow publishes the site, such as a test environment.

- Open `<settings path>` and find `<field label>`.
  - If more than one target could apply, ask `<release owner>` which one to use.
- Record the name in [checklist step 1](DEPLOYMENT_CHECKLIST.md#check-step-1). You have the right value when it matches the release plan.

<a id="step-2"></a>

### Step 2. Check your access

You need `<role>` to work in the target from step 1.

- Sign in to `<hosting dashboard>` and open `<exact screen>`.
- Check for `<permission indicator>`.
  - If it is missing, ask `<hosting account owner>` for `<role>` on that target.

## Phase 2. Set up this environment

Point the deployment workflow at the target you confirmed.

<a id="step-3"></a>

### Step 3. Set the workflow's target

This setting tells the workflow where to publish.

- Open `<settings screen or configuration file>`.
- Set `<field name>` to the target from step 1.
- Check that the saved value matches the name from step 1.

## Phase 3. Deploy and verify

Publish the selected release, then look at the site as a visitor would.

<a id="step-4"></a>

### Step 4. Run the release workflow

Starting the workflow publishes the selected version to the configured target.

- Open `<exact workflow path>`.
- Confirm the target and select `<branch or tag>`.
- Start the run. When it succeeds, look for the release URL in `<run summary or output field>`.
  - If the run fails, share the run link with `<workflow owner>`.

<a id="step-5"></a>

### Step 5. Open the release URL

This checks that a visitor can reach the deployed site.

- Open the URL from step 4 in a browser.
- Look for `<expected page or visible change>`.
  - If it differs, send the URL and what you see to `<release owner>`.
