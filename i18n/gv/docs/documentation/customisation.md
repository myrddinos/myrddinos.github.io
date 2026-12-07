# Cliaghtey

<p class="mrd-kicker">C'raad dy chaghlaa MyrddinOS</p>

Shoh caslys c'raad dy chaghlaa MyrddinOS as cre dy aachroo ny s'anmey. Ta'n rule
leeideilagh sympel: freill y delta beg, freill eh docamadit, as freill artefactyn
haink ass nhee elley crooit ayns ynnyd dy ve kiarit lesh y laue.

## Pacqueydyn

Ta manifestyn pacqueydyn bio ayns `config/package-lists/`:

| Coadan | Stoo |
| --- | --- |
| `myrddinos-base.list.chroot` | systemd, shickyrys, greieyn CLI, shirveishyn noaaghey |
| `myrddinos-desktop.list.chroot` | XFCE, LightDM, moggyl, sheean, clou, cooishyn |
| `myrddinos-desktop-fuller.list.chroot` | Firefox, LibreOffice, Thunderbird, media, coip hickyrys, GUI firmware |
| `myrddinos-firmware.list.chroot` | firmware non-free Debian as microcode CPU |
| `myrddinos-languages.list.chroot` | cooid Vretnish, Yernish, Gaelg ny h-Albey, Albish, Gaelg as Cornish |

Cur un phacqueyd rish gagh linney. Ta comments toshiaghey lesh `#`. She enmyn
Debian 13 enmyn pacqueydyn; jeeagh orroo ec
`https://packages.debian.org/trixie/<name>` ny ec `apt-cache policy` y container
troggal.

Ny cur rish nah updater browser, stoyr third-party ny pacqueyd ta coipail raad
shickyrys Debian fegooish docamadys er chagliagh y chooney.

## Cummaghyn desktop

Ta cummaghyn soit ayns:

```text
config/includes.chroot/usr/share/myrddinos/layouts/windows/xfce4-panel.xml
config/includes.chroot/usr/share/myrddinos/layouts/macos/xfce4-panel.xml
```

She channel `xfce4-panel` XFCE slane eh yn XML. Ta IDyn plugin global harrish y daa
phanel ayns profaal. Ymmyd `xfce4-panel` er corys test dy yannoo prototype, eisht
coipail y `~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml` haink ass gys
coodagh y phrofaal.

Ta'n profaal cadjin soiaghit er ny choipail veih `windows` liorish
`config/hooks/normal/0200-myrddinos-branding.hook.chroot`. Ta'n ymmydey caghlaa ec
traa roie lesh:

```sh
myrddinos-layout list
myrddinos-layout apply macos
myrddinos-layout apply windows
myrddinos-layout current
```

Ta'n sarey myrgeddin soiaghey cummey buttonyn XFWM4 as cummey decoration GTK. Er yn
oyr dy vel `xfce4-panel` lhaih y daemon `xfconf` ta roie ayns ynnyd y choadan XML
dy jeeragh, ta'n CLI aahoshiaghey `xfconfd` gagh ymmydey roish my vel eh aahoshiaghey
y panel; ta'n cummey noa çheet ayns bree fegooish loggal magh. Caghlaa ny brigyn
button as decoration gagh profaal ayns `config/includes.chroot/usr/bin/myrddinos-layout`
my t'ou cur profaal rish.

## Pabyryn boalley

Ta'n pack soit ayns:

```text
config/includes.chroot/usr/share/backgrounds/myrddinos/
  england/  wales/  scotland/  northern-ireland/  ireland/
  cornwall/  isle-of-man/  brittany/  basque-country/  default/
```

Shegin da gagh ard ve jeh kiart jeih coadanyn `.jpg` ec 3840×2160 son feaysley. Ny
cur y choodagh `default` ayns cassey ardjyn; ta'n script jiooldey rish.

Dy chur jallooyn rish ny dy chur ayns ynnyd:

1. Cur categories Commons rish `wallpapers/sources.json`.
2. `python scripts/wallpapers.py harvest`
3. `python scripts/wallpapers.py select`
4. `python scripts/wallpapers.py sheets --selection`
5. Jeeagh er `wallpapers/qa/<region>-selection.jpg` as `.txt`. Ny ymmyd agh
   reayrtyn, ard-obbrinys as ynnydyn cultooragh; ny cur sleih so-ennaghtagh stiagh.
6. Reagh `wallpapers/selection.json` myr shen dy vel kiart jeih enmyn ec gagh ard.
7. `python scripts/wallpapers.py download`
8. `python scripts/wallpapers.py final-sheets`
9. `python scripts/wallpapers.py verify`

Ta `download` aachroo `wallpapers/MANIFEST.json` as `wallpapers/ATTRIBUTION.md`. Ny
kiar ad lesh y laue; t'ad çheet ass y reihys as metadata y bun.

Ta'n cassey lhaih coodaghyn ny n-ardjyn dy jeeragh. Cha nel enmyn coadan scanshoil
agh dy reayll ad er lheh. She `all` y ard cadjin; foddee yn ymmydey eh y chiangley
lesh `myrddinos-wallpaper region wales`.

## Brandalys

Ta'n art bun soit ayns:

```text
config/includes.chroot/usr/share/myrddinos/branding/
  myrddinos-logo.svg
  myrddinos-wordmark.svg
  myrddinos-logo-*.png
  myrddinos-installer-banner.png
```

She'n SVG y mark oikoil. Ta exports PNG as ny derivationyn GRUB/Plymouth crooit veih
bunneydaghyn SVG liorish `scripts/make-branding.py`. Ny kiar ny PNGyn dy jeeragh.

She enney kied cheim eh y brand, crooit son y phroject. T'eh fo coip-chiart Bilberry
Software Ltd as cha nel eh coodit liorish kied CC BY-SA yn ynnyd. Jeeagh er
[duillag Goaill rish](../credits.md) son enney yn ynnyd.

Ta'n ynnyd coipail y logo as y wordmark gys `docs/images/branding/`. My ta'n art
oikoil caghlaa, coipail y daa SVG harrish as aatrogg y ynnyd.

## Cooishyn

Ta app y failt cur kiare cummaghyn:

| Reih failt | Coodagh cooish | Bun |
| --- | --- | --- |
| MyrddinOS | `MyrddinOS` | GTK CSS as daaghyn XFWM4 geayney/cobbyr bunneydagh harrish Arc-Dark |
| Bilberry Developer | `Bilberry-Developer` | GTK CSS bunneydagh geayney dorraghey er doo, lieh-hoilshagh |
| Windows 10 Blue | `MyrddinOS-Windows10-Blue` | Çheet ass cooish B00merang Windows-10 (GPL-3.0-or-later) |
| macOS (McOS) | `McOS-XFCE-Edition` | McOS-XFCE-Edition upstream liorish PaulXFCE (GPL-2.0) |

Ta fograghyn as kiedyn upstream çheet marish coodaghyn ny cooishyn. Ta'n reihyder
cooish screeu `xsettings/Net/ThemeName` as `xfwm4/general/theme`, eisht aahoshiaghey
y panel trooid `myrddinos-layout`.

## Shickyree as aatrogg

Lurg caghlaa, roie checkyn y stoyr as aatrogg 'sy container pinnit:

```sh
make verify
make test
make build
```

Eisht cur yn jalloo noa er bun as prowal y raad ta bentyn rish er yiarnrey firrinagh
ny greie virtual. Cha nel coadan reaghys ta parseail co-laik rish desktop ta
gobbraghey.
