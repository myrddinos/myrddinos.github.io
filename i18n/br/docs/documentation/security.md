# Surolded ha buhez prevez

<p class="mrd-kicker">Arventennoù dre ziouer, gwarantoù ha bevennoù</p>

MyrddinOS a zegemer argerzh surentez Debian 13 hag a ouzhpenn arventennoù dre
ziouer ar produ. Ar bajenn-mañ a zisrann ar pezh a zo sevenet diouzh ar pezh a
zo raktreset, evit na c'houlennfe ket ar raktres re.

## Diazez hag hizivadurioù

- Debian 13 "trixie" stabil, gant `main`, `contrib`, `non-free` ha
  `non-free-firmware` kefluniet.
- Diell surentez Debian a zo enaouet.
- `unattended-upgrades` a zo kefluniet evit orinoù surentez Debian.
- Ur c'hrog APT MyrddinOS a guzh ar servij `unattended-upgrade-shutdown` en ur
  zerc'hel an hizivadurioù termenek enaouet, evit na c'hellfe ket ur gwiriañ
  adloc'hañ o c'hortoz stankañ Synaptic, Katalog ar Meziantoù pe `apt-get` war
  ar burev.
- An adloc'hañ emgefre a zo diweredekaet. An implijerien hag ar verourien a
  reol pegoulz adloc'hañ.
- `needrestart` a ziskouez ar servijoù o deus ezhomm bezañ adloc'het goude un
  hizivadur.

## Haeziadur ha servijoù

- Servijer OpenSSH ebet e skeudenn ar burev.
- Servij rouedad selaou dre ziouer ebet estreget mDNS, NetworkManager ha berniad
  mouladur boas ar burev.
- Kont degemer LightDM a zo diweredekaet.
- Kevreadur root n'eo ket enaouet gant preseed ar staler.
- N'eus ger-tremen dre ziouer ebet enskrivet er preseed. An staliadurioù hep
  evezhiañ a rank reiñ ur hash lec'hel.
- `sudo` a zo hegerz d'ar c'hentañ implijer, evel boas evit ur burev Debian.

## Arventennoù dre ziouer ar c'hernelezh hag ar rouedad

`/etc/sysctl.d/90-myrddinos-desktop.conf` a laka arventennoù burev mirour:

- `kernel.kptr_restrict=1`, `kernel.dmesg_restrict=1`
- `kernel.yama.ptrace_scope=1`
- ereoù kalet, ereoù sin, FIFO ha restroù boas gwarezet
- siloñ ar roudoù enep ha cookies SYN
- na zegemerer na kas ICMP adheñchañ

Arventennoù burev eo, n'eo ket ur profil servijer kaletaet. Un diorroer en deus
ezhomm `ptrace` a c'hell izelaat ar bevenn en un doare padennek gant `sudo`.

## Buhez prevez ar burev

- Telemetriezh Firefox, ar studioù, Pocket, al lec'hiennoù pennañ paeroniet hag
  an endalc'h paeroniet a zo diweredekaet dre bolitikerezh.
- Gwellaennoù IA Firefox a zo stanket dre bolitikerezh `AIControls`; Global
  Privacy Control ha Do Not Track a zo enaouet.
- Firefox ha Thunderbird a ya da saozneg Breizh-Veur dre ziouer pa n'eo ket
  paket ar yezh dibabet, biken da saozneg SUA.
- LibreOffice a ya da lec'heladur, moneiz ha patrom deiziad an implijer dre
  ziouer, gant saozneg Breizh-Veur da adeil.
- N'eus ket a wazour telemetriezh MyrddinOS, a c'houlenn kont pe a zalc'h war
  ar c'houmoul.
- Kenskoazell ebet da `popularity-contest` Debian.

## Sifradur ar bladenn, Secure Boot ha faktorioù kevreañ

Ar staler dre ziouer a grou un tres GPT UEFI hepken gant ur rannadur reizhiad
EFI a 1 GiB hag ur strollad volum LVM sifret gant LUKS2 ennañ gwrizienn ha swap.

- Ar staler a c'houlenn frazezenn ar bladenn. N'eus ger-tremen loc'hañ ebet
  enskrivet er preseed pe en ISO.
- Pajenn **Surolded hag adreizhañ** ar meziant degemer a ver ar chadenn sinet
  systemd-boot + UKI, an enskrivadur MOK, sieladur TPM 2.0 war PCR 0+7+11 hag ar
  c'helc'h adreizhañ.
- Faktorioù kevreañ TOTP ha FIDO2 diret a vez gwiriekaet a-raok ma vez enaouet
  ar berniad PAM evit LightDM ha `xfce4-screensaver`.
- Mard eo enskrivet ur c'helc'h FIDO2 e LUKS2, e vez tennet ar slotioù TPM2 ha
  frazezenn ha ret e vo stekiñ ouzh ar c'helc'h da bep loc'hañ. Ar c'helc'h
  adreizhañ a chom an adeil a dizhent.
- Alc'hwezioù sinañ Secure Boot ha PCR a zo RSA-4096. ML-DSA n'eo ket
  implijadus evit Secure Boot UEFI, shim/MOK pe TPM 2.0 war ar pereziant a-vremañ.
  ML-DSA-87 a vez implijet hepken evit ar CA TLS lec'hel.

## Arventennoù dre ziouer ar sertifikadoù hag an alc'hwezioù ostiz SSH

MyrddinOS a c'henel alc'hwezioù servijer krouet en ul lec'hel war grommenn NIST
P-521 (`secp521r1`). RSA hag Ed25519 ne vezont ket ganet dre ziouer.

- Generator sertifikadoù Debian a zo bet kemmet evit genel alc'hwezioù P-521
  gant SHA-512.
- Ar sertifikad snakeoil dre ziouer a vez ganet evit pep staliadur. Pa laka
  OpenSSL 3.5+ ML-DSA-87 war wel, ar sertifikad en deus un alc'hwez danvez P-521
  sinet gant ur CA ML-DSA-87 lec'hel. An handelvoù OpenSSL koshoc'h a ya
  war-du ur sertifikad emsinet P-521 ECDSA.
- Ur servij loc'hañ kentañ a adgenel ar sertifikad snakeoil evit ma'z afe un
  alc'hwez dibar da bep ardivink e-lec'h rannañ alc'hwez ar skeudenn savadur.
- Pa vez OpenSSH, al alc'hwez ostiz P-521 ECDSA hepken a virer; alc'hwezioù
  ostiz RSA, DSA hag Ed25519 a vez tennet pe erlec'hiet.

## Petra ne c'houlenn ket ar raktres

Ne c'houlenn ket MyrddinOS bremañ:

- gwiriekaat FIPS, aotre NCSC pe sertifikad CIS;
- savadurioù adc'hanadus bit-ha-bit;
- shimoù Secure Boot sinet gant Bilberry pe ur chadenn loc'hañ sinet a-bezh
  evit pep mekanik;
- skoazell Raktres Debian;
- ur c'homprad da skoazellañ ar produ evit 1.0 (Afallon).

Bezañs pakadoù Debian, AppArmor, nftables pe ur restr sysctl n'eo ket ur brouenn
eus ar goulennoù-se. Dielloù sinet, un SBOM hag ar provadur a zo treuzoù
embann raktreset a-raok un embannadur foran skoret.

## Danevelliñ ur gudenn surentez

An darempred surentez foran n'eo ket oberiant c'hoazh. A-raok an embannadur, ar
raktres a embanno ur chomlec'h evezhiet evel `security@myrddinos.org` hag ur
bolitikerezh diskuliañ a c'holoio an dachenn, ar palioù respont, an danevelloù
sifret, ar c'henurzhiañ hag ar meneg.

Un danevell kentañ talvoudus a ginnig an handelv tizhet, an elfenn, ur c'heidenn
amprouiñ a adc'han ar gudenn hag an efed. Na lakaat ket anvadurioù, roadennoù
pratikoù pe roadennoù personel tredeog. Ur brouennadur bihanañ eus ar meizad hag an anvadur
resis eus ar savadur a zo talvoudusoc'h evit un stagadenn vras.
