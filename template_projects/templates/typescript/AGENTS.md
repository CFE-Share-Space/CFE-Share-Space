# Building a custom classifier
Read README.md first. This folder is an independent starter.
Keep the API client, annotation serialization, and task UI separate. Replace the Yes/No task; do not generate UI from workflow.tasks. Keep a versioned annotation value and document its schema for downstream analysis.
Demo mode must remain offline and must never POST to Panoptes. Live submissions require explicit configuration. Preserve the queued subject endpoint: never silently substitute a subject-set listing when the queue is empty or fails. Preserve answers on failed submissions and prevent duplicate clicks. Never automatically retry an uncertain classification POST.
Never embed passwords, client secrets, or bearer tokens in browser code, logs, fixtures, or git. OAuth client IDs are public. Use the README's verified existing public-client localhost configuration before proposing registration changes; preserve the exact callback and grant. Other callbacks must be accepted by the chosen registration. Do not copy passwords, tokens or secrets from reference projects.
Keep configuration and error messages understandable. Run the checks in README.md after editing. Do not deploy or submit real classifications during automated tests.

During user-authorized manual testing, keep working features enabled unless the user asks for a change. A successful test is not an instruction to disable submission. If asked to shut down the app, stop its server without changing feature configuration. Ask specifically for numeric project/workflow/subject-set IDs and guide the user to link the subject set to the active workflow.


When initializing a project, copy the complete template including hidden files into an independent repository. Inspect prior session settings and test records before asking for information already supplied. Ask for numeric IDs, not workflow task keys or public slugs; use read-only API checks to confirm ownership and access before involving the user in troubleshooting.

Treat authorized manual acceptance as a working app session: configure live mode and submission once authorized, and preserve them unless asked otherwise. Template demo defaults are distinct from the user's configured test app. No automatic live POSTs in tests. Do not add approval steps for routine reversible setup.

Reset answer selection after a successful classification, including when the queue repeats a subject ID. Keep the answer on failure, block automatic retries of uncertain writes, and keep the server receipt visible if the next subject cannot load. A valid answer is still required before submission; a stale visible selection with a disabled Submit button is a bug.

Complete sign-in automatically after Zooniverse authorization. Do not require token extraction, callback copying or a second Finish sign-in click. Preserve state and expiry checks. Keep implementation details in documentation rather than volunteer-facing captions.

For acceptance, retain the exact receipt ID and run scripts/verify_classification.py locally as a project editor. Credentials belong only in its local terminal prompts, never chat. Verify saved project/workflow/subject/answer and links.user against the intended account. The --verify-account flag compares to the readback account, so use the intended volunteer account or separately verify that identity. A receipt, sign-in caption or individual-record 404 alone does not prove backend ownership or absence. Keep evidence free of credentials and report local versus deployed limitations.
