# Arkitektura

<p class="mrd-kicker">Produktuaren eta eraikuntzaren arkitektura</p>

MyrddinOS **Debianetik eratorritako produktu-plataforma** bat da, ez Debian fork
bat. Arkitekturak nahita mantentzen ditu upstream pakete-ekosistema,
segurtasun-prozesua eta ABI, aldi berean marka, balio lehenetsiak,
instalatzaile-profila, mahaigaineko esperientzia eta argitalpen-pipelinea
dituelarik.

## Produktuaren identitatea

| Elementua | Balioa |
| --- | --- |
| Izena | MyrddinOS |
| Argitalpena | 1.0 |
| Kode-izena | Afallon |
| Oinarria | Debian 13 "trixie" |
| Mahaigaina | XFCE 4.20 |
| Init | systemd |
| Arkitektura nagusia | amd64 |
| Aurreikusitako arkitektura | arm64 |
| ISO izena | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| ISO bolumen-etiketa | `MYRDDINOS_1_0_AFALLON` |

`Myrddin` Merlinen galeserazko izena da. `Myrddin Wyllt` "Merlin Basatia" esan
nahi du; izenak figura hori omentzen du. Produktua Erresuma Batuan zentratutako
Debianekin bateragarria den mahaigaina da, segurtasun-jarrera sendoarekin eta
nahita delta txikiarekin.

## Diseinu-arauak

1. **Mantendu substratua upstream.** Kernela, glibc eta pakete-kudeatzailea
   Debianenak dira. MyrddinOSek produktu-geruza aldatzen du: marka, balio
   lehenetsiak, instalatzaile-profilak, firmwarearen gaitzea, segurtasun-politika
   eta lehen alderdiko produktuak.
2. **Oinarri bat, hainbat produktu.** Eraikuntza-zuhaitz bera mahaigain, garatzaile
   eta zerbitzari erabilerarako antolatuta dago. Mahaigaina da 1.0-ren helburu
   aktiboa; beste profilak dokumentatutako zirriborroak dira.
3. **Balio lehenetsi seguruak, aldarrikapen zintzoak.** Erabili Debian egonkorra,
   pakete-multzo fokuratu bat, segurtasun-eguneratze automatikoak, instalazio
   zifratuak eta probatutako berreskuratzea. Ez aldarrikatu FIPS, NCSC onespena
   edo CIS betetzea.
4. **Ez dago derrigorrezko hodeirik edo telemetriarik.** Ez da konturik behar, ez
   da lehen alderdiko telemetriarik biltzen eta ez da hodei-zerbitzurik behar
   mahaigaina erabiltzeko. Firefoxen telemetria eta ikerketak politikaz
   desgaituta daude.
5. **Eraikuntzak errepikagarriak izan behar dira.** Eraikuntzak Debian 13
   edukiontzi finkatu batean exekutatzen dira. Sinatutako biltegiek, SBOMek eta
   jatorriak laguntza duen argitalpen publiko baterako atariak dira, ez gaur
   egungo aldarrikapenak.
6. **Mahaigaina itzulgarria da.** Bi diseinuak profil osoak dira komando-lerroko
   interfaze baten atzean, beraz aldatzeak ez du inoiz berriro instalatzea
   eskatzen.

## Eraikuntza-pipelinea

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

Eraikuntza-ostalaria ez da produktua. `build/build.sh` eta `build/build.ps1`
edukiontzia biltzen dute; `auto/config`, `auto/build` eta `auto/clean`
live-build-en sarrera-puntuak dira.

## Mahaigaineko pila

| Geruza | Aukera | Zergatik |
| --- | --- | --- |
| Pantaila-kudeatzailea | LightDM + GTK greeter | Debian/XFCE estandarra, arina, gaian jar daitekeena |
| Saioa | XFCE 4.20 | Arina, ezaguna, txostenaren gomendioa |
| Leiho-kudeatzailea | XFWM4 Arc-Dark-ekin | Konposatzea, snap/tile, gai koherentea |
| Panela | XFCE panela, bi profil | Windows eta macOS antzekoa, shell forkaturik gabe |
| Abiarazlea | Whisker Menu | Bilaketa bidezkoa, ezaguna, XFCE natiboa |
| Gaiaren oinarria | Arc-Dark + Papirus-Dark | Osoa, Debianen paketatuta, koherentea |
| Tipografiak | Inter UI, JetBrains Mono, Noto fallback | Irakurgarria eta Debianen paketatuta |
| Audioa | PipeWire + WirePlumber | Debian mahaigaineko pila egungoa |
| Sarea | NetworkManager | Mahaigaineko Wi-Fi, VPN eta applet euskarria |
| Inprimatzea | CUPS + system-config-printer | Eguneroko erabilerarako baldintza |
| Eguneratzeak | unattended-upgrades (segurtasuna) | Segurtasun-mantentze automatikoa |

Bi panel-profil oso daude
`config/includes.chroot/usr/share/myrddinos/layouts/` bidean:

- `windows` — beheko ataza-barra, Whisker menua, abiarazle azkarrak,
  zeregin-zerrenda.
- `macos` — goiko egoera-barra, lan-espazioen orriak, beheko dock zentratua eta
  beti ikusgai.

Instalatutako lehenetsia `windows` da. `myrddinos-layout`-ek hautatutako profila
erabiltzailearen XFCE konfiguraziora kopiatzen du, leiho-botoien diseinua ezartzen
du eta panela berrabiarazten du. Go/Fyne ongietorri-aplikazioa biltegi bereizia da
eta CLI hau deitzen du.

## Profilak

MyrddinOS substratu komun baten inguruan egituratuta dago, manifestu bereiziekin:

| Profila | Egoera | Helburua |
| --- | --- | --- |
| Mahaigaina | Aktiboa 1.0-rako | Erabiltzaile arruntaren XFCE mahaigaina |
| Garatzailea | Dokumentatutako zirriborroa | IDE/tresna-katea eta garatzaile-balio lehenetsiak |
| Zerbitzaria | Dokumentatutako zirriborroa | Bururik gabeko zerbitzu-profila |

Mahaigaineko irudia da lehen argitalpen-helburua. Garatzaile eta zerbitzari
profilak eraikuntza-zuhaitzean daude, substratua berrarkitektatu behar ez izateko
aktibo bihurtzen direnean.

## Horma-paper sistema

- 90 argazki, Ingalaterra, Gales, Eskozia, Ipar Irlanda, Irlandako Errepublika,
  Kornualles, Man uhartea, Bretainia eta Euskal Herriko bakoitzetik hamar, gehi
  egun nazionaletarako argazki zehatzak.
- Eskualde-karpetetan gordeta `/usr/share/backgrounds/myrddinos/<region>/`
  azpian.
- 3840×2160 JPEG, Wikimedia Commons jatorrizkoetatik erdian moztuta,
  egiletza-adierazpenarekin eta makinek irakur dezaketen manifestu batekin.
- `localiser-highlights` da erakutsitako horma-paperaren jabea. Eguneko irudia 366
  eguneko egutegi batetik hautatzen du, aplikatzen du, eta gero tokiaren
  deskribapena, aipuak eta egun nazional edo jaiegun modernoko oharrak gehitzen
  ditu.
- Hautaketa deterministikoa da: makinako eskualde bakoitzeko erreprodukzio-zerrenda
  nahasia, tokiko dataren arabera indexatua. Egun berak irudi bera ematen du
  berrabiarazi ondoren, eta galdu den tenporizadore batek ez du txandakatzea
  desinkronizatzen.

## Argitalpen-identitatea eta laguntza-muga

Produktuaren bertsioa Debianen oinarri-bertsiotik independentea da. Puntuzko
argitalpenek (`1.0.1`, `1.0.2`) berreraikitako euskarria edo
instalatzaile-konponketak estaltzen dituzte. Debian oinarri berri bat MyrddinOS bertsio txiki
edo nagusi berri bihurtzen da, dokumentatutako eguneratze-bidearekin; oinarria ez
da inoiz isilka aldatzen lehendik dagoen bertsio baten azpian.

Debianek pakete-ekosistema eta segurtasun-prozesua ematen ditu. MyrddinOSek
produktu-azalera eta argitalpenaren baliozkotzea ematen ditu. Pakete
indibidualetarako, Debianen upstream dokumentazioak du azken hitza.
