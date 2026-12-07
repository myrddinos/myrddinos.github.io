# Pertsonalizazioa

<p class="mrd-kicker">Non aldatu MyrddinOS</p>

Hau da MyrddinOS non aldatu eta ondoren zer birsortu erakusten duen mapa.
Printzipio gidaria sinplea da: mantendu delta txiki, mantendu dokumentatuta, eta
mantendu eratorritako artefaktuak sortuta, eskuz editatu beharrean.

## Paketeak

Pakete-manifestu aktiboak `config/package-lists/` karpetan daude:

| Fitxategia | Edukia |
| --- | --- |
| `myrddinos-base.list.chroot` | systemd, segurtasuna, CLI tresnak, eguneratze-zerbitzuak |
| `myrddinos-desktop.list.chroot` | XFCE, LightDM, sareak, audioa, inprimaketa, gaiak |
| `myrddinos-desktop-fuller.list.chroot` | Firefox, LibreOffice, Thunderbird, multimedia, segurtasun-kopia, firmware GUI |
| `myrddinos-firmware.list.chroot` | Debian non-free firmwarea eta CPU mikrokodea |
| `myrddinos-languages.list.chroot` | Galesera, irlandera, gaelikoa, eskoziera, manxera eta kornuallesera hizkuntzetarako baliabideak |

Gehitu pakete bat lerro bakoitzeko. Iruzkinak `#`-rekin hasten dira. Pakete-izenak
Debian 13-ko izenak dira; egiaztatu `https://packages.debian.org/trixie/<name>`
helbidean edo eraikuntza-edukiontziaren `apt-cache policy`-rekin.

Ez gehitu bigarren nabigatzaile-eguneratzaile bat, hirugarrenen biltegi bat edo
Debianen segurtasun-bidea bikoizten duen pakete bat, laguntza-muga dokumentatu
gabe.

## Mahaigaineko diseinuak

Diseinuak hemen daude:

```text
config/includes.chroot/usr/share/myrddinos/layouts/windows/xfce4-panel.xml
config/includes.chroot/usr/share/myrddinos/layouts/macos/xfce4-panel.xml
```

XMLa XFCE `xfce4-panel` kanal oso bat da. Plugin-en IDak globalak dira profil
bateko bi panelen artean. Erabili `xfce4-panel` proba-sistema batean prototipatzeko,
eta gero kopiatu sortutako
`~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml` profilaren
direktorioan.

Instalatutako profil lehenetsia `windows`-etik kopiatzen du
`config/hooks/normal/0200-myrddinos-branding.hook.chroot` fitxategiak.
Erabiltzaileak exekuzio-denboran aldatzen du:

```sh
myrddinos-layout list
myrddinos-layout apply macos
myrddinos-layout apply windows
myrddinos-layout current
```

Komandoak XFWM4 botoi-diseinua eta GTK dekorazio-diseinua ere ezartzen ditu.
`xfce4-panel`-ek martxan dagoen `xfconf` daemona irakurtzen duelako XML fitxategia
zuzenean irakurri beharrean, CLI-k erabiltzaile bakoitzeko `xfconfd` berrabiarazten
du panela berrabiarazi aurretik; diseinu berria saioa itxi gabe aplikatzen da.
Eguneratu profil bakoitzeko botoi- eta dekorazio-balioak
`config/includes.chroot/usr/bin/myrddinos-layout` fitxategian profil bat gehitzen
baduzu.

## Horma-paperak

Paketea hemen dago:

```text
config/includes.chroot/usr/share/backgrounds/myrddinos/
  england/  wales/  scotland/  northern-ireland/  ireland/
  cornwall/  isle-of-man/  brittany/  basque-country/  default/
```

Eskualde bakoitzak zehazki hamar `.jpg` fitxategi izan behar ditu 3840×2160-ra
argitalpen baterako. Ez sartu `default` karpeta eskualdeen txandakatzean; scriptak
ez du kontuan hartzen.

Irudiak gehitzeko edo ordezkatzeko:

1. Gehitu Commons kategoriak `wallpapers/sources.json` fitxategian.
2. `python scripts/wallpapers.py harvest`
3. `python scripts/wallpapers.py select`
4. `python scripts/wallpapers.py sheets --selection`
5. Berrikusi `wallpapers/qa/<region>-selection.jpg` eta `.txt`. Erabili paisaiak,
   arkitektura eta kultura-lekuak soilik; baztertu pertsona identifikagarriak.
6. Doitu `wallpapers/selection.json`, eskualde bakoitzak zehazki hamar izenburu
   izan ditzan.
7. `python scripts/wallpapers.py download`
8. `python scripts/wallpapers.py final-sheets`
9. `python scripts/wallpapers.py verify`

`download`-ek `wallpapers/MANIFEST.json` eta `wallpapers/ATTRIBUTION.md` birsortzen
ditu. Ez editatu horiek eskuz; hautaketatik eta iturri-metadatuetatik eratortzen
dira.

Txandakatzeak eskualde-karpetak zuzenean irakurtzen ditu. Fitxategi-izenek ez dute
garrantzirik, berdinak ez izatea izan ezik. Eskualde lehenetsia `all` da;
erabiltzaileak `myrddinos-wallpaper region wales`-ekin murriz dezake.

## Marka

Iturburuko artea hemen dago:

```text
config/includes.chroot/usr/share/myrddinos/branding/
  myrddinos-logo.svg
  myrddinos-wordmark.svg
  myrddinos-logo-*.png
  myrddinos-installer-banner.png
```

Marka kanonikoa SVG da. PNG esportazioak eta GRUB/Plymouth eratorriak SVG
iturrietatik sortzen dira `scripts/make-branding.py` bidez. Ez editatu PNGak
zuzenean.

Marka proiekturako sortutako lehen hurbilketako identitatea da. Bilberry Software
Ltd-ren copyrighta da eta ez dago webgunearen CC BY-SA lizentziaren babesean.
Ikusi [Kredituen orria](../credits.md) webgunearen egiletza-adierazpenerako.

Webguneak logotipoa eta hitz-marka `docs/images/branding/` karpetara kopiatzen
ditu. Arte kanonikoa aldatzen bada, kopiatu bi SVGak eta berreraiki webgunea.

## Gaiak

Ongietorri-aplikazioak lau itxura eskaintzen ditu:

| Ongietorri aukera | Gai-direktorioa | Jatorria |
| --- | --- | --- |
| MyrddinOS | `MyrddinOS` | Jatorrizko GTK CSS berde/kobre koloreak eta XFWM4 koloreak Arc-Dark gainean |
| Bilberry Developer | `Bilberry-Developer` | Jatorrizko GTK CSS berde iluna beltzean, erdi-transparentea |
| Windows 10 Blue | `MyrddinOS-Windows10-Blue` | B00merang Windows-10 gaiatik eratorria (GPL-3.0-or-later) |
| macOS (McOS) | `McOS-XFCE-Edition` | Upstream McOS-XFCE-Edition, PaulXFCE-rena (GPL-2.0) |

Upstream oharrak eta lizentziak gai-direktorioekin batera doaz. Gai-hautatzaileak
`xsettings/Net/ThemeName` eta `xfwm4/general/theme` idazten ditu, eta gero panela
berrabiarazten du `myrddinos-layout` bidez.

## Baliozkotu eta berreraiki

Aldaketa baten ondoren, exekutatu biltegiaren egiaztapenak eta berreraiki
edukiontzi finkatuan:

```sh
make verify
make test
make build
```

Gero abiarazi irudi berria eta probatu kaltetutako bidea hardware errealean edo
makina birtualean. Parsatzen den konfigurazio-fitxategi bat ez da funtzionatzen
duen mahaigain bat.
