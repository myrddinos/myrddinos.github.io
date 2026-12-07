# MyrddinOS website

The public website for [MyrddinOS](https://www.myrddinos.org), built with
[Zensical](https://zensical.org/) and published to GitHub Pages.

The site presents the product, explains the project and hosts the technical
documentation. It is a static site: there is no server-side code and no
database.

## Local development

Requirements: Python 3.11 or newer and Git.

```sh
python -m venv .venv
. .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
zensical serve
```

The preview server listens on <http://localhost:8000> and rebuilds the site when
source files change.

To produce the deployable site:

```sh
zensical build --clean
```

The output is written to `site/`, which is excluded from version control.

## Repository layout

```text
docs/                     Markdown source, branding assets and styles
  documentation/          Technical documentation
  images/branding/        MyrddinOS logo and wordmark copied from the OS repo
  images/banner/          Web-optimised site imagery
  stylesheets/extra.css   Brand palette, hero and product-page styles
overrides/                Zensical template overrides (the home page hero)
.github/workflows/docs.yml  Main-branch build and GitHub Pages deployment
zensical.toml             Site configuration and navigation
```

## Deployment

The workflow in `.github/workflows/docs.yml` runs only on a push to `main`. It
builds the site and deploys it with GitHub Pages. Before the first deployment,
the repository's **Settings → Pages → Build and deployment → Source** must be set
to **GitHub Actions**.

The Pages URL is <https://myrddinos.github.io>. The intended public address is
<https://www.myrddinos.org>.

### Custom domain and apex redirect

When the domain is ready:

1. Set the Pages custom domain to `www.myrddinos.org`, or add a `docs/CNAME`
   file containing that hostname and redeploy. A CNAME is deliberately not
   committed yet, because an unconfigured custom domain would make the
   `myrddinos.github.io` preview redirect to a site that does not resolve.
2. Point `www` at `myrddinos.github.io` with a CNAME record.
3. Point the apex `myrddinos.org` at GitHub Pages, or configure a permanent
   redirect at the DNS or registrar level to `https://www.myrddinos.org`.
   GitHub Pages redirects the apex to the configured `www` host when both are
   pointed at Pages.
4. Enable **Enforce HTTPS** once the certificate has been issued.

The current remote is `git@github.com:myrddinos/myrddinos.github.io.git`.

## Content licence and branding

Website content is licensed under
[Creative Commons Attribution-ShareAlike 4.0 International](LICENSE)
(CC BY-SA 4.0). Copyright © 2026 Bilberry Software Ltd.

The MyrddinOS name, logo and wordmark are brand assets of Bilberry Software Ltd
and are **not** covered by the CC BY-SA licence. Third-party photography keeps
its original licence; see the site's Credits page and `docs/credits.md`.

Debian is a registered trademark of Software in the Public Interest, Inc.
MyrddinOS is not endorsed by the Debian Project.

## Repository hygiene

- All text files use LF line endings. `.gitattributes` enforces this on checkout
  and `.editorconfig` applies it in editors.
- The virtual environment, build output, caches, logs and install media are
  ignored.
- Site imagery is downscaled and compressed for the web. Do not commit ISO
  images or other large release artefacts; link to the release location instead.
