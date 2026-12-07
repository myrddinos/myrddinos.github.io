# Personeladur

<p class="mrd-kicker">Pelec'h cheñch MyrddinOS</p>

Setu kartenn al lec'hioù da cheñch MyrddinOS ha petra da adgenel goude. An
reolenn ren eo eeun: derc'hel ar c'hemm bihan, derc'hel anezhañ teuliaouet, ha
derc'hel an artefaktoù deveret ganet e-lec'h kemmet gant an dorn.

## Pakadoù

Ar manifestoù pakad oberiant a zo e `config/package-lists/`:

| Restr | Endalc'h |
| --- | --- |
| `myrddinos-base.list.chroot` | systemd, surentez, benvegoù CLI, servijoù hizivadur |
| `myrddinos-desktop.list.chroot` | XFCE, LightDM, rouedad, son, mouladur, temoù |
| `myrddinos-desktop-fuller.list.chroot` | Firefox, LibreOffice, Thunderbird, media, adgwared, GUI firmware |
| `myrddinos-firmware.list.chroot` | firmware non-free Debian ha mikro-kod CPU |
| `myrddinos-languages.list.chroot` | danvezioù kembraek, iwerzhonek, gaelek, skosek, manavek ha kerneveurek |

Ouzhpennit ur pakad dre linenn. Ar c'hemennoù a grog gant `#`. Anvioù ar pakadoù
a zo anvioù Debian 13; gwiriit anezho gant
`https://packages.debian.org/trixie/<name>` pe `apt-cache policy` e konteiner ar
savadur.

Na ouzhpennit ket un eil hizivaer merdeadenn, un diell tredeog pe ur pakad a eil
hent surentez Debian hep teuliaouiñ harzoù ar skoazell.

## Tresoù ar burev

An tresoù a zo e:

```text
config/includes.chroot/usr/share/myrddinos/layouts/windows/xfce4-panel.xml
config/includes.chroot/usr/share/myrddinos/layouts/macos/xfce4-panel.xml
```

An XML a zo ur chadenn `xfce4-panel` XFCE glok. An IDoù plugin a zo hollek
e-barzh an daou banell en ur profil. Implijit `xfce4-panel` war ur reizhiad
amprouiñ evit prototipiñ, neuze eilit ar restr
`~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml` a zeu er c'havlec'h
profil.

Ar profil staliet dre ziouer a zo eilet eus `windows` gant
`config/hooks/normal/0200-myrddinos-branding.hook.chroot`. An implijer a dro
e-keit ma red gant:

```sh
myrddinos-layout list
myrddinos-layout apply macos
myrddinos-layout apply windows
myrddinos-layout current
```

An urzh a laka ivez tres botonoù XFWM4 ha tres kinkladur GTK. Dre ma lenn
`xfce4-panel` an daemon `xfconf` o redek kentoc'h eget ar restr XML war-eeun, an
CLI a adloc'h an `xfconfd` a bep implijer a-raok adloc'hañ ar banell; an tres
nevez a dalvez hep en em ziskevreañ. Hizivait talvoudoù botonoù ha kinkladur bep
profil e `config/includes.chroot/usr/bin/myrddinos-layout` mard ouzhpennit ur
profil.

## Papelioù-moger

Ar pakad a zo e:

```text
config/includes.chroot/usr/share/backgrounds/myrddinos/
  england/  wales/  scotland/  northern-ireland/  ireland/
  cornwall/  isle-of-man/  brittany/  basque-country/  default/
```

Pep rannvro a rank bezañ enni dek restr `.jpg` e 3840×2160 evit un embannadur. Na
lakaat ket ar c'havlec'h `default` en treiñ ur rannvro; ar skript a ra van
outañ.

Evit ouzhpennañ pe erlec'hiañ skeudennoù:

1. Ouzhpennit ar rummadoù Commons e `wallpapers/sources.json`.
2. `python scripts/wallpapers.py harvest`
3. `python scripts/wallpapers.py select`
4. `python scripts/wallpapers.py sheets --selection`
5. Adwelit `wallpapers/qa/<region>-selection.jpg` ha `.txt`. Implijit
   tirlunioù, arkitektouriezh ha lec'hioù sevenadurel hepken; skarzit an dud a
   c'heller anavezout.
6. Reizhit `wallpapers/selection.json` evit ma vo dek titl bep rannvro.
7. `python scripts/wallpapers.py download`
8. `python scripts/wallpapers.py final-sheets`
9. `python scripts/wallpapers.py verify`

`download` a adgenel `wallpapers/MANIFEST.json` ha `wallpapers/ATTRIBUTION.md`.
Na gemmit ket anezho gant an dorn; deveret int eus ar seleksion hag eus
metaroadennoù ar mammennoù.

An treiñ a lenn ar c'havlec'hioù rannvro war-eeun. Anvioù ar restroù n'o deus
talvoudegezh ebet estreget bezañ dibar. Ar rannvro dre ziouer eo `all`; an
implijer a c'hell he bevenniñ gant `myrddinos-wallpaper region wales`.

## Merkoù

An arz orin a zo e:

```text
config/includes.chroot/usr/share/myrddinos/branding/
  myrddinos-logo.svg
  myrddinos-wordmark.svg
  myrddinos-logo-*.png
  myrddinos-installer-banner.png
```

Ar merk kanonel eo an SVG. Ezporzhioù PNG ha deveradoù GRUB/Plymouth a vez
ganet eus ar mammennoù SVG gant `scripts/make-branding.py`. Na gemmit ket ar
restroù PNG war-eeun.

Ar merk a zo un identelezh gentañ savet evit ar raktres. Copyright Bilberry
Software Ltd eo ha n'eo ket goloet gant aotre CC BY-SA al lec'hienn. Gwelet
[ar bajenn Kredoù](../credits.md) evit menegoù orin al lec'hienn.

Al lec'hienn a eil an arouez hag ar ger-merk e `docs/images/branding/`. Mar
cheñch an arz kanonel, eilit an daou SVG ha savit al lec'hienn en-dro.

## Temoù

Ar meziant degemer a ginnig pevar neuz:

| Dibab degemer | Renkadur an tem | Orin |
| --- | --- | --- |
| MyrddinOS | `MyrddinOS` | GTK CSS gwer/kouevr orin ha livioù XFWM4 war Arc-Dark |
| Bilberry Developer | `Bilberry-Developer` | GTK CSS treuzwelus gwer teñval war zu orin |
| Windows 10 Blue | `MyrddinOS-Windows10-Blue` | Deveret eus tem B00merang Windows-10 (GPL-3.0-or-later) |
| macOS (McOS) | `McOS-XFCE-Edition` | McOS-XFCE-Edition eus an dour-red gant PaulXFCE (GPL-2.0) |

Menegoù ha aotreoù an dour-red a zeu gant renkadurioù an temoù. Ar choazer tem
a skriv `xsettings/Net/ThemeName` ha `xfwm4/general/theme` war un dro, neuze a
adloc'h ar banell dre `myrddinos-layout`.

## Gwiriekaat hag adsevel

Goude ur c'hemm, redit gwirioù an diell hag adsevit er c'honteiner spilhennet:

```sh
make verify
make test
make build
```

Neuze loc'hit ar skeudenn nevez hag amprouit an hent tizhet war bereziant
gwirion pe war ur mekanik galloudel. Ur restr gefluniañ hag a vez lennet mat
n'eo ket heñvel ouzh ur burev a ya en-dro.
