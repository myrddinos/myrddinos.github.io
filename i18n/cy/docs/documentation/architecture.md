---
title: Pensaernïaeth
description: Pensaernïaeth cynnyrch ac adeiladu MyrddinOS, gan gynnwys y sylfaen Debian, y biblinell adeiladu, stac y bwrdd gwaith a system y papur wal.
---

# Pensaernïaeth

<p class="mrd-kicker">Pensaernïaeth cynnyrch ac adeiladu</p>

Mae MyrddinOS yn **blatfform cynnyrch sy'n deillio o Debian**, nid fforc Debian.
Mae'r bensaernïaeth yn cadw ecosystem pecynnau, proses ddiogelwch ac ABI i fyny'r
afon yn fwriadol wrth fod yn berchen ar y brand, y rhagosodiadau, y proffil
gosodwr, y profiad bwrdd gwaith a'r biblinell ryddhau.

## Hunaniaeth y cynnyrch

| Eitem | Gwerth |
| --- | --- |
| Enw | MyrddinOS |
| Rhyddhau | 1.0 |
| Coden | Afallon |
| Sylfaen | Debian 13 "trixie" |
| Bwrdd gwaith | XFCE 4.20 |
| Init | systemd |
| Pensaernïaeth gynradd | amd64 |
| Pensaernïaeth gynlluniedig | arm64 |
| Enw ISO | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Label cyfrol ISO | `MYRDDINOS_1_0_AFALLON` |

`Myrddin` yw enw Cymraeg Merlin. Mae `Myrddin Wyllt` yn golygu "Merlin the
Wild"; dyna'r ffigwr y mae'r enw'n ei anrhydeddu. Mae'r cynnyrch yn fwrdd gwaith
sy'n gydnaws â Debian ac sy'n canolbwyntio ar y DU, gyda osgo diogelwch diofyn
cryf a delta bach yn fwriadol.

## Rheolau dylunio

1. **Cadw'r swbstrad i fyny'r afon.** Kernel, glibc a rheolwr pecynnau Debian
   sy'n gyfrifol. Mae MyrddinOS yn newid haen y cynnyrch: brandio, rhagosodiadau,
   proffiliau gosodwr, galluogi firmware, polisi diogelwch a chynhyrchion parti
   cyntaf.
2. **Un sylfaen, sawl cynnyrch.** Mae'r un goeden adeiladu wedi'i threfnu ar
   gyfer bwrdd gwaith, datblygwr a gweinydd. Y bwrdd gwaith yw targed 1.0
   gweithredol; mae'r proffiliau eraill yn stwbiau wedi'u dogfennu.
3. **Rhagosodiadau diogel, honiadau onest.** Defnyddiwch Debian sefydlog, set
   becynnau ffocysedig, diweddariadau diogelwch awtomatig, gosodiadau wedi'u
   hamgryptio ac adfer wedi'i brofi. Peidiwch â honni FIPS, cymeradwyaeth NCSC na
   chydymffurfiaeth CIS.
4. **Dim cwmwl na telemetreg gorfodol.** Nid oes angen cyfrif, ni chasglir
   telemetreg parti cyntaf ac nid oes angen gwasanaeth cwmwl i ddefnyddio'r
   bwrdd gwaith. Mae telemetreg ac astudiaethau Firefox wedi'u hanalluogi gan
   bolisi.
5. **Dylai adeiladau fod yn ailadroddadwy.** Mae adeiladau'n rhedeg mewn
   cynhwysydd Debian 13 wedi'i binio. Mae ystorfeydd wedi'u llofnodi, SBOM a
   phrovenance yn gatiau ar gyfer rhyddhau cyhoeddus â chefnogaeth, nid honiadau
   am heddiw.
6. **Mae'r bwrdd gwaith yn gildroadwy.** Mae'r ddau gynllun yn broffiliau
   cyflawn y tu ôl i ryngwyneb llinell orchymyn, felly nid oes angen ailosod i
   newid.

## Piblinell adeiladu

```text
Git working tree
      |
      v
Debian 13 container (build/Dockerfile)
  live-build + debootstrap + xorriso + squashfs-tools
      |
      v
config/
  package-lists/         union of base + desktop + fuller + firmware + languages
  includes.chroot/       files copied into the live/installed root
  hooks/normal/          chroot hooks (identity, systemd, Plymouth, GRUB, caches)
  preseed/               Debian Installer profile
      |
      v
squashfs + Debian Installer + UEFI boot
      |
      v
myrddinos-1.0-afallon-amd64.hybrid.iso
```

Nid y gwesteiwr adeiladu yw'r cynnyrch. Mae `build/build.sh` a
`build/build.ps1` yn lapio'r cynhwysydd; `auto/config`, `auto/build` ac
`auto/clean` yw pwyntiau mynediad live-build.

## Stac y bwrdd gwaith

| Haen | Dewis | Pam |
| --- | --- | --- |
| Rheolwr arddangos | LightDM + GTK greeter | Safonol Debian/XFCE, ysgafn, yn hawdd ei thema |
| Sesiwn | XFCE 4.20 | Ysgafn, cyfarwydd, argymhelliad yr adroddiad |
| Rheolwr ffenestri | XFWM4 gydag Arc-Dark | Cyfansoddi, snap/tile, thema gyson |
| Panel | Panel XFCE, dau broffil | Tebyg i Windows a macOS, dim plisgyn wedi'i fforcio |
| Lansiwr | Whisker Menu | Chwiliadwy, cyfarwydd, brodorol XFCE |
| Sylfaen thema | Arc-Dark + Papirus-Dark | Cyflawn, wedi'i becynnu yn Debian, cydlynol |
| Ffontiau | Inter UI, JetBrains Mono, Noto fallback | Darllenadwy ac wedi'u pecynnu yn Debian |
| Sain | PipeWire + WirePlumber | Stac bwrdd gwaith Debian cyfredol |
| Rhwydwaith | NetworkManager | Cefnogaeth Wi-Fi, VPN a applet bwrdd gwaith |
| Argraffu | CUPS + system-config-printer | Gofyniad car cyffredin |
| Diweddariadau | unattended-upgrades (diogelwch) | Cynnal a chadw diogelwch awtomatig |

Mae dau broffil panel cyflawn yn byw yn
`config/includes.chroot/usr/share/myrddinos/layouts/`:

- `windows` — bar tasgau gwaelod, dewislen Whisker, lansiwyr cyflym, rhestr
  tasgau.
- `macos` — bar statws uchaf, pager gweithle, doc gwaelod canolog bob amser yn
  weladwy.

Y diofyn sydd wedi'i osod yw `windows`. Mae `myrddinos-layout` yn copïo'r proffil
a ddewiswyd i gyfluniad XFCE y defnyddiwr, yn gosod cynllun botwm y ffenestr ac
yn ailgychwyn y panel. Mae'r app croeso Go/Fyne yn ystorfa ar wahân ac yn galw'r
CLI hwn.

## Proffiliau

Mae MyrddinOS wedi'i strwythuro o amgylch un swbstrad cyffredin gyda manifestau
ar wahân:

| Proffil | Cyflwr | Pwrpas |
| --- | --- | --- |
| Bwrdd gwaith | Gweithredol ar gyfer 1.0 | Bwrdd gwaith XFCE arferol i ddefnyddiwr |
| Datblygwr | Stwb wedi'i ddogfennu | IDE/toolchain a rhagosodiadau datblygwr |
| Gweinydd | Stwb wedi'i ddogfennu | Proffil gwasanaeth heb ben |

Y ddelwedd bwrdd gwaith yw targed y rhyddhau cyntaf. Mae'r proffiliau datblygwr
a gweinydd yn bresennol yn y goeden adeiladu fel na fydd yn rhaid ailddylunio'r
swbstrad pan fyddant yn dod yn weithredol.

## System papur wal

- 90 o ffotograffau, deg o bob un o Loegr, Cymru, yr Alban, Gogledd Iwerddon,
  Gweriniaeth Iwerddon, Cernyw, Ynys Manaw, Llydaw a Gwlad y Basg, ynghyd â
  ffotograffau penodol ar gyfer diwrnodau cenedlaethol.
- Wedi'u storio fel ffolderi rhanbarth o dan
  `/usr/share/backgrounds/myrddinos/<region>/`.
- JPEG 3840×2160, wedi'i gnwd yn y canol o ffynonellau gwreiddiol Wikimedia
  Commons, gyda chydnabyddiaeth a manifest y gellir ei ddarllen gan beiriant.
- `localiser-highlights` sy'n berchen ar y papur wal a ddangosir. Mae'n dewis
  delwedd y diwrnod o amserlen 366 diwrnod, yn ei chymhwyso, ac yna'n ychwanegu
  disgrifiad y lle, dyfyniadau ac unrhyw nodyn modern am ddiwrnod cenedlaethol
  neu wyl gyhoeddus.
- Mae'r dewis yn benderfynol: rhestr chwarae wedi'i chymysgu fesul peiriant ar
  gyfer pob rhanbarth, wedi'i mynegeio yn ôl y dyddiad lleol. Mae'r un diwrnod
  yn rhoi'r un ddelwedd ar ôl ailgychwyn, ac nid yw amserydd a gollwyd yn
  dadgysoni'r cylchdro.

## Hunaniaeth rhyddhau a'r ffin gefnogaeth

Mae fersiwn y cynnyrch yn annibynnol o fersiwn sylfaen Debian. Mae rhyddhau pwynt
(`1.0.1`, `1.0.2`) yn cwmpasu cyfryngau wedi'u hailadeiladu neu atgyweiriadau
gosodwr. Mae sylfaen Debian newydd yn dod yn rhyddhau bach neu fawr newydd
MyrddinOS gyda llwybr uwchraddio wedi'i ddogfennu; ni symudir y sylfaen yn dawel
o dan fersiwn sy'n bodoli.

Debian sy'n darparu'r ecosystem pecynnau a'r broses ddiogelwch. MyrddinOS sy'n
darparu wyneb y cynnyrch a dilysu'r rhyddhau. Mae dogfennaeth Debian i fyny'r
afon yn parhau'n awdurdodol ar gyfer pecynnau unigol.
