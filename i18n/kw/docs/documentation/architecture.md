# Pensaerneth

<p class="mrd-kicker">Pensaerneth produkt ha drehevel</p>

MyrddinOS yw **platform produkt dhyworth Debian**, a-der fork Debian. An
bensaerneth a with ekosystem pakasow, process diogeledh hag ABI an fenten
yn tybyes, hag a berchenn an merk, settys, profil an installyer, kyfyans an
desktop ha linen dylans.

## Honanieth an produkt

| Elven | Talgh |
| --- | --- |
| Hanow | MyrddinOS |
| Dylans | 1.0 |
| Hanow-kod | Afallon |
| Sylfa | Debian 13 "trixie" |
| Desktop | XFCE 4.20 |
| Init | systemd |
| Pensaerneth gynsa | amd64 |
| Pensaerneth dowlys | arm64 |
| Hanow ISO | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Label volum ISO | `MYRDDINOS_1_0_AFALLON` |

`Myrddin` yw hanow Kembrek Myrdhin. `Myrddin Wyllt` a styr "Myrdhin an
Gwyls"; henn yw an figour a worr an hanow enor warnodho. An produkt yw desktop
kevadow gans Debian, fogys war an RU, gans studh diogeledh krev dre dhefowt
ha delta byghan yn tybyes.

## Rewlys desin

1. **Gwitha an sylfa dhe'n fenten.** An bennaghen, glibc ha'n menystrer
   pakasow yw re Debian. MyrddinOS a janj an gwiskas produkt: merkya, settys,
   profilow installyer, bywheans firmware, polisi diogeledh ha produktys a'n
   kynsa parti.
2. **Unn sylfa, lies produkt.** An keth wedhen dhrehevel yw ordenys rag
   devnydh desktop, displegyer ha servyer. An desktop yw an medras 1.0 byw;
   an profilow arall yw stokkys dogvennys.
3. **Settys diogel, omglemmow lel.** Devnydhya Debian sad, sett pakasow
   fogys, nowedhyansow diogeledh awtomatek, installyansow enkryptys ha
   quilheans prevys. Na wrewgh omglemm FIPS, approvans NCSC po kessenyans
   CIS.
4. **Heb cloud po telemetreg res.** Nyns eus akont res, nyns eus telemetreg
   a'n kynsa parti kuntellys ha nyns eus edhom a wastoneth cloud dhe
   dhevnydhya an desktop. Telemetreg ha studhyansow Firefox yw diweythys dre
   bolisi.
5. **Drehevyansow a dal bos daswuladow.** Drehevyansow a res y'n kontayner
   Debian 13 pynnys. Repodorys sineys, SBOM ha provenyans yw yetys rag
   dylans poblek skoodhys, a-der omglemmow a-dro dhe hedhyw.
6. **An desktop yw treylyadow.** An dhew dhesedhans yw profilow kowal a-dryv
   ynterfas linen-arghadow, ytho skwychya bythkweth a wovyn dasinstallya.

## Linen drehevel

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

An host drehevel nyns yw an produkt. `build/build.sh` ha `build/build.ps1` a
vesk an kontayner; `auto/config`, `auto/build` ha `auto/clean` yw an boyntys
entra live-build.

## Bern desktop

| Gwiskas | Dewis | Prag |
| --- | --- | --- |
| Menystrer diskwedh | LightDM + GTK greeter | Standard Debian/XFCE, skav, themadow |
| Esedh | XFCE 4.20 | Skav, aswonys, komendys rag derivas |
| Menystrer fenestri | XFWM4 gans Arc-Dark | Keswul, snap/tile, them keson |
| Panel | Panel XFCE, dew brofil | Kepar ha Windows ha macOS, heb krenk forkyes |
| Lonkyer | Whisker Menu | Hwithradwy, aswonys, XFCE-native |
| Sylfa them | Arc-Dark + Papirus-Dark | Kowal, pakkys yn Debian, kesoberus |
| Fontys | Inter UI, JetBrains Mono, Noto fallback | Redadow ha pakkys yn Debian |
| Sons | PipeWire + WirePlumber | Bern desktop Debian a-lemmyn |
| Kesrosweyth | NetworkManager | Wi-Fi desktop, VPN ha skoodhyans applet |
| Pryntya | CUPS + system-config-printer | Res rag devnydh pemdhyek |
| Nowedhyansow | unattended-upgrades (security) | Mentenans diogeledh awtomatek |

Dew brofil panel kowal a drig yn
`config/includes.chroot/usr/share/myrddinos/layouts/`:

- `windows` — barr-ober a-woles, menu Whisker, lonkyers uskis, rol oberow.
- `macos` — barr studh a-wartha, pager spas-ober, dock a-woles y'n kres,
  gwelys pup-prys.

An defowt installys yw `windows`. `myrddinos-layout` a gopia an profil dewisys
yn konfigurasyon XFCE an devnydhyer, a worr desedhans botonys fenester ha
daswel an panel. An app dynnargh Go/Fyne yw repodory diberthys hag a elow
an CLI ma.

## Profilow

MyrddinOS yw ordenys a-dro dhe unn sylfa kemmyn gans manifestow diberthys:

| Profil | Studh | Porpos |
| --- | --- | --- |
| Desktop | Byw rag 1.0 | Desktop XFCE devnydhyer normal |
| Developer | Stokk dogvennys | IDE/toolchain ha settys displegyer |
| Server | Stokk dogvennys | Profil gastoneth heb penn |

An imach desktop yw an kynsa medras dylans. An profilow displegyer ha servyer
yw y'n wedhen dhrehevel may na vo res dasbensaernya an sylfa pan dheffons ha
bos byw.

## System papir fos

- 90 foto, deg dhyworth pub onan a Bow Sows, Kembra, Alban, Iwerdhon Gledh,
  Repoblek Iwerdhon, Kernow, Enys Manaw, Breton ha Gwlas Bask, ha war benn
  henna fotos gwrys rag dy'golow kenedhlek.
- Gwithys avel folennow ranndir yn-dann
  `/usr/share/backgrounds/myrddinos/<region>/`.
- JPEG 3840×2160, treghys y'n kres dhyworth gwredhegow Wikimedia Commons,
  gans atrybyshyon ha manifest a yll bos redys gans jynn.
- `localiser-highlights` a berchenn an papir fos diskwedhys. Ev a dhewis
  imach an dydh dhyworth aray 366 dydh, a'n gorra, hag ena a geworr
  deskrifans an le, quotys ha neb not dy'gol kenedhlek po dy'gol poblek
  a-lemmyn.
- Dewisyans yw determystyk: rol-gwari kemyskys pub ranndir rag pub jynn,
  menegys gans an dydh leel. An keth dydh a re an keth imach wosa dasweles,
  ha timer kellys ny wra an troyll mos yn-mes a gesskrif.

## Honanieth dylans ha'n or skoodhya

Versyon an produkt yw anserghogol dhyworth versyon sylfa Debian. Dylansow
boyntel (`1.0.1`, `1.0.2`) a gudh media dasdrehevys po ewnadhow installyer na
janj tren an produkt. Sylfa Debian nowydh a dheu ha bos dylans MyrddinOS
byghan po meur nowydh gans fordh ugradya dogvennys; ny wra an sylfa bos
gwayes yn kosel yn-dann versyon a-lemmyn bythkweth.

Debian a brovi an ekosystem pakasow ha'n process diogeledh. MyrddinOS a brovi
enep an produkt ha valsya dylans. Dogvennaeth fenten Debian a drig awtoritaf
rag pakasow unnik.
