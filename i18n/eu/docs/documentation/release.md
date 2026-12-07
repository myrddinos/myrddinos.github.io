# Argitalpen prozesua

<p class="mrd-kicker">Bertsioak, atariak eta artefaktuak</p>

MyrddinOSek produktu-bertsio bat eta kode-izen bat erabiltzen ditu, Debianen
oinarri-bertsiotik independenteki:

```text
MyrddinOS 1.0 (Afallon)
Base: Debian 13 "trixie"
```

## Bertsioak

`/etc/os-release`-k produktuaren identitatea darama:

```text
NAME="MyrddinOS"
VERSION="1.0 (Afallon)"
VERSION_ID="1.0"
VERSION_CODENAME=afallon
ID=myrddinos
ID_LIKE=debian
DEBIAN_CODENAME=trixie
```

Puntuzko argitalpenek (`1.0.1`, `1.0.2`) berreraikitako euskarria edo
instalatzaile-konponketak estaltzen dituzte, produktu-lerroa aldatzen ez dutenak.
Debian oinarri berri bat MyrddinOS bertsio txiki edo nagusi berri bihurtzen da,
dokumentatutako eguneratze-bidearekin. Oinarria ez da inoiz isilka aldatzen
lehendik dagoen bertsio baten azpian.

## Artefaktuak

| Artefaktua | Izendapena |
| --- | --- |
| ISO hibridoa | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Kontrol-batuketa | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Sinadura | Sinadura bereizia sinatze-gakoak daudenean |
| SBOM | CycloneDX edo SPDX argitalpen bakoitzeko |
| Jatorria | SLSA estiloko egiaztagiria argitalpen bakoitzeko |
| Argitalpen-oharrak | Onartutako hardwarea, arazo ezagunak, pakete-delta |

ISO bolumen-etiketa `MYRDDINOS_1_0_AFALLON` da.

## Argitalpen-atariak

Eraikuntza arrakastatsu bat ez da argitalpen bat. Atari hauek laguntza duen
argitalpen publiko baten aurretik aplikatzen dira.

### Eraikuntza aurretik

- [ ] `make verify` arrakastaz pasatzen da.
- [ ] `python scripts/wallpapers.py verify`-k 90 irudi jakinarazten ditu
      3840×2160-ra.
- [ ] `wallpapers/ATTRIBUTION.md` eta `MANIFEST.json` eguneratuta daude.
- [ ] `os-release`, `lsb-release`, `issue`, `motd`, `auto/config` eta dokumentazioa
      bat datoz bertsioan eta kode-izenean.
- [ ] Pakete-zerrendek Debian 13-ren aurka ebazten dute, isileko kentzerik gabe.
- [ ] Preseed-ek ez du pasahitz lehenetsirik edo sekreturik.
- [ ] Laguntza zuen aurreko eraikuntzaren eguneratze-bidea dokumentatuta dago.

### Eraiki eta probatu

- [ ] Eraikuntza garbia Debian 13 edukiontzi finkatuan.
- [ ] Abiarazi saio bizia UEFI-n.
- [ ] Instalatu UEFI-n, `/home` bereiziarekin eta gabe.
- [ ] Probatu UEFI soilik LUKS2 instalazio lehenetsia, lehen abioako pasahitza, TPM
      erregistroa, berreskuratze-gakoaren segurtasun-kopia eta Secure Boot/MOK
      prozesua.
- [ ] Probatu TOTP eta FIDO2 saio-hasiera LightDM-en eta XFCE
      pantaila-blokeatzailean, eta derrigorrezko FIDO2 abio-desblokeatze modua.
- [ ] Probatu Wi-Fi, Ethernet, audioa, etetea/berrekitea, inprimaketa eta
      Bluetooth argitalpenaren hardware-matrizean.
- [ ] Probatu bi XFCE diseinuak eta horma-paperen eskualde-iragazkia.
- [ ] Probatu `apt update`, `unattended-upgrades --dry-run` eta
      segurtasun-eguneratze bat.
- [ ] Probatu LightDM, Plymouth eta GRUB errendatzea.
- [ ] Erregistratu hardware-ereduak, firmware-bertsioak eta emaitzak.

### Argitaratu

- [ ] Sortu SHA-256 kontrol-batuketak.
- [ ] Sortu SBOMa eta jatorria.
- [ ] Sinatu ISOa, kontrol-batuketak eta biltegiko metadatuak.
- [ ] Argitaratu argitalpen-oharrak eta laguntza-matrizea.
- [ ] Argitaratu iturburu-kodea eta eraikuntza-argibideak.
- [ ] Iragarri laguntza-leihoa eta bizitza-amaierako data.

## Egungo egoera

MyrddinOS 1.0 (Afallon) **azken baliozkotze-fasean** dago. Pertsonalizazio-zuhaitza
eta lehen ISOaren eraikuntza osatuta daude; irudiak XFCE mahaigain bizia abiarazten
du MyrddinOS markarekin, bi diseinuak zuzenean alda daitezke eta horma-paperen
txandakatzeak funtzionatzen du.

Instalazio/berrabiarazte/hardware matrize osoa, sinatutako biltegia, SBOMa eta
jatorri-pipelinea oraindik egiteke daude. Atari horiek gainditu arte, 1.0
aurreargitalpena da eta ez da ekoizpen-laguntzarako konpromisorik eskaintzen.

[Deskarga-orria](../download.md) da erreferentziazko lekua argitalpenaren
eskuragarritasunerako eta irudiaren xehetasunetarako.
