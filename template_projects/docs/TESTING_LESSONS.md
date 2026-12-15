# Local acceptance test and lessons — 2026-12-15

An independent TypeScript starter copy was tested manually against a dedicated public, development Zooniverse project. Both anonymous and signed-in classification paths passed. GitHub Pages was not needed. The local app and its dependencies are excluded from this repository under local_tests/; source templates continue to default to offline demo mode with live writes disabled.

## Backend evidence

| Path | Classification | Project / workflow | Subject | Saved annotation | Account |
| --- | --- | --- | --- | --- | --- |
| Anonymous | 800620170 | 36456 / 33534, version 4.7 | 127875009 | cfe, schema_version 1, answer yes | Anonymous submission |
| Browser OAuth | 800630163 | 36456 / 33534, version 4.7 | 127875005 | cfe, schema_version 1, answer yes | links.user 2696777 matched authenticated account tdonlon |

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

The workshop example instead used a development proxy and a password grant. Its VITE_ password variables can expose credentials to browser code/build output; this pattern was not adopted. The Streamlit example uses a separate server-side authorization-code flow and does not inherit this browser result.

## Remaining scope

This proves the tested TypeScript localhost setup, live image loading, anonymous and signed-in POSTs, backend readback and user association. It does not establish hosted deployment behavior, arbitrary redirect registrations, staging credentials, Streamlit OAuth continuity, token refresh/revocation, or PKCE/token-endpoint CORS. Those remain separate validation tasks.

Sources: [Panoptes OAuth configuration](https://github.com/zooniverse/Panoptes/blob/master/config/initializers/doorkeeper.rb), [classification policy](https://github.com/zooniverse/Panoptes/blob/master/app/policies/classification_policy.rb), [classification serializer](https://github.com/zooniverse/Panoptes/blob/master/app/serializers/classification_serializer.rb), [official Python client login](https://panoptes-python-client.readthedocs.io/en/latest/user_guide.html#tutorial-creating-a-new-project), [Vite environment variables](https://vite.dev/guide/env-and-mode#env-variables). Local reference: initial_examples/cosmic-canvas/app.js.
