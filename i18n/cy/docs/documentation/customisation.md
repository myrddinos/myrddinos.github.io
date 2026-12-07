---
title: Addasu
description: Ble i newid pecynnau, cynlluniau bwrdd gwaith, papurau wal, brandio a themâu MyrddinOS, a beth i'w ailgynhyrchu wedyn.
---

# Addasu

<p class="mrd-kicker">Ble i newid MyrddinOS</p>

Dyma'r map o ble i newid MyrddinOS a beth i'w ailgynhyrchu wedyn. Mae'r rheol
arweiniol yn syml: cadwch y delta yn fach, cadwch ef wedi'i ddogfennu, a chadwch
arteffactau sy'n deillio wedi'u cynhyrchu yn hytrach na'u golygu â llaw.

## Pecynnau

Mae manifestau pecynnau gweithredol yn byw yn `config/package-lists/`:

| Ffeil | Cynnwys |
| --- | --- |
| `myrddinos-base.list.chroot` | systemd, diogelwch, offer CLI, gwasanaethau diweddaru |
| `myrddinos-desktop.list.chroot` | XFCE, LightDM, rhwydweithio, sain, argraffu, themâu |
| `myrddinos-desktop-fuller.list.chroot` | Firefox, LibreOffice, Thunderbird, cyfryngau, copi wrth gefn, GUI firmware |
| `myrddinos-firmware.list.chroot` | firmware non-free Debian a microcode CPU |
| `myrddinos-languages.list.chroot` | asedau Cymraeg, Gwyddeleg, Gaeleg, Scots, Manaweg a Chernyweg |

Ychwanegwch un pecyn fesul llinell. Mae sylwadau'n dechrau gyda `#`. Enwau
pecynnau yw enwau Debian 13; gwiriwch hwy yn
`https://packages.debian.org/trixie/<name>` neu `apt-cache policy` y cynhwysydd
adeiladu.

Peidiwch ag ychwanegu ail ddiweddarydd porwr, ystorfa trydydd parti na phecyn sy'n
dyblygu llwybr diogelwch Debian heb ddogfennu'r ffin gefnogaeth.

## Cynlluniau bwrdd gwaith

Mae'r cynlluniau'n byw yn:

```text
config/includes.chroot/usr/share/myrddinos/layouts/windows/xfce4-panel.xml
config/includes.chroot/usr/share/myrddinos/layouts/macos/xfce4-panel.xml
```

Mae'r XML yn sianel `xfce4-panel` XFCE gyflawn. Mae IDau plug-in yn fyd-eang ar
draws y ddau banel mewn proffil. Defnyddiwch `xfce4-panel` ar system brawf i
brototeipio, yna copïwch y
`~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml` sy'n deillio i'r
cyfeiriadur proffil.

Mae'r proffil diofyn sydd wedi'i osod yn cael ei gopïo o `windows` gan
`config/hooks/normal/0200-myrddinos-branding.hook.chroot`. Mae'r defnyddiwr yn
newid ar amser rhedeg gyda:

```sh
myrddinos-layout list
myrddinos-layout apply macos
myrddinos-layout apply windows
myrddinos-layout current
```

Mae'r gorchymyn hefyd yn gosod cynllun botwm XFWM4 a chynllun addurn GTK.
Oherwydd bod `xfce4-panel` yn darllen y daemon `xfconf` sy'n rhedeg yn hytrach
na'r ffeil XML yn uniongyrchol, mae'r CLI yn ailgychwyn `xfconfd` fesul defnyddiwr
cyn ailgychwyn y panel; mae'r cynllun newydd yn berthnasol heb allgofnodi.
Diweddarwch werthoedd botwm ac addurn fesul proffil yn
`config/includes.chroot/usr/bin/myrddinos-layout` os ydych yn ychwanegu proffil.

## Papurau wal

Mae'r pecyn yn byw yn:

```text
config/includes.chroot/usr/share/backgrounds/myrddinos/
  england/  wales/  scotland/  northern-ireland/  ireland/
  cornwall/  isle-of-man/  brittany/  basque-country/  default/
```

Rhaid i bob rhanbarth gynnwys yn union ddeg ffeil `.jpg` ar 3840×2160 ar gyfer
rhyddhau. Peidiwch â rhoi'r ffolder `default` mewn cylchdro rhanbarth; mae'r
sgript yn ei anwybyddu.

I ychwanegu neu ddisodli delweddau:

1. Ychwanegwch y categorïau Commons i `wallpapers/sources.json`.
2. `python scripts/wallpapers.py harvest`
3. `python scripts/wallpapers.py select`
4. `python scripts/wallpapers.py sheets --selection`
5. Adolygwch `wallpapers/qa/<region>-selection.jpg` a `.txt`. Defnyddiwch
   dirluniau, pensaernïaeth a safleoedd diwylliannol yn unig; eithrwch bobl
   adnabyddadwy.
6. Addaswch `wallpapers/selection.json` fel bod gan bob rhanbarth yn union ddeg
   teitl.
7. `python scripts/wallpapers.py download`
8. `python scripts/wallpapers.py final-sheets`
9. `python scripts/wallpapers.py verify`

Mae `download` yn ailgynhyrchu `wallpapers/MANIFEST.json` a
`wallpapers/ATTRIBUTION.md`. Peidiwch â'u golygu â llaw; maent yn deillio o'r
dewis a metadata'r ffynonellau.

Mae'r cylchdro yn darllen ffolderi'r rhanbarth yn uniongyrchol. Nid yw enwau
ffeiliau'n bwysig y tu hwnt i unigrywiaeth. Y rhanbarth diofyn yw `all`; gall y
defnyddiwr ei gyfyngu gyda `myrddinos-wallpaper region wales`.

## Brandio

Mae'r gelf ffynhonnell yn byw yn:

```text
config/includes.chroot/usr/share/myrddinos/branding/
  myrddinos-logo.svg
  myrddinos-wordmark.svg
  myrddinos-logo-*.png
  myrddinos-installer-banner.png
```

Y marc canonig yw'r SVG. Mae allforion PNG a deilliadau GRUB/Plymouth yn cael eu
cynhyrchu o'r ffynonellau SVG gan `scripts/make-branding.py`. Peidiwch â golygu'r
PNGs yn uniongyrchol.

Mae'r brand yn hunaniaeth bàs cyntaf a grëwyd ar gyfer y prosiect. Mae'n
hawlfraint Bilberry Software Ltd ac nid yw'n cael ei gwmpasu gan drwydded CC BY-SA
y wefan. Gweler y [dudalen cydnabyddiaethau](../credits.md) am gydnabyddiaeth y
wefan.

Mae'r wefan yn copïo'r logo a'r marc geiriau i `docs/images/branding/`. Os bydd
y gelf canonig yn newid, copïwch y ddau SVG ac ailadeiladwch y wefan.

## Themâu

Mae'r app croeso yn cynnig pedair golwg:

| Opsiwn croeso | Cyfeiriadur thema | Tarddiad |
| --- | --- | --- |
| MyrddinOS | `MyrddinOS` | CSS GTK a lliwiau XFWM4 gwyrdd/copr gwreiddiol dros Arc-Dark |
| Bilberry Developer | `Bilberry-Developer` | CSS GTK tryloyw tywyll gwyrdd-ar-ddu gwreiddiol |
| Windows 10 Blue | `MyrddinOS-Windows10-Blue` | Yn deillio o thema Windows-10 B00merang (GPL-3.0-or-later) |
| macOS (McOS) | `McOS-XFCE-Edition` | McOS-XFCE-Edition i fyny'r afon gan PaulXFCE (GPL-2.0) |

Mae hysbysiadau a thrwyddedau i fyny'r afon yn teithio gyda chyfeiriaduron y
themâu. Mae'r detholwr thema yn ysgrifennu `xsettings/Net/ThemeName` a
`xfwm4/general/theme`, yna'n ailgychwyn y panel trwy `myrddinos-layout`.

## Dilysu ac ailadeiladu

Ar ôl newid, rhedwch wiriadau'r ystorfa ac ailadeiladwch yn y cynhwysydd
wedi'i binio:

```sh
make verify
make test
make build
```

Yna cychwynnwch y ddelwedd newydd a phrofwch y llwybr yr effeithiwyd arno ar
galedwedd go iawn neu beiriant rhithwir. Nid yw ffeil gyfluniad sy'n parsio yr un
peth â bwrdd gwaith sy'n gweithio.
