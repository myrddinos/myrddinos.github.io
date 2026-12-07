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
```

Build all languages and assemble the complete site:

```sh
python i18n/build.py
```

The output is written to `site/`, which is excluded from version control. Serve
the assembled bilingual site locally with:

```sh
python -m http.server 8000 --directory site
```

Open <http://localhost:8000>. The English site is at `/` and the Welsh site is at
`/cy/`.

For English-only live editing, `zensical serve` still works; it does not run the
translation staging or assemble `/cy/`. Use the build script when you need to
review the complete bilingual site.

## Repository layout

```text
docs/                     English Markdown source, branding assets and styles
  documentation/          Technical documentation
  images/branding/        MyrddinOS logo and wordmark copied from the OS repo
  images/banner/          Web-optimised site imagery
  stylesheets/extra.css   Brand palette, hero and product-page styles
i18n/
  build.py                Builds each language and assembles one Pages artifact
  cy/
    site.toml             Welsh metadata, navigation labels and hero copy
    docs/                 Welsh Markdown overlaid on the English source
overrides/                Zensical template overrides (home page, header, hreflang)
.github/workflows/docs.yml  Main-branch build and GitHub Pages deployment
zensical.toml             Base site configuration and navigation
```

## Localisation

The site uses one repository, one domain and one assembled deployment:

- **English** is the default language at `/`.
- **Welsh** is built at `/cy/`.
- Each language has its own Zensical build, theme language, navigation, search
  index and sitemap.
- The header contains an EN/CY switch that keeps the reader on the same page
  where a translation exists.
- The Welsh home page carries an English notice explaining that the translations
  were produced with an automated tool and have not yet had formal
  native-speaker validation.

The Welsh source mirrors the English paths under `i18n/cy/docs/`. Missing files
fall back to the English source. To add a language:

1. Add its entry to `project.extra.languages` in `zensical.toml` (code, label,
   name, language tag, `hreflang`, URL prefix and absolute site root). This drives
   the header switch and the `hreflang` links.
2. Add its code and prefix to `LANGUAGES` in `i18n/build.py`.
3. Create `i18n/<code>/site.toml` with translated metadata, navigation labels
   and hero copy.
4. Add translated Markdown under `i18n/<code>/docs/`.
5. Add the English translation notice to that language's home page, using the
   Welsh home page as the reference.

The workflow in `.github/workflows/docs.yml` runs only on a push to `main`. It
builds all languages and deploys the assembled `site/` directory with GitHub
Pages. Before the first deployment, the repository's
**Settings → Pages → Build and deployment → Source** must be set to
**GitHub Actions**.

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
