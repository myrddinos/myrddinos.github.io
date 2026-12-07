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
translation staging or assemble the translated sites. Use the build script when
you need to review the complete multilingual site.

## Repository layout

```text
docs/                     English Markdown source, branding assets and styles
  documentation/          Technical documentation
  images/branding/        MyrddinOS logo and wordmark copied from the OS repo
  images/banner/          Web-optimised site imagery
  stylesheets/extra.css   Brand palette, hero and product-page styles
i18n/
  build.py                Builds each language and assembles one Pages artifact
  <code>/
    site.toml             Metadata, navigation labels and hero copy
    docs/                 Translated Markdown overlaid on the English source
    overrides/partials/languages/<code>.html
                          UI translations when not bundled with Zensical
overrides/                Zensical template overrides (home page, header, notices, hreflang)
.github/workflows/docs.yml  Main-branch build and GitHub Pages deployment
zensical.toml             Base site configuration and navigation
```

## Localisation

The site uses one repository, one domain and one assembled deployment:

- **English** is the default language at `/`.
- The translated sites are built at `/<language>/`:
  - Welsh: `/cy/`
  - Cornish: `/kw/`
  - Manx: `/gv/`
  - Breton: `/br/`
  - Basque: `/eu/`
  - Irish: `/ga/`
  - Scots Gaelic: `/gd/`
- Each language has its own Zensical build, theme language, navigation, search
  index and sitemap.
- The header contains a language menu that keeps the reader on the same page
  where a translation exists.
- Every non-English page includes a common English translation notice at the top,
  from `overrides/partials/translation-notice.html`. It explains that the
  translations were produced with an automated tool and have not yet had formal
  native-speaker validation.

Each language source mirrors the English paths under `i18n/<code>/docs/`. Missing
files fall back to the English source. To add a language:

1. Add its entry to `project.extra.languages` in `zensical.toml` (code, label,
   name, language tag, `hreflang`, URL prefix and absolute site root). This drives
   the language menu and the `hreflang` links.
2. Add its code and prefix to `LANGUAGES` in `i18n/build.py`.
3. Create `i18n/<code>/site.toml` with translated metadata, navigation labels
   and hero copy.
4. Add translated Markdown under `i18n/<code>/docs/`.
5. If Zensical does not bundle that language's interface translation, add
   `i18n/<code>/overrides/partials/languages/<code>.html` with a translated
   `t(key)` macro. Welsh and Basque are bundled; the other supported languages
   are not.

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
