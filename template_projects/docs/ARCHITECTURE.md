# Architecture and data contract

Each template separates HTTP transport and classification serialization (`core.ts` / `core.py`), OAuth (`auth.ts` / `auth.py`), and task UI (`main.ts` / `app.py`). Configuration chooses offline demo or live Panoptes. No workflow-task renderer is required.

Live sequence: read project → read workflow and its actual version → optionally check subject set → request one queued subject → display media → collect Yes/No → submit → request next subject. Errors retain the current answer. Successful submission clears the selection before the next subject, including when the queue repeats a subject ID. In Streamlit, task fragments keep answer-only reruns from repeating remote connection checks. A successful POST is never repeated merely because fetching the next subject failed. Only basic image rendering ships; other media need a viewer.

The starter annotation is:

```json
[{"task":"cfe","value":{"schema_version":1,"answer":"yes"}}]
```

`answer` is `yes` or `no`. Replace this value structure with your own documented JSON schema; increment schema_version when interpretation changes. The task key does not need a corresponding workflow task definition. Backend storage does not imply compatibility with built-in aggregation or exports that assume standard task formats. Validate your downstream analysis.

Classification metadata includes the fetched workflow version, start/end timestamps, client identification, language and timezone offset. Links identify the project, workflow and current subject. No project/workflow/subject creation is performed. Demo payloads use fixture IDs and must never be uploaded.

## Authentication limits

Anonymous access is the default. The browser starter implements the implicit redirect flow used by Cosmic Canvas, with state verification, fragment removal and expiring tab-scoped token storage. This flow passed manual browser login and account-linked classification at http://localhost:3002/ using the existing Cosmic Canvas public client. Other callbacks and production deployment require their own validation. Authorization code with PKCE is the preferred future direction once Panoptes support and token-endpoint CORS are verified. Browser storage is accessible to script: avoid untrusted scripts and HTML injection.

The Python starter supports the tested implicit-localhost flow: UI at localhost:8501, a loopback-only receiver on port 3002, and the same existing public client/exact localhost:3002 callback as TypeScript. No new registration or client secret is required for that local path. The receiver validates ten-minute state, token type and expiry, clears the callback fragment, rejects repeat delivery, and passes the token once to the initiating Streamlit session. A polling fragment completes login automatically; the callback attempts to close its tab and shows a fallback message if blocked. Tokens remain in process/session memory, expire, and are cleared locally at logout. The callback port must be free.

This receiver is unsuitable for a remote Streamlit host: a volunteer's localhost cannot reach that host. The retained authorization-code option exchanges codes server-side with a secret from Streamlit secrets, but session-bound state can be lost across redirects. That flow remains unverified for deployment and must fail closed rather than omit state checks. Reuse/inspect an existing supported client before requesting registration changes. A local acceptance result does not establish arbitrary callbacks, staging, hosted session continuity or multiple replicas. Neither starter implements token refresh or server-side revocation. A logout clears local credentials; it does not sign the volunteer out of Zooniverse itself.

## Sources and reference assessment

- [Official Panoptes API reference](https://zooniverse.github.io/panoptes/): endpoints, classification metadata, custom task/value annotations and OAuth application requirements. Consulted 2026-11-17.
- Workshop clone: basic project/workflow configuration and API separation; development-proxy/password sign-in intentionally replaced.
- Cosmic Canvas clone: queue, static hosting, implicit OAuth and classification lifecycle. Its README's authorization-code claim differs from its actual implicit implementation. The checked-out branch uses JavaScript/jQuery.
- SJH time-distance clone: Streamlit lifecycle and server-side OAuth. Task-specific plotting dependencies and hard-coded workflow version were removed.

No source passwords, tokens, client secrets or project-specific task code are redistributed in the starters.


## Receipt and readback

Both UIs retain the server response separately from the submitted payload so the classification ID is available for exact readback. Streamlit renders the receipt before queue requests that can stop the page, preserving it when the next subject cannot load. The optional scripts/verify_classification.py helper in each copy uses official local Python-client login and the project-scoped GET route. It checks project/workflow links, the starter annotation schema, optional expected answer and optional links.user against /api/me. A public browser token does not imply classification-read scope. The --verify-account flag compares the saved user with the account used for readback; use the intended volunteer account with project edit access or separately verify the expected volunteer ID. The backend serializer omits completed; the helper does not invent this flag. Evidence files contain selected record fields only and are gitignored.
