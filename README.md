# Rex BaaS Partner Documentation

Partner-facing API documentation for the Rex Banking-as-a-Service platform.
Built for [Mintlify](https://mintlify.com).

`openapi.yaml` is the source of truth for the API Reference tab; the `.mdx`
files are the guides. Changes go through pull request review before they are
published to partners.

## Structure

```
openapi.yaml           # source of truth for the API Reference tab
docs.json              # Mintlify navigation + theme config
introduction.mdx
authentication.mdx
errors.mdx
rate-limits.mdx
webhooks/
  overview.mdx
  events.mdx
  signature-verification.mdx
guides/
  going-live-checklist.mdx
  sandbox-vs-live.mdx
  virtual-vs-merchant-accounts.mdx
  service-subscriptions.mdx
  bills-payment.mdx
```

## Branding

`favicon.svg` and the `colors` in `docs.json` are placeholders — swap them
for Rex's actual brand mark/palette before publishing.

## Local preview

```bash
npm ci
npm run dev
```

Requires a free Mintlify account the first time `mintlify dev` runs
locally (device-code login in the terminal) — this is separate from
deploying the site, which needs the GitHub App connected (see below).

Never expose the local preview server to a network; bind it to localhost.

## Deploying

1. Open a pull request; Docs checks must pass and a maintainer must approve
   (see `.github/CODEOWNERS`).
2. Merge into `main`. The Mintlify GitHub App redeploys the site on pushes to
   `main`.
3. Point your domain (e.g. `developers.rexmfbank.com`) at it from the
   Mintlify dashboard's custom domain settings.

Branch protection (required pull request, approval, signed commits and 2FA),
secret scanning and push protection are configured in the repository's GitHub
settings, not in this repository's files.
