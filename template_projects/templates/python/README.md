# Python + Streamlit CFE starter

An independently copyable starter for an existing Zooniverse Panoptes project. Starts with an offline image and a Yes/No task, with no Skip action.

## Run locally

Requires Python 3.11+.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the localhost URL printed by Streamlit. Copy `config.example.json` to `config.local.json` for local settings, or edit the example for your copied project. `config.local.json` takes precedence and is ignored by git. Run `python -m unittest discover -s tests` for local contract tests.

## Connect to Panoptes

Keep mode=demo to work offline: all connection indicators explicitly identify fixtures, and answers never leave the app. In mode=live set environment (production or staging), **numeric projectId and workflowId as strings** (not a project URL). Optionally set subjectSetId to check that resource; it does not constrain the workflow queue. Live failures are shown as failures, never disguised as fixture success. The workflow must belong to your project and have suitable queued subjects.

Before connecting, open your workflow in Zooniverse Project Builder, attach the uploaded subject set to the workflow, and save. Confirm the workflow is active. Uploading images into a project subject set is not enough: that set must be linked to the workflow. Setting subjectSetId in this app only checks access; it does not create the link.

Leave allowLiveSubmission=false to preview: Yes/No selection remains available while Submit is disabled. Set it to true when ready to submit actual classifications to the dedicated test workflow. Keep it enabled during ongoing manual testing unless you choose to disable it. Yes/No produces `[{"task":"cfe","value":{"schema_version":1,"answer":"yes"}}]`. This custom task key is independent of workflow task definitions. Downstream analysis must understand this schema. The fetched workflow version is included in metadata.

## Test Zooniverse login locally

The default public OAuth settings reuse the existing Cosmic Canvas client and callback that passed the TypeScript and Streamlit localhost tests. No new registration or client secret is needed for this tested local path. In your local config use:

```json
{
  "oauthFlow": "implicit-localhost",
  "oauthClientId": "EZTV_9hbbrlVWIdHuE_wiub8vtkXJCKiay1V0HfXzpQ",
  "oauthRedirectUri": "http://localhost:3002/",
  "oauthScope": "public"
}
```

Preserve the rest of your configuration, including numeric project/workflow IDs, mode=live and allowLiveSubmission=true when authorized to test submissions. Open Streamlit at **http://localhost:8501/**. Its local callback receiver binds only to 127.0.0.1:3002; the registered browser callback must still be **http://localhost:3002/**, including the trailing slash. Port 3002 must be free: stop a TypeScript app using it before starting Streamlit login. Do not change the callback to port 8501 or to 127.0.0.1.

Click Sign in with Zooniverse once. Enter credentials only on Zooniverse in the linked tab. The receiver validates state and token expiry, removes the token fragment, accepts the result once, and closes the callback tab after success. A polling Streamlit fragment completes login in the original tab automatically; no Finish sign-in button or callback/token copying is required. If browser policy prevents closing the tab, a success message remains. Sign-out clears local credentials; expired tokens require signing in again. Setting oauthClientId to an empty string leaves live classification anonymous. Demo mode remains offline and never starts OAuth.

This receiver requires a local Python server on the volunteer's own machine. It does not work as a Streamlit Community Cloud callback: localhost there refers to the volunteer's machine rather than the hosted server. Other callbacks, clients and staging require independent validation. The existing authorization-code implementation remains as an explicit oauthFlow=authorization-code option (also the fallback for old configs without oauthFlow); it requires server secrets and has not passed hosted/session-continuity acceptance. Do not infer hosted readiness from localhost success.

On 2026-12-15 the independent Streamlit test copy passed manual OAuth login, real queued-subject rendering, classification submission and project-owner backend readback. Classification 800693528 stored answer yes for subject 127875003; links.user 2696777 matched authenticated account tdonlon.

## Verify a saved classification

After a manual submission, retain the classification ID from **Last server receipt**. The receipt is separate from the payload preview. To read the exact saved record, install the official Python client in a local virtual environment (Python 3.11+):

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install panoptes-client
python scripts/verify_classification.py CLASSIFICATION_ID --answer yes
```

Replace CLASSIFICATION_ID with the numeric receipt ID and choose the answer you submitted. Add `--verify-account` for a signed-in submission to check that links.user matches the account used for readback. Omit it for an anonymous submission. This flag compares the saved user to the readback account; use the intended volunteer account with project edit access or separately compare the saved user ID to that volunteer's verified identity. The script prompts locally for your username and hidden password; no credentials belong in chat, config, browser bundles or command arguments. It uses the configured environment/project/workflow and saves a gitignored readback-evidence-ID.json. Use a project-owner/editor account. Custom tasks require adapting the helper's starter annotation validation.

Readback uses /api/classifications/project, which allows project editors to retrieve volunteer and anonymous records. A direct /api/classifications/ID lookup can return 404 for an anonymous record even after successful owner login. The backend omits completed from its serialized response; its absence is not a login or validation failure. Verify saved annotations and links rather than assuming every submitted field is returned.

## Customize with an agent

Read AGENTS.md. Replace the Yes/No controls in app.py and the annotation serializer in core.py. HTTP transport and payload construction live in that core module; OAuth lives in auth.py. Keep a versioned annotation schema and a representative offline fixture. Image subjects are supported; add a viewer for other media. Preserve answer validation and failed-submission state.

Suggested prompt: “Read README.md and AGENTS.md. Replace Yes/No with [task], using [media] and storing [versioned schema]. Preserve demo mode, separate transport/auth/task code, and test locally without submitting real classifications.”

## Deploy

Copy this folder to the root of a new GitHub repository. Commit public deployment settings in config.example.json (config.local.json is ignored). In Streamlit Community Cloud create an app from that repository, select app.py as entrypoint and Python 3.11 or 3.12. The host installs requirements.txt. Anonymous operation does not require secrets.

Do not deploy the implicit-localhost callback as hosted OAuth. For the unverified server authorization-code option, set oauthFlow=authorization-code and configure the client's actual ID, approved scope and exact final https://…streamlit.app/ callback. Inspect the existing registration and reference-app configuration first; a different frontend framework alone does not require a new client. If necessary, ask its owner/Zooniverse to confirm the callback and supported grant. Put any required secret only in Settings → Secrets using .streamlit/secrets.toml.example (locally, .streamlit/secrets.toml). Streamlit redirects can create a new session and fail OAuth state validation; do not remove that check. Complete hosted login/logout, state continuity and classification/account readback acceptance before recommending authenticated deployment.

## Validate

Run the checks above, then manually verify offline Yes/No and payload preview. Answer changes use a task fragment and do not repeat API connection checks. Successful submission clears selection for the next subject, even if the queue returns the same subject ID. Failed/uncertain submissions preserve answers and block automatic retries. Receipts remain visible if the next queue fetch fails or returns no subjects. In a dedicated live test workflow verify connection success/failure, optional subject set, anonymous/sign-in behavior, preview-only mode and empty queues. Test failed submissions and confirm answers remain available. A timeout can mean the server accepted the answer: inspect records before retrying. No automatic POST retries, durable drafts or deduplication are provided. OAuth and live writes need deployment-specific acceptance testing.

New starter code/documentation: CC BY 4.0, attribution to CFE template contributors. Reference projects and dependencies retain their own licenses. Official API reference: https://zooniverse.github.io/panoptes/
