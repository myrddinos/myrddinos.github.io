# Adaptyans

<p class="mrd-kicker">Ple dhe janjya MyrddinOS</p>

Homm yw an gartenn a ble dhe janjya MyrddinOS ha pyth dhe dhasgenna wosa
henna. An rewl a hembrenk yw sempel: gwithowgh an delta byghan, gwithowgh o
dogvennys, ha gwithowgh artefaktys dhevedhys gennys a-der golegys gans dorn.

## Pakasow

Manifestow pakasow byw a drig yn `config/package-lists/`:

| Restren | Dalgh |
| --- | --- |
| `myrddinos-base.list.chroot` | systemd, diogeledh, toulow CLI, gastonethow nowedhyans |
| `myrddinos-desktop.list.chroot` | XFCE, LightDM, kesrosweyth, sons, pryntya, themys |
| `myrddinos-desktop-fuller.list.chroot` | Firefox, LibreOffice, Thunderbird, media, kopia-gwitha, GUI firmware |
| `myrddinos-firmware.list.chroot` | Firmware non-free Debian ha microcode CPU |
| `myrddinos-languages.list.chroot` | Asnodhow Kembrek, Iwerdhonek, Gwydhelek, Skots, Manek ha Kernewek |

Keworrewgh unn pakkas pub linen. Komentys a dhalleth gans `#`. Hanownow
pakasow yw hanownow Debian 13; hwithrewgh i erbynn
`https://packages.debian.org/trixie/<name>` po `apt-cache policy` kontayner an
drehevyans.

Na geworrewgh eyl nowedhyer browser, repodory tredhynsi parti po pakkas a
dhaswul fordh dhiogeledh Debian heb dogvenna an or skoodhya.

## Desedhansow desktop

Desedhansow a drig yn:

```text
config/includes.chroot/usr/share/myrddinos/layouts/windows/xfce4-panel.xml
config/includes.chroot/usr/share/myrddinos/layouts/macos/xfce4-panel.xml
```

An XML yw kanel `xfce4-panel` XFCE kowal. IDs pluven yw ollvysel dres an dhew
banel yn profil. Devnydhyewgh `xfce4-panel` war system brevyans dhe
brototypya, hag ena kopia an
`~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml` a dheu dhyworth
henna y'n folen brofil.

An profil installys dre dhefowt yw kopiys dhyworth `windows` gans
`config/hooks/normal/0200-myrddinos-branding.hook.chroot`. An devnydhyer a
skwych orth termyn resek gans:

```sh
myrddinos-layout list
myrddinos-layout apply macos
myrddinos-layout apply windows
myrddinos-layout current
```

An arghadow a worr ynwedh desedhans botonys XFWM4 ha desedhans afinyans GTK.
Drefen bos `xfce4-panel` ow redya an daemon `xfconf` ow resek a-der an restren
XML yn tiskwedh, an CLI a dhaswel an `xfconfd` a bub devnydhyer kyns
dasweles an panel; an desedhans nowydh a omwul heb ynsela dhe-ves. Nowedhewgh
an talghow botonys hag afinyans pub profil yn
`config/includes.chroot/usr/bin/myrddinos-layout` mar keworrewgh profil.

## Papiryow fos

An pakkas a drig yn:

```text
config/includes.chroot/usr/share/backgrounds/myrddinos/
  england/  wales/  scotland/  northern-ireland/  ireland/
  cornwall/  isle-of-man/  brittany/  basque-country/  default/
```

Pub ranndir a dal bos dhe dheg restren `.jpg` poran orth 3840×2160 rag
dylans. Na worrewgh an folen `default` yn troyll ranndir; an script a's
disregydh.

Dhe geworra po kemmeres le imajys:

1. Keworrewgh an kategoriow Commons dhe `wallpapers/sources.json`.
2. `python scripts/wallpapers.py harvest`
3. `python scripts/wallpapers.py select`
4. `python scripts/wallpapers.py sheets --selection`
5. Hwithrewgh `wallpapers/qa/<region>-selection.jpg` ha `.txt`. Devnydhyewgh
   marnas tirwedhyow, pensaerneth ha leow gonisek; eksklydyewgh tus a yll bos
   aswonys.
6. Ewnhewgh `wallpapers/selection.json` may hallo pub ranndir bos dhe dheg
   titel poran.
7. `python scripts/wallpapers.py download`
8. `python scripts/wallpapers.py final-sheets`
9. `python scripts/wallpapers.py verify`

`download` a dhasgenn `wallpapers/MANIFEST.json` ha
`wallpapers/ATTRIBUTION.md`. Na wrewgh aga golegi gans dorn; dhevedhys yns i
dhyworth an dewisyans ha metadata an fenten.

An troyll a red an folennow ranndir yn tiskwedh. Hanownow restren nyns yns i
a vri dres bos unnik. An ranndir dre dhefowt yw `all`; an devnydhyer a yll y
restryna gans `myrddinos-wallpaper region wales`.

## Merkya

Art gwredhek a drig yn:

```text
config/includes.chroot/usr/share/myrddinos/branding/
  myrddinos-logo.svg
  myrddinos-wordmark.svg
  myrddinos-logo-*.png
  myrddinos-installer-banner.png
```

An merk kanonek yw an SVG. Eksportyow PNG ha dhevedhygyon GRUB/Plymouth yw
gennys dhyworth an fentynnyow SVG gans `scripts/make-branding.py`. Na wrewgh
golegi an PNGow yn tiskwedh.

An merk yw honanieth gynsa-pass gwrys rag an provyans. Copyright Bilberry
Software Ltd yw ha nyns yw kudhys gans leshyans CC BY-SA an wiasva. Gwelwgh
an [folen Kredys](../credits.md) rag atrybyshyon an wiasva.

An wiasva a gopia an logo ha'n ger-merk yn `docs/images/branding/`. Mar chanj
an art kanonek, kopiowgh an dhew SVG ha dasdrehevel an wiasva.

## Themys

An app dynnargh a brovi peswar gwel:

| Dewis dynnargh | Folen them | Provenyans |
| --- | --- | --- |
| MyrddinOS | `MyrddinOS` | GTK CSS gwyrdh/kober gwredhek ha liwyow XFWM4 war Arc-Dark |
| Bilberry Developer | `Bilberry-Developer` | GTK CSS gwreydhek gwyrdh-tewl war dhu, treuswel |
| Windows 10 Blue | `MyrddinOS-Windows10-Blue` | Dhevedhys dhyworth them B00merang Windows-10 (GPL-3.0-or-later) |
| macOS (McOS) | `McOS-XFCE-Edition` | McOS-XFCE-Edition fenten gans PaulXFCE (GPL-2.0) |

Notys ha leshyansow fenten a gerdh gans an folennow them. An dewisyer them a
skrif `xsettings/Net/ThemeName` ha `xfwm4/general/theme`, hag ena dasweles an
panel dre `myrddinos-layout`.

## Valsya ha dasdrehevel

Wosa chanj, resewgh hwithransow an repodory ha dasdrehevel y'n kontayner
pynnys:

```sh
make verify
make test
make build
```

Hag ena boutyewgh an imach nowydh ha prevya an fordh dottyes war gedhwel
gwir po jynn artysyel. Restren konfigurasyon a yll bos redys nyns yw an keth tra
ha desktop a ober.
