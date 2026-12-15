# Zooniverse custom front end starters

Two independent starters for external classifiers connected to existing Panoptes projects, workflows, and uploaded subjects:

- [TypeScript + Vite](templates/typescript/README.md): static browser app, GitHub Pages.
- [Python + Streamlit](templates/python/README.md): server-hosted Python app, Streamlit Community Cloud.

Both start offline with a local image and Yes/No task. Connection indicators distinguish demo fixtures from actual successful requests. Live mode reports connection failures and never silently substitutes fixture data. There is no Skip action.

Read [the setup guide](docs/SETUP.md), [agent implementation guide](docs/AGENT_GUIDE.md), [architecture and annotation contract](docs/ARCHITECTURE.md), and [roadmap](docs/ROADMAP.md).

Copy either template folder into its own repository. Its instructions and configuration travel with it. The original reference clones are kept locally outside this published collection; their existing licenses remain applicable. Reference sources are described in the architecture guide.

These starters do not create Panoptes projects or upload subjects. No real classification is sent until you choose live mode and explicitly enable submission. Both READMEs include verified localhost OAuth using the same existing public client, without a new registration or secret. TypeScript uses localhost:3002 for its UI/callback; Streamlit uses localhost:8501 for the UI and a loopback callback on port 3002. Hosted callbacks require separate configuration and validation.

New starter code and documentation are licensed under [CC BY 4.0](LICENSE). Dependencies and reference projects retain their own licenses.

## Tested local path

The TypeScript starter passed manual subject loading, anonymous and OAuth-authenticated classification, backend readback and account checks at http://localhost:3002/. The Streamlit starter passed queued-subject loading, OAuth-authenticated classification and the same backend/account checks with its UI at http://localhost:8501/. See [the acceptance record and lessons](docs/TESTING_LESSONS.md) and [agent workflow](docs/AGENT_GUIDE.md). Hosted deployment and the Streamlit authorization-code path remain unverified.
