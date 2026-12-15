# Setup and workshop path

## Start an independent app

Copy the full TypeScript or Python template, including hidden files, into its own repository and initialize Git. Follow its README to install dependencies and launch the offline demo. The image, connection labels and demo receipt are fixtures; verify live access separately. Source templates default to demo mode with live writes disabled. Once the user authorizes a dedicated live test, configure that app fully and keep its working features enabled.

## Prepare Zooniverse and obtain IDs

1. In [Zooniverse Project Builder](https://www.zooniverse.org/lab), open or create a dedicated test project. Add a simple workflow and upload a few disposable images into a subject set. These templates connect to existing resources; they do not create projects or upload subjects.
2. Record the **numeric project ID**, **workflow ID** and **subject-set ID**, plus production/staging. Open the corresponding project, workflow and subject-set views in Builder and inspect their resource IDs in the address or the browser Network panel's Panoptes requests. A public project slug, workflow task key such as T0, subject ID and subject-set ID are not interchangeable. If only a project link is known, have the agent resolve it with read-only API access and report available workflows/sets; do not guess IDs.
3. Open the workflow, attach the uploaded subject set, save and confirm the workflow is active. Uploading subjects into the project alone does not populate the workflow queue. Supply those IDs as strings in the CFE config. subjectSetId checks the resource but does not create this link or filter the queue.
4. Set environment and mode=live. Check project access, workflow ownership, optional subject set and a real queued image. Use public access first; only investigate privacy/permissions if the response requires it. Live errors must stay visible, with no fixture fallback.
5. For an authorized classification test, set allowLiveSubmission=true in the copied app. If the user specifically requests preview-only operation, leave it false; answer selection still works. Submission is available after a valid answer is selected. Preserve the enabled setting through acceptance and later sessions unless the user requests a change.

## Use the verified localhost OAuth path

Both starters reused the same existing public client without new registration:

```json
{
  "oauthClientId": "EZTV_9hbbrlVWIdHuE_wiub8vtkXJCKiay1V0HfXzpQ",
  "oauthRedirectUri": "http://localhost:3002/",
  "oauthScope": "public"
}
```

TypeScript: put these public fields into the full config, run npm run dev and open **http://localhost:3002/**. Login uses response_type=token and returns to the same browser tab.

Streamlit: use the README's **oauthFlow=implicit-localhost**, start the local Python server and open **http://localhost:8501/**. The OAuth receiver uses **http://localhost:3002/**. Keep port 3002 free, including stopping a TypeScript server before testing Streamlit login. One sign-in click opens Zooniverse, and the original Streamlit tab completes automatically after authorization. The callback attempts to close its tab. No client secret, manual callback copying or Finish sign-in step is needed.

The exact callback matters: preserve hostname, port, path and trailing slash. HTTP 127.0.0.1 was rejected in the TypeScript test. Reaching the login page is not proof that the redirect is accepted. Before asking for registration changes, inspect the working settings and actual grant.

For a deployed URL or staging, independently verify the chosen client's supported grant, approved callback and scopes. Localhost support does not establish hosted support. A hosted Python server cannot use the volunteer's localhost as its receiver. The optional Streamlit authorization-code flow and its cross-session behavior remain unverified; follow its README rather than assuming a client secret solves session continuity. Confirm existing registrations first and request changes only when evidence shows they are needed.

## Submit and verify persistence

Select Yes/No and submit once through the app. The next subject should have no preselected answer; answer changes should not run remote connection checks. Retain the classification ID in **Last server receipt**, even if the next queue is empty.

In a local terminal use the copied project's scripts/verify_classification.py with that ID, the submitted --answer, and --verify-account for a submission made by the same account used for readback. The README gives environment setup commands. Use a project owner/editor account and enter credentials only at the local prompts. No passwords or bearer tokens belong in chat.

The helper reads /api/classifications/project and validates the exact ID, links and starter annotation schema. It saves an ignored readback-evidence-ID.json. A signed-in test passes when links.user matches the intended account, not merely when the app displays Signed in. Adapt validation when replacing the starter schema. Record the result and keep the working app enabled.

Customize the task and repeat the meaningful offline and manual checks. Deploy using the selected README, then repeat acceptance at the final URL; localhost acceptance alone does not prove deployment readiness.

## Troubleshooting

- Missing resource or 401/403: check numeric IDs, environment, permissions, grant and scopes. Distinguish account login from API authorization.
- Empty queue: first confirm the set is attached to the active workflow; then check retirement and whether the volunteer classified the available subjects. Do not substitute a subject-set listing.
- Submit disabled: select an answer, check allowLiveSubmission and any uncertain-outcome warning. A warning requires backend inspection before retrying, not an automatic reset.
- Slow answer clicks: look for full Streamlit reruns making API calls. Keep answer controls in a fragment and test that answer changes make no remote requests.
- Stale answer on a new subject: reset the widget identity after success, including when a queue repeats a subject ID; keep failed answers intact.
- OAuth redirect failure: verify the exact tested localhost callback before proposing new registration. For Streamlit, distinguish the UI port from the callback port.
- Streamlit state failure: a new tab/redirect can create a new session. Preserve state verification and original-session delivery. Do not require manual token copying or silently accept mismatched state.
- Backend direct-record 404: use the project-scoped classification route as a project editor. An anonymous or other volunteer's record may not be accessible through /api/classifications/ID.
- Missing completed in readback: the backend serializer omits it. Check the submitted payload separately and verify the actual saved fields.
- Failed/timeout POST: retain the answer and inspect records before retrying. No automatic POST retries or durable deduplication are provided.

See [the agent workflow](AGENT_GUIDE.md) and [the acceptance evidence and lessons](TESTING_LESSONS.md).
