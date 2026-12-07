# Ard-obbrinys

<p class="mrd-kicker">Ard-obbrinys product as troggal</p>

She **ardan product ta çheet ass Debian** eh MyrddinOS, cha nel fork Debian. Ta'n
ard-obbrinys freayll ecosystem pacqueydyn, proses shickyrys as ABI upstream dy
chiarail, choud's ta'n brand, reighyn cadjin, profaal soiaghey, eiyrtys desktop as
pipeline feaysley echey.

## Enney y product

| Nhee | Brig |
| --- | --- |
| Ennym | MyrddinOS |
| Feaysley | 1.0 |
| Cood-ennym | Afallon |
| Bun | Debian 13 "trixie" |
| Desktop | XFCE 4.20 |
| Init | systemd |
| Ard-obbrinys primaragh | amd64 |
| Ard-obbrinys plannit | arm64 |
| Ennym ISO | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Label volume ISO | `MYRDDINOS_1_0_AFALLON` |

She `Myrddin` ennym Bretnish Merlin. Ta `Myrddin Wyllt` çhyndaa myr "Merlin y
Feie"; shen y persoon ta'n ennym cur ooashley da. She desktop ta jeerit er y RU,
co-reggyrt rish Debian, lesh staid shickyrys cadjin lajer as delta beg dy chiarail.

## Ruleyn kiarail

1. **Freill y bun-strathey upstream.** She lhien Debian y kernel, glibc as y
   stiureyder pacqueydyn. Ta MyrddinOS caghlaa y straih product: brandalys, reighyn
   cadjin, profaalyn soiaghey, cur firmware ayns bree, polasee shickyrys as producyn
   first-party.
2. **Un vun, shiartanse dy phroducyn.** Ta'n un billey troggal er ny reagh er son
   desktop, troggeyder as reireyder. She'n desktop y target bio jeh 1.0; ta ny
   profaalyn elley nyn stubbyn docamadit.
3. **Reighyn cadjin sauchey, imraaghyn onneragh.** Ymmyd Debian stabyl, çhaglym
   pacqueydyn focusit, noaagheyn shickyrys hene-obbragh, soiagheyn coodit as
   aagheddyn er ny phrowal. Ny jean imraa er FIPS, NCSC approval ny CIS compliance.
4. **Cha nel kay ny telemetry eignit.** Cha nel feme er coontey, cha nel telemetry
   first-party er ny çhaglym as cha nel feme er shirveish kay dy ymmyd yn desktop.
   Ta telemetry as studeyryn Firefox er ny chur magh liorish polasee.
5. **Lhisagh troggalyn ve aachoobragh.** Ta troggalyn roie ayns container Debian
   13 pinnit. Ta stoyryn screeuit, SBOM as provenance nyn giatyn son feaysley
   pobbylagh lesh cooney, cha nel ad nyn imraaghyn mychione jiu.
6. **Ta'n desktop chyndaa-rouail.** Ta'n daa chummey nyn brofaalyn slane fo
   eddyr-voalley linney sarey, myr shen cha nel caghlaa dy bragh geearree
   cur stiagh reesht.

## Pipeline troggal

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

Cha nel y build host y product. Ta `build/build.sh` as `build/build.ps1` coodaghey y
container; she `auto/config`, `auto/build` as `auto/clean` bun-ynnydyn live-build.

## Stack desktop

| Straih | Reih | Kyn-fa |
| --- | --- | --- |
| Stiureyder scaailan | LightDM + GTK greeter | Cadjin Debian/XFCE, eddrym, so-chooishagh |
| Session | XFCE 4.20 | Eddrym, oayllagh, recommendation y report |
| Stiureyder uinnag | XFWM4 lesh Arc-Dark | Compositing, snap/tile, cooish co-reggyrtagh |
| Panel | Panel XFCE, daa phrofaal | Gollrish Windows as macOS, cha nel shell forkit |
| Launcher | Whisker Menu | So-ronsaghey, oayllagh, XFCE-native |
| Bun cooish | Arc-Dark + Papirus-Dark | Slane, pacqueydit ayns Debian, co-reggyrtagh |
| Fontyn | Inter UI, JetBrains Mono, Noto fallback | So-lhaih as pacqueydit ayns Debian |
| Sheean | PipeWire + WirePlumber | Stack desktop Debian roie |
| Moggyl | NetworkManager | Cooney Wi-Fi, VPN as applet desktop |
| Clou | CUPS + system-config-printer | Aghin laa-noon |
| Noaagheyn | unattended-upgrades (shickyrys) | Cummal shickyrys hene-obbragh |

Ta daa phrofaal panel slane soit ayns
`config/includes.chroot/usr/share/myrddinos/layouts/`:

- `windows` — taskbar heese, menu Whisker, launchers tappee, rolley obbyr.
- `macos` — bar staid heose, pager workspace, dock heese ta dy bragh ry-akin as
  soit 'sy chree.

She `windows` y reih cadjin soiaghit. Ta `myrddinos-layout` coipail y profaal er ny
reih ayns reaghys XFCE yn ymmydey, soiaghey cummey buttonyn uinnag as aahoshiaghey
y panel. Ta'n app failt Go/Fyne ny stoyr er lheh as t'eh geamagh er y CLI shoh.

## Profaalyn

Ta MyrddinOS er ny reagh mygeayrt un vun-strathey cadjin lesh manifestyn er lheh:

| Profaal | Staid | Kiarail |
| --- | --- | --- |
| Desktop | Bio son 1.0 | Desktop XFCE son ymmydey cadjin |
| Troggeyder | Stub docamadit | IDE/toolchain as reighyn cadjin troggeyder |
| Reireyder | Stub docamadit | Profaal shirveish gyn kione |

She jalloo y desktop y chied target feaysley. Ta profaalyn y troggeyder as y
reireyder ayns y villey troggal myr shen nagh bee y bun-strathey er ny aachummey tra
vees ad bio.

## Corys pabyryn boalley

- 90 fotograf, jeih ass gagh un jeh Sostyn, Bretin, Nalbin, Nerin Hwoaie,
  Pobblaght Nerin, Yn Chorn, Ellan Vannin, Yn Vritaan as Çheer ny Basc, as
  fotografyn er lheh son laaghyn ashoonagh.
- Er ny hashtey myr coodaghyn ardjyn fo
  `/usr/share/backgrounds/myrddinos/<region>/`.
- JPEG 3840×2160, croppail 'sy chree veih bunneydaghyn Wikimedia Commons, lesh
  enney as manifest so-lhaih liorish greie.
- She lhien `localiser-highlights` y pabyr boalley ta ry-akin. T'eh reih jalloo y
  laa veih claare 366 laa, cur ayns bree eh, as eisht cur rish cur sheese er y
  boayl, quotes as notey erbee noa-emshiragh mychione laa ashoonagh ny laa seyr.
- Ta'n reihys shickyr: playlist meshtit gagh greie son gagh ard, er ny indexaghey
  liorish y date ynnydagh. Ta'n un laa cur yn un jalloo lurg aahoshiaghey, as cha
  nel timer caillt cur y chassey ass co-reggyrt.

## Enney feaysley as cagliagh y chooney

Ta lhieggan y product neuchrogheydagh jeh lhieggan bun Debian. Ta point releases
(`1.0.1`, `1.0.2`) coodaghey media aahroggit ny lhiassagheyn soiaghder. Ta bun
Debian noa çheet dy ve ny feaysley beg ny mooar MyrddinOS lesh raad ardaghey
docamadit; cha nel y bun dy bragh er ny scughey dy chiun fo lhieggan ta ayn.

Ta Debian cur ecosystem pacqueydyn as proses shickyrys. Ta MyrddinOS cur eaghtyr y
product as shickyraghey feaysley. Ta doamadys upstream Debian foast oikoil son
pacqueydyn er lheh.
