# Building with a coding agent

Start from a complete template copy, prove that its demo works, connect it to a dedicated Zooniverse test workflow, then customize the task. The TypeScript and Streamlit starters have both passed local OAuth, real subject loading, manual classification and backend/account readback. See [the acceptance evidence](TESTING_LESSONS.md). Hosted authentication remains a separate test.

## Initialize a project

Read this guide and the selected template's README.md and AGENTS.md. Copy the entire template, including hidden files, into an independent repository and initialize Git there. Use a separate working directory; do not develop the user's app in the distributed starter. Reference clones and local test environments are not part of the published templates. Keep each copied app independently runnable.

Install dependencies in an isolated environment and run the documented offline checks. Launch the demo and verify its image, answer controls and payload. A rendered fixture is not evidence of a live API connection. Distributed starters remain offline with live writes disabled; an authorized user's configured test copy should be fully functional.

Before asking for configuration, inspect the current workspace and prior acceptance records for already supplied project IDs, environment and known OAuth settings. Reuse a dedicated test project when the session authorizes it. Never search for or copy private credentials from reference projects.

## Specify the task

Example implementation prompt:

> Read README.md and AGENTS.md. Replace Yes/No with [task]. Subjects contain [media and metadata]. Volunteers should [interaction and completion conditions]. Store [versioned JSON schema, coordinate system and units]. Preserve offline demo mode, separate transport/auth/task code, and check locally with fixtures/mocks. Do not submit classifications from automated tests. Keep the configured app's working features enabled unless I ask otherwise.

Specify valid answers, whether empty answers are meaningful, media dimensions, coordinate conventions, multiple frames, keyboard/accessibility needs and downstream analysis. Keep the annotation schema versioned. Fetch the real workflow version; do not copy a reference app's version or generate the custom UI from workflow.tasks. Add only the viewer and task dependencies this project needs.

## Connect the user's Zooniverse project

Ask for missing **numeric project ID, workflow ID and subject-set ID**, rather than an ambiguous project URL. A project link is useful context but does not identify its workflow. Read [setup](SETUP.md) for where to obtain IDs. Confirm environment and workflow ownership through read-only API calls. Try public access first; do not ask users to resolve default project visibility/development questions before evidence requires it.

The user must attach the uploaded subject set to the active workflow in Project Builder and save. Setting subjectSetId in the CFE only checks access; it neither links nor filters subjects. Preserve the queued-subject endpoint; an empty queue is not permission to use a general subject listing or fixture. Diagnose linkage, activation, retirement and prior classifications.

Once manual testing on a dedicated workflow is authorized, set the test copy to live mode and enable submission. Do not repeatedly ask for approval already given. Keep sign-in, answer controls and submission available throughout the session. Never disable submission after a successful test. If asked to stop the app, stop the server without rewriting feature settings. Preview-only mode is an explicit user choice; answers should still be selectable there.

## Configure OAuth from evidence

Inspect the selected README and working reference implementation before proposing a new registration. Check the actual grant, client ID, exact callback and environment. The TypeScript and Streamlit local tests reused the existing Cosmic Canvas **public** client with scope public and callback **http://localhost:3002/**; neither required a new registration or secret. Reaching Zooniverse's login page alone does not prove callback acceptance.

TypeScript runs its app at that callback. Streamlit runs its UI at http://localhost:8501/ and uses a separate loopback callback on port 3002. These are different URLs with different purposes. Port 3002 cannot be occupied by both apps at once. Preserve localhost, port, path and trailing slash; substituting 127.0.0.1 failed the TypeScript OAuth test.

Streamlit's tested implicit-localhost flow retains the original classifier session, validates state and expiry, and completes automatically. Do not add a Finish sign-in button, ask users to paste callback URLs/tokens, or remove state checks to get around session resets. The callback attempts to close its tab after success, with a message if the browser blocks closing. Keep volunteer-facing text concise; implementation explanations belong in documentation.

Local success does not establish deployed callbacks or staging. A hosted Streamlit server cannot receive a volunteer's localhost redirect. The retained authorization-code option needs its own supported grant/callback and server-only secret, and its session continuity remains unverified. Confirm an existing registration with its owner/Zooniverse before concluding that a new one is necessary. The SJH reference demonstrates automatic code handling, but its client/secret and callback assumptions are not portable credentials.

## Preserve interaction state and responsiveness

A radio click should not trigger remote project/workflow checks. In Streamlit, keep task controls in a fragment; reserve full reruns and queue requests for transitions such as successful submission or authentication. Clear the previous answer after success before rendering the next subject, even when the queue returns the same subject ID. Preserve the answer on failure. Test the visible selection and Submit state together; removing a session-state key alone may leave a stale widget selection.

Keep the server receipt visible before requests that can stop rendering. An empty next queue or failed subject load must not hide the accepted classification ID or trigger another POST. Never automatically retry a timeout: the server may already have accepted it. Provide an explicit check-before-retry recovery path.

## Verify acceptance and hand off

Automated tests use fixtures/mocks (and loopback callback tests), never live classification POSTs. Test demo isolation, grant/state/expiry validation, callback replay, answer-only interactions, success reset, failure preservation and receipt visibility after queue exhaustion. Use the checks documented in the selected README and record their actual results.

For manual acceptance, have the user sign in and submit through the CFE. Keep the exact server receipt ID. Run scripts/verify_classification.py locally using a project owner/editor account; credentials go only into its terminal prompts, with the password hidden. Do not collect passwords in chat, command arguments, browser variables or logs, and do not ask users to extract bearer tokens.

Read the exact record through /api/classifications/project and check project, workflow, subject, schema and saved answer. With --verify-account, compare links.user against /api/me. If a different project editor performs readback, separately compare the saved user ID to the intended volunteer's verified identity; the flag compares to the readback account. A receipt or payload preview alone does not prove ownership or backend persistence. A direct-record 404 does not prove absence, and missing completed in the serialized record is normal. Diagnose login, authorization, account lookup and readback separately.

Record acceptance evidence without credentials. State precisely what was tested (local/deployed, environment, grant, anonymous/signed in) and what remains pending. Preserve the functioning app and its settings for the user's next test.
