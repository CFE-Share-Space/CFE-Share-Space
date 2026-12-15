# Local acceptance test and lessons — 2026-12-15

Independent TypeScript and Streamlit starter copies were tested manually against the same dedicated public, development Zooniverse project. TypeScript anonymous and signed-in paths and the Streamlit signed-in path passed. GitHub Pages was not needed. The local app and its dependencies are excluded from this repository under local_tests/; source templates continue to default to offline demo mode with live writes disabled.

## Backend evidence

| Path | Classification | Project / workflow | Subject | Saved annotation | Account |
| --- | --- | --- | --- | --- | --- |
| Anonymous | 800620170 | 36456 / 33534, version 4.7 | 127875009 | cfe, schema_version 1, answer yes | Anonymous submission |
| TypeScript OAuth | 800630163 | 36456 / 33534, version 4.7 | 127875005 | cfe, schema_version 1, answer yes | links.user 2696777 matched authenticated account tdonlon |
| Streamlit OAuth | 800693528 | 36456 / 33534, version 4.7 | 127875003 | cfe, schema_version 1, answer yes | links.user 2696777 matched authenticated account tdonlon |

Classification IDs came from server receipts. Authenticated project-scope GET requests retrieved the saved records and validated their project, workflow, subject and annotations. The signed-in record's user link matched /api/me. No automated test submitted a live classification. Local tests cover annotation validation, OAuth callback handling and backend response validation; they do not replace manual acceptance.

## Changes motivated by the test

- Ask for numeric project/workflow/subject-set IDs. Avoid ambiguous requests for a project URL or unnecessary questions about default public/development status.
- Make linking the subject set to the active workflow an explicit Project Builder step. A project can have uploaded images while the workflow still has no selectable subjects.
- Keep Yes/No controls usable in preview mode and explain why submission or sign-in is unavailable.
- Display the server receipt separately from the submitted payload. Retain the exact classification ID even after the next subject loads.
- Use the official Panoptes Python client's username/password login for local owner readback, with a hidden password prompt. Manual extraction of browser bearer tokens is unnecessary.
- Report authentication and readback as separate stages. Do not hide all failures behind a generic login error.
- Read project submissions through /api/classifications/project. The individual-record route is scoped to the creator, so it returned 404 for the anonymous submission even after successful owner login.
- Do not require completed in serialized readback: the server omits it. Validate the actual response fields and separately inspect the submitted payload.
- Keep working features enabled during an authorized manual test. Only stop servers or change enabled capabilities when requested; do not switch submission off just because one test passed.

## OAuth result

The Cosmic Canvas example's existing public client worked with:

```json
{
  "oauthClientId": "EZTV_9hbbrlVWIdHuE_wiub8vtkXJCKiay1V0HfXzpQ",
  "oauthRedirectUri": "http://localhost:3002/",
  "oauthScope": "public"
}
```

The browser request used response_type=token (implicit flow). Passwords were entered on Zooniverse, not in the classifier. State matching and expiry were retained, and the callback fragment was removed after processing. http://127.0.0.1:5174/ failed with “The redirect uri included is not valid”; changing to the documented localhost:3002 address succeeded without a new registration. Do not generalize that client to arbitrary callback URLs or infer a need to register a new client before checking the working example's configuration.

The workshop example instead used a development proxy and a password grant. Its VITE_ password variables can expose credentials to browser code/build output; this pattern was not adopted. The SJH Streamlit reference uses a separate server-side authorization-code flow. Its implementation handles callbacks automatically, but its registration and secrets are not portable. We initially mistook that flow for a requirement to register a new client; the successful Streamlit localhost test instead reused the already verified public client and implicit grant.

## Streamlit acceptance and interaction lessons

The Streamlit UI ran at http://localhost:8501/ while a loopback receiver handled the same exact http://localhost:3002/ callback used by TypeScript. Port 3002 must be free; these local servers cannot share it. No new registration or client secret was required. Treat the UI URL and OAuth callback as distinct configuration values.

Streamlit link buttons open a new tab/session. Returning a callback to a new Streamlit session loses the initiating session's OAuth state. The tested local path keeps the classifier tab alive, validates the callback in the local receiver, and delivers the result once to that original session through a polling fragment. It retains ten-minute state expiry and token expiry, clears the token fragment, and never logs callback credentials. This receiver is local development support, not a hosted callback architecture.

Early iterations required a Finish sign-in click or callback copying. These were implementation workarounds, not a Streamlit requirement, and were removed. Authentication should complete after the user's normal authorization action. The callback now attempts to close its tab after success; browser policy can prevent closing, so it displays a success message as a fallback. Avoid extra volunteer-facing implementation instructions.

Answer clicks originally reran the full Streamlit script and repeated project, workflow and subject-set requests. Moving task controls into a fragment eliminated those remote checks on answer changes. Successful submissions now advance the answer widget generation, so the next subject starts unselected even when the queue returns the same ID. Deleting the answer key alone left a stale visible selection. Failed/uncertain submissions preserve the answer and block automatic retries.

Move retained receipts before queue/resource requests that can stop page rendering. A successful classification must remain inspectable even when the next queue is empty or errors. Separate saved receipts from local payload previews; neither a preview nor a sign-in caption substitutes for backend readback.

Classification 800693528 was independently retrieved through the project-owner API after the user's Streamlit submission. Its saved answer was yes and its user link matched account tdonlon, the same identity verified in the earlier TypeScript test. Selected evidence was saved locally as ignored readback-evidence-800693528.json. Passwords were entered only in the official local helper's terminal prompts.

## Agent handoff lessons

- Inspect earlier settings and actual reference code before asking the user to register OAuth clients or supply already-known IDs. Framework changes do not establish a registration requirement.
- Ask specifically for numeric project, workflow and subject-set IDs. Explicitly guide the Builder subject-set/workflow linkage.
- Once a dedicated live test is authorized, make the copied app functional and preserve its settings. Template demo defaults are distinct from the user's enabled test app.
- Verify slow/stale UI behavior with interaction tests, including request counts, empty selection after success, and retained answers after failure. Test fixtures should never send real classifications.
- Verify the receipt ID in the backend and compare links.user with the intended account before declaring OAuth/classification acceptance complete. Separate login, authorization, retrieval and annotation validation failures.
- Record the tested environment, callback and grant, and keep unverified hosting behavior explicit. Stop servers when asked without silently disabling features.

## Remaining scope

These tests prove local TypeScript anonymous/OAuth and local Streamlit OAuth subject loading, manual submissions, backend readback and user association. They do not establish hosted deployment, arbitrary redirect registrations, staging, multi-replica callback delivery, token refresh/revocation, or PKCE/token-endpoint CORS. The retained Streamlit server authorization-code path has not passed manual session-continuity acceptance. Browser-specific automatic callback-tab closing also needs validation on each target browser.

Sources: [Panoptes OAuth configuration](https://github.com/zooniverse/Panoptes/blob/master/config/initializers/doorkeeper.rb), [classification policy](https://github.com/zooniverse/Panoptes/blob/master/app/policies/classification_policy.rb), [classification serializer](https://github.com/zooniverse/Panoptes/blob/master/app/serializers/classification_serializer.rb), [official Python client login](https://panoptes-python-client.readthedocs.io/en/latest/user_guide.html#tutorial-creating-a-new-project), [Vite environment variables](https://vite.dev/guide/env-and-mode#env-variables), [Streamlit link-button behavior](https://docs.streamlit.io/develop/api-reference/widgets/st.link_button), [Streamlit fragments](https://docs.streamlit.io/develop/api-reference/execution-flow/st.fragment), [browser window-closing rules](https://developer.mozilla.org/en-US/docs/Web/API/Window/close). Local references: initial_examples/cosmic-canvas/app.js and initial_examples/SJH_IFE_time-distance/app4_time-distance.py.
