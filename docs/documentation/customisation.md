# Customisation

<p class="mrd-kicker">Where to change MyrddinOS</p>

This is the map of where to change MyrddinOS and what to regenerate afterwards.
The guiding rule is simple: keep the delta small, keep it documented, and keep
derived artefacts generated rather than hand-edited.

## Packages

Active package manifests live in `config/package-lists/`:

| File | Contents |
| --- | --- |
| `myrddinos-base.list.chroot` | systemd, security, CLI tools, update services |
| `myrddinos-desktop.list.chroot` | XFCE, LightDM, networking, audio, printing, themes |
| `myrddinos-desktop-fuller.list.chroot` | Firefox, LibreOffice, Thunderbird, media, backup, firmware GUI |
| `myrddinos-firmware.list.chroot` | Debian non-free firmware and CPU microcode |
| `myrddinos-languages.list.chroot` | Welsh, Irish, Gaelic, Scots, Manx and Cornish assets |

Add one package per line. Comments start with `#`. Package names are Debian 13
names; check them against `https://packages.debian.org/trixie/<name>` or the
build container's `apt-cache policy`.

Do not add a second browser updater, a third-party repository or a package that
duplicates the Debian security path without documenting the support boundary.

## Desktop layouts

Layouts live in:

```text
config/includes.chroot/usr/share/myrddinos/layouts/windows/xfce4-panel.xml
config/includes.chroot/usr/share/myrddinos/layouts/macos/xfce4-panel.xml
```

The XML is a complete XFCE `xfce4-panel` channel. Plugin IDs are global across
both panels in a profile. Use `xfce4-panel` on a test system to prototype, then
copy the resulting `~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml`
into the profile directory.

The default installed profile is copied from `windows` by
`config/hooks/normal/0200-myrddinos-branding.hook.chroot`. The user switches at
runtime with:

```sh
myrddinos-layout list
myrddinos-layout apply macos
myrddinos-layout apply windows
myrddinos-layout current
```

The command also sets the XFWM4 button layout and the GTK decoration layout.
Because `xfce4-panel` reads the running `xfconf` daemon rather than the XML file
directly, the CLI restarts the per-user `xfconfd` before restarting the panel;
the new layout applies without logging out. Update the per-profile button and
decoration values in `config/includes.chroot/usr/bin/myrddinos-layout` if you
add a profile.

## Wallpapers

The pack lives in:

```text
config/includes.chroot/usr/share/backgrounds/myrddinos/
  england/  wales/  scotland/  northern-ireland/  ireland/
  cornwall/  isle-of-man/  brittany/  basque-country/  default/
```

Each region must contain exactly ten `.jpg` files at 3840×2160 for a release.
Do not put the `default` folder into a region rotation; the script ignores it.

To add or replace images:

1. Add the Commons categories to `wallpapers/sources.json`.
2. `python scripts/wallpapers.py harvest`
3. `python scripts/wallpapers.py select`
4. `python scripts/wallpapers.py sheets --selection`
5. Review `wallpapers/qa/<region>-selection.jpg` and `.txt`. Only use landscapes,
   architecture and cultural sites; exclude identifiable people.
6. Adjust `wallpapers/selection.json` so each region has exactly ten titles.
7. `python scripts/wallpapers.py download`
8. `python scripts/wallpapers.py final-sheets`
9. `python scripts/wallpapers.py verify`

`download` regenerates `wallpapers/MANIFEST.json` and
`wallpapers/ATTRIBUTION.md`. Do not hand-edit those; they are derived from the
selection and source metadata.

The rotation reads the region folders directly. Filenames are not significant
beyond uniqueness. The default region is `all`; the user can restrict it with
`myrddinos-wallpaper region wales`.

## Branding

Source art lives in:

```text
config/includes.chroot/usr/share/myrddinos/branding/
  myrddinos-logo.svg
  myrddinos-wordmark.svg
  myrddinos-logo-*.png
  myrddinos-installer-banner.png
```

The canonical mark is the SVG. PNG exports and the GRUB/Plymouth derivatives are
generated from the SVG sources by `scripts/make-branding.py`. Do not edit the PNGs
directly.

The brand is a first-pass identity created for the project. It is copyright
Bilberry Software Ltd and is not covered by the website's CC BY-SA licence. See
the [Credits page](../credits.md) for the site's attribution.

The website copies the logo and wordmark into `docs/images/branding/`. If the
canonical art changes, copy both SVGs across and rebuild the site.

## Themes

The welcome app offers four looks:

| Welcome option | Theme directory | Provenance |
| --- | --- | --- |
| MyrddinOS | `MyrddinOS` | Original green/copper GTK CSS and XFWM4 colours over Arc-Dark |
| Bilberry Developer | `Bilberry-Developer` | Original dark green-on-black translucent GTK CSS |
| Windows 10 Blue | `MyrddinOS-Windows10-Blue` | Derived from the B00merang Windows-10 theme (GPL-3.0-or-later) |
| macOS (McOS) | `McOS-XFCE-Edition` | Upstream McOS-XFCE-Edition by PaulXFCE (GPL-2.0) |

Upstream notices and licences travel with the theme directories. The theme
selector writes both `xsettings/Net/ThemeName` and `xfwm4/general/theme`, then
restarts the panel through `myrddinos-layout`.

## Validate and rebuild

After a change, run the repository checks and rebuild in the pinned container:

```sh
make verify
make test
make build
```

Then boot the new image and test the affected path on real hardware or a virtual
machine. A configuration file that parses is not the same as a desktop that
works.
