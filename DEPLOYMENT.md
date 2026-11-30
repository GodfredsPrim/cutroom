# Firebase deployment

The frontend is configured for Firebase Hosting. `/api/**` routes to a future
`cutroom-api` Cloud Run service in `europe-west1`. Do not deploy this configuration
until that backend exists and has been tested; a static-only deployment does not
provide video editing.

## Current blocker

Cloud Run requires an open billing account linked to the Firebase project.
The checked Google Cloud accounts have no open billing account available.
No billing account has been linked or reopened by this project.

## Backend readiness

The current backend is a local single-user worker. Before public deployment:

- Replace local job metadata and output files with durable shared storage.
- Use authenticated job ownership and authenticated download access.
- Upload large videos directly to object storage; avoid proxying 500 MB through Hosting.
- Run processing in durable tasks/jobs rather than a background thread after a request.
- Limit duration, dimensions, processing time, storage retention and per-user usage.
- Install the Linux Auto-Editor executable and FFmpeg in the worker image.
- Use the runtime Python interpreter for caption subprocesses.
- Test actual speech transcription, failure recovery and deployed output playback.

Firebase Hosting and Cloud Run documentation:
https://firebase.google.com/docs/hosting/cloud-run

Once these checks pass, build with `npm ci` and `npm run build`, then deploy with
`firebase deploy --only hosting --project <project-id> --account <account>`.
