# Firebase deployment

Project: `cutroom-godfred`, account: `godfredbio2004@gmail.com`.

## Free hosted preview

Run `npm ci`, `npm run build:firebase`, then:

```powershell
firebase deploy --only hosting --project cutroom-godfred --account godfredbio2004@gmail.com
```

This build sets `VITE_PREVIEW_ONLY=true`: a visible preview notice explains that
cloud video processing is unavailable, uploads are disabled, and visitors can
follow the GitHub instructions to run locally. Firebase serves static assets only.
No Cloud Run service or billing upgrade is required for this preview.

Ordinary `npm run build` retains full local editing functionality.

## Full online editing

Before activating public uploads, implement authenticated job ownership, direct
object-storage uploads, durable processing tasks and shared output storage,
resource/retention limits and deployed transcription tests. The current worker
is single-user and local; do not expose it publicly as-is. Cloud Run requires
an open billing account linked to this project. Restore the `/api/**` Cloud Run
rewrite only after that backend exists and has been verified.

https://firebase.google.com/docs/hosting/cloud-run
