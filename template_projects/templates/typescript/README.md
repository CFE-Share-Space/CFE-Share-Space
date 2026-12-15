# TypeScript + Vite CFE starter

An independently copyable starter for an existing Zooniverse Panoptes project. Starts with an offline image and a Yes/No task, with no Skip action.

## Run locally

Requires Node 22.12+ (or a current Node LTS) and npm.

```sh
npm install
npm run dev
```

Open **http://localhost:3002/**. Vite uses a fixed port and stops if it is occupied, keeping the OAuth callback stable. Edit `config.example.json` for your copied project. All configuration is public and bundled into the site; never add secrets. `npm run build` type-checks and creates `dist/`; `npm run preview` serves that build. `npm test` runs offline annotation and OAuth callback tests. `python3 -m unittest discover -s scripts -p 'test_*.py'` checks readback validation without credentials or API requests.

## Connect to Panoptes

Keep mode=demo to work offline: all connection indicators explicitly identify fixtures, and answers never leave the app. In mode=live set environment (production or staging), **numeric projectId and workflowId as strings** (not a project URL). Optionally set subjectSetId to check that resource; it does not constrain the workflow queue. Live failures are shown as failures, never disguised as fixture success. The workflow must belong to your project and have suitable queued subjects.

Before connecting, open your workflow in Zooniverse Project Builder, attach the uploaded subject set to the workflow, and save. Confirm the workflow is active. Uploading images into a project subject set is not enough: that set must be linked to the workflow. Setting subjectSetId in this app only checks access; it does not create the link.

Leave allowLiveSubmission=false to preview: Yes/No selection remains available while Submit is disabled. Set it to true when ready to submit actual classifications to the dedicated test workflow. Keep it enabled during ongoing manual testing unless you choose to disable it. Yes/No produces `[{"task":"cfe","value":{"schema_version":1,"answer":"yes"}}]`. This custom task key is independent of workflow task definitions. Downstream analysis must understand this schema. The fetched workflow version is included in metadata.

## Test Zooniverse login locally

GitHub Pages is not required. In live mode, set these public fields in config.example.json:

```json
{
  "oauthClientId": "EZTV_9hbbrlVWIdHuE_wiub8vtkXJCKiay1V0HfXzpQ",
  "oauthRedirectUri": "http://localhost:3002/",
  "oauthScope": "public"
}
```

These are the existing Cosmic Canvas public client and exact callback that passed manual login and account-linked classification on 2026-12-15. Edit these fields in the full config, preserving your project/workflow IDs and mode. This is a tested local configuration, not a claim that this client supports arbitrary deployments or staging. Start npm run dev, open http://localhost:3002/ and click Sign in with Zooniverse. Enter your credentials only on Zooniverse, complete authorization and return to the same tab. The connection list displays your username. Submit once and inspect the receipt's user link; use backend readback below for independent verification.

Use **localhost**, not 127.0.0.1: Panoptes permits HTTP OAuth callbacks on localhost/local.zooniverse.org, whereas HTTP 127.0.0.1 was rejected in the test. Preserve hostname, port, path and trailing slash. If a redirect error persists at the exact tested URL, confirm the existing registration with Zooniverse before creating a new one. Merely reaching its login page does not validate the callback. Password-grant examples using VITE_ password variables are not a safe substitute: those values are exposed to browser code/builds.

Sign-out clears this app's tab session, not Zooniverse's own login. Expired tokens require signing in again. The offline demo disables sign-in with an explanation; an empty OAuth configuration in live mode leaves classification anonymous. No client secret belongs in this browser app.

## Verify a saved classification

After a manual submission, retain the classification ID from **Last server receipt**. The receipt is separate from the payload preview. To read the exact saved record, install the official Python client in a local virtual environment (Python 3.11+):

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install panoptes-client
python scripts/verify_classification.py CLASSIFICATION_ID --answer yes
```

Replace CLASSIFICATION_ID with the numeric receipt ID and choose the answer you submitted. Add `--verify-account` for a signed-in submission to check that links.user matches the account used for readback. Omit it for an anonymous submission. This flag compares the saved user to the readback account; use the intended volunteer account with project edit access, or separately compare the saved user ID to that volunteer's verified identity. The script prompts locally for your username and hidden password; no credentials belong in chat, config, browser bundles or command arguments. It uses the configured environment/project/workflow and saves a gitignored readback-evidence-ID.json. Use a project-owner/editor account. Custom tasks require adapting the helper's starter annotation validation.

Readback uses /api/classifications/project, which allows project editors to retrieve volunteer and anonymous records. A direct /api/classifications/ID lookup can return 404 for an anonymous record even after successful owner login. The backend omits completed from its serialized response; its absence is not a login or validation failure. Verify saved annotations and links rather than assuming every submitted field is returned.

## Customize with an agent

Copy the whole template, including hidden files, into its own repository and initialize Git. Read AGENTS.md. Reuse configuration already supplied in the session, and keep a configured live test app fully functional unless the user requests preview-only operation. Replace the Yes/No controls in src/main.ts and the annotation serializer in src/core.ts. HTTP transport and payload construction live in that core module; OAuth lives in src/auth.ts. Keep a versioned annotation schema and a representative offline fixture. Image subjects are supported; add a viewer for other media. Preserve answer validation and failed-submission state.

Suggested prompt: “Read README.md and AGENTS.md. Replace Yes/No with [task], using [media] and storing [versioned schema]. Preserve demo mode, separate transport/auth/task code, and test locally without submitting real classifications.”

## Deploy

Copy this folder, including `.github`, to the root of a new GitHub repository. Commit the generated package-lock.json. In Settings → Pages select GitHub Actions as the source, then push to main. The included workflow tests, builds, uploads dist and deploys Pages. Relative build paths support repository Pages URLs. The workflow assumes this folder is the repository root, not nested in this collection.

For OAuth, configure the exact final Pages URL including its repository path/trailing slash. Confirm an implicit-flow public client with Zooniverse; no secret belongs here. The tested localhost callback above can be used without a new registration; the deployed URL must separately be accepted by the chosen registration. Sign-in remains unavailable until client ID and redirect URI are configured. Anonymous classification remains available.

## Validate

Run the checks above, then manually verify offline Yes/No and payload preview. In a dedicated live test workflow verify connection success/failure, optional subject set, anonymous/sign-in behavior, preview-only mode and empty queues. Test failed submissions and confirm answers remain available. A timeout can mean the server accepted the answer: inspect records before retrying. No automatic POST retries, durable drafts or deduplication are provided. OAuth and live writes need deployment-specific acceptance testing.

New starter code/documentation: CC BY 4.0, attribution to CFE template contributors. Reference projects and dependencies retain their own licenses. Official API reference: https://zooniverse.github.io/panoptes/

Prior dependency audit (2026-11-17) reported picomatch advisory GHSA-fc5q-39xc-vjpf through Vite development tooling. Recheck npm audit for current status before deployment. Keep the development server local; the static production bundle does not include that tooling.
