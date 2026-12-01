# Billraklo web application

The Next.js application provides the public landing page, authentication, dashboard, client management, bill upload and review, purchase reports, and Meta WhatsApp webhook handling.

See the root [README](../../README.md) for the architecture, repository structure, required external services, and complete local setup instructions. Use this package's [.env.example](.env.example) to configure `apps/web/.env.local`.

After completing that setup, run from the repository root:

```sh
pnpm --filter @billraklo/web dev
```

The web app runs at [http://localhost:3000](http://localhost:3000). Run the worker alongside it for queued document processing:

```sh
pnpm --filter @billraklo/worker dev
```

Building and serving the web application:

```sh
pnpm build:web
pnpm --filter @billraklo/web start
```

## SEO and social previews

Set `SITE_URL` to the canonical public HTTPS origin before building if using a custom
domain. It defaults to `https://billraklo.vercel.app`; do not use a preview deployment
URL. This origin is shared by canonical links, Open Graph tags, Twitter cards,
structured data, and the sitemap.

The landing page and privacy policy are listed in `/sitemap.xml`, which is linked
from `/robots.txt`. Account and authenticated workspace layouts emit `noindex`.

`public/og/landing.png` is the supplied landing-page screenshot, served directly
without authentication or image transformation. Both Open Graph and Twitter use
this PNG (1912 × 867, approximately 437 KiB). When replacing it, update the dimensions
and alt text in `lib/seo.ts`. Social platforms may crop the preview differently and
cache old cards; after deployment, refresh their cached preview using their sharing
debuggers. The deployed page and image must be publicly accessible to crawlers.
