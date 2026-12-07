# Segurtasuna eta pribatutasuna

<p class="mrd-kicker">Balio lehenetsiak, bermeak eta mugak</p>

MyrddinOSek Debian 13-ren segurtasun-prozesua heredatzen du eta produktu-balio
lehenetsiak gehitzen dizkio. Orri honek inplementatuta dagoena aurreikusitakotik
bereizten du, proiektuak gehiegizko aldarrikapenik egin ez dezan.

## Oinarria eta eguneratzeak

- Debian 13 "trixie" egonkorra, `main`, `contrib`, `non-free` eta
  `non-free-firmware` konfiguratuta.
- Debian segurtasun-artxiboa gaituta dago.
- `unattended-upgrades` Debian segurtasun-jatorrietarako konfiguratuta dago.
- MyrddinOS APT hook batek `unattended-upgrade-shutdown` zerbitzua maskaratzen du,
  aldizkako eguneratzeak gaituta mantenduz, beraz zain dagoen
  itzaltze-egiaztapen batek ezin du Synaptic, App Catalogue edo `apt-get` blokeatu
  mahaigainean.
- Berrabiarazte automatikoak desgaituta daude. Erabiltzaileek eta
  administratzaileek kontrolatzen dute berrabiaraztearen unea.
- `needrestart`-ek eguneratze baten ondoren berrabiarazi behar diren zerbitzuak
  azaleratzen ditu.

## Sarbidea eta zerbitzuak

- Ez dago OpenSSH zerbitzaririk mahaigaineko irudian.
- Ez dago entzuten duen sare-zerbitzu lehenetsirik mahaigainaren ohiko mDNS,
  NetworkManager eta inprimaketa-pilaz gain.
- LightDM gonbidatu-kontua desgaituta dago.
- Root saio-hasiera ez dago gaituta instalatzailearen preseed bidez.
- Ez dago pasahitz lehenetsirik preseed-en txertatuta. Gainbegiratu gabeko
  instalazioek tokiko hash bat eman behar dute.
- `sudo` lehen erabiltzailearentzat eskuragarri dago, Debian mahaigain batean
  ohikoa den bezala.

## Kernelaren eta sarearen balio lehenetsiak

`/etc/sysctl.d/90-myrddinos-desktop.conf` fitxategiak mahaigaineko balio
lehenetsi kontserbadoreak ezartzen ditu:

- `kernel.kptr_restrict=1`, `kernel.dmesg_restrict=1`
- `kernel.yama.ptrace_scope=1`
- hardlink, symlink, FIFO eta fitxategi arrunt babestuak
- alderantzizko bidearen iragazketa eta SYN cookieak
- ICMP birbideratzeak ez onartzea ez bidaltzea

Hauek mahaigaineko balio lehenetsiak dira, ez zerbitzari-profil gogortu bat.
`ptrace` behar duen garatzaile batek aldi baterako jaitsi dezake esparrua `sudo`
erabiliz.

## Mahaigaineko pribatutasuna

- Firefoxen telemetria, ikerketak, Pocket, babesle bidezko gune nagusiak eta
  babesle bidezko edukia politikaz desgaituta daude.
- Firefoxen AI hobetzeak `AIControls` politikaren bidez blokeatzen dira; Global
  Privacy Control eta Do Not Track gaituta daude.
- Firefox eta Thunderbird britainiar ingelesera lehenespena dute hautatutako
  hizkuntza paketatuta ez dagoenean, inoiz ez estatubatuar ingelesera.
- LibreOffice erabiltzailearen lokalera, monedara eta data-eredura lehenespena du,
  britainiar ingeleseko ordezkoarekin.
- Ez dago MyrddinOS telemetria-agenterik, ez konturik behar eta ez hodeiarekiko
  mendekotasunik.
- Ez dago Debian `popularity-contest`-en parte-hartzerik.

## Disko-zifratzea, Secure Boot eta saio-hasierako faktoreak

Instalatzaile lehenetsiak UEFI soilik GPT diseinua sortzen du, 1 GiB-ko EFI
sistema-partizioarekin eta LUKS2-rekin zifratutako LVM bolumen-talde batekin, root
eta swap dituena.

- Instalatzaileak diskoaren pasahitza eskatzen du. Ez dago bootstrap pasahitzik
  preseed-en edo ISOan txertatuta.
- Ongietorri-aplikazioaren **Segurtasuna eta berreskuratzea** orriak sinatutako
  systemd-boot + UKI katea, MOK erregistroa, TPM 2.0 PCR 0+7+11 zigilatzea eta
  berreskuratze-gakoa kudeatzen ditu.
- Aukerako TOTP eta FIDO2 saio-hasierako faktoreak PAM pila LightDM eta
  `xfce4-screensaver`-erako aktibatu aurretik egiaztatzen dira.
- FIDO2 gako bat LUKS2-n erregistratzen bada, TPM2 eta pasahitzaren slotak
  kentzen dira eta gakoa ukitzea beharrezkoa da abio bakoitzean.
  Berreskuratze-gakoak larrialdiko ordezko izaten jarraitzen du.
- Secure Boot eta PCR sinatze-gakoak RSA-4096 dira. ML-DSA ez da erabilgarria UEFI
  Secure Boot, shim/MOK edo TPM 2.0-rako egungo hardwarean. ML-DSA-87 tokiko TLS
  CArako soilik erabiltzen da.

## Ziurtagiriaren eta SSH ostalari-gakoen balio lehenetsiak

MyrddinOSek tokian sortutako zerbitzari-gakoak NIST P-521 kurbaren gainean
(`secp521r1`) sortzen ditu. RSA eta Ed25519 ez dira lehenespenez sortzen.

- Debianen ziurtagiri-sortzailea adabakitua dago P-521 gakoak SHA-512-rekin
  sortzeko.
- Snakeoil ziurtagiri lehenetsia instalazio bakoitzeko sortzen da. OpenSSL 3.5+
  bertsioak ML-DSA-87 agerian uzten duenean, ziurtagiriak tokiko ML-DSA-87 CA
  batek sinatutako P-521 subjektu-gako bat du. OpenSSL bertsio zaharrek P-521
  ECDSA auto-sinatutako ziurtagiri batera jotzen dute.
- Lehen abioako zerbitzu batek snakeoil ziurtagiria birsortzen du, makina
  bakoitzak gako bakarra izan dezan eraikuntza-irudiaren gakoa partekatu
  beharrean.
- OpenSSH badago, P-521 ECDSA ostalari-gako bat soilik mantentzen da; RSA, DSA eta
  Ed25519 ostalari-gakoak kendu edo ordezkatzen dira.

## Proiektuak zer ez duen aldarrikatzen

MyrddinOSek une honetan ez du aldarrikatzen:

- FIPS baliozkotzea, NCSC onespena edo CIS ziurtagiria;
- bitetik bitera erreproduzi daitezkeen eraikuntzak;
- Bilberryk sinatutako Secure Boot shimak edo makina bakoitzerako erabat
  sinatutako abio-katea;
- Debianen onespena;
- 1.0 (Afallon) bertsiorako ekoizpen-laguntzaren konpromisoa.

Debian paketeen, AppArmorren, nftablesen edo sysctl fitxategi baten presentziak ez
du aldarrikapen horien frogarik ematen. Sinatutako biltegiak, SBOM bat eta jatorria
laguntza duen argitalpen publikoaren aurreko argitalpen-atariak dira.

## Segurtasun-arazo bat jakinaraztea

Segurtasun-kontaktu publikoa ez dago oraindik martxan. Argitalpena baino lehen,
proiektuak gainbegiratutako helbide bat argitaratuko du, adibidez
`security@myrddinos.org`, eta ezagutarazte-politika bat, irismena,
erantzun-helburuak, txosten zifratuak, koordinazioa eta kreditua estaliko
dituena.

Lehen txosten erabilgarri batek kaltetutako bertsioa, osagaia, erreproduzi
daitekeen proba-kasu bat eta eragina barne hartzen ditu. Ez sartu kredentzialik,
bezero-daturik edo hirugarrenen datu pertsonalik. Gutxieneko kontzeptu-proba bat eta
eraikuntza-identifikatzaile zehatza eranskin handi bat baino erabilgarriagoak
dira.
