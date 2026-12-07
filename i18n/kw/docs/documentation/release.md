# Process dylans

<p class="mrd-kicker">Versyona, yetys ha artefaktys</p>

MyrddinOS a dhevnydh versyon produkt ha hanow-kod, anserghogol dhyworth
versyon sylfa Debian:

```text
MyrddinOS 1.0 (Afallon)
Base: Debian 13 "trixie"
```

## Versyona

`/etc/os-release` a dheg honanieth an produkt:

```text
NAME="MyrddinOS"
VERSION="1.0 (Afallon)"
VERSION_ID="1.0"
VERSION_CODENAME=afallon
ID=myrddinos
ID_LIKE=debian
DEBIAN_CODENAME=trixie
```

Dylansow boyntel (`1.0.1`, `1.0.2`) a gudh media dasdrehevys po ewnadhow
installyer na janj tren an produkt. Sylfa Debian nowydh a dheu ha bos dylans
MyrddinOS byghan po meur nowydh gans fordh ugradya dogvennys. Ny wra an sylfa
bos gwayes yn kosel yn-dann versyon a-lemmyn bythkweth.

## Artefaktys

| Artefakt | Henwel |
| --- | --- |
| ISO hybrid | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Checksum | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Sinesig | Sinesig dhelergh pan vo alhwedhow sineys |
| SBOM | CycloneDX po SPDX pub dylans |
| Provenyans | Testyans SLSA-style pub dylans |
| Notys dylans | Kerdhwel skoodhys, kudynnow aswonys, delta pakasow |

Label volum an ISO yw `MYRDDINOS_1_0_AFALLON`.

## Yetys dylans

Drehevyans sewen nyns yw dylans. An yetys a-dhann a dal bos passys kyns dylans poblek
skoodhys.

### Kyns an drehevyans

- [ ] `make verify` a dremen.
- [ ] `python scripts/wallpapers.py verify` a dheriv 90 imach orth 3840×2160.
- [ ] `wallpapers/ATTRIBUTION.md` ha `MANIFEST.json` yw a-lemmyn.
- [ ] `os-release`, `lsb-release`, `issue`, `motd`, `auto/config` ha'n
      dhogvennaeth a gesskrif war an versyon ha'n hanow-kod.
- [ ] Rolow pakasow a gesskrif gans Debian 13, heb removyansow kosel.
- [ ] An preseed ny syns ger-tremen dre dhefowt na sekret.
- [ ] Fordh ugradya an drehevyans skoodhys kyns yw dogvennys.

### Drehevel ha prevya

- [ ] Drehevyans glan y'n kontayner Debian 13 pynnys.
- [ ] Boutya an esedh byw war UEFI.
- [ ] Installya war UEFI, gans ha heb `/home` diberthys.
- [ ] Prevya an installyans LUKS2 UEFI-hepken dre dhefowt, geryow-tremen an
      kynsa bout, rollyans TPM, kopia-gwitha alhwedh quilheans ha resegva
      Secure Boot/MOK.
- [ ] Prevya ynsela TOTP ha FIDO2 war LightDM ha alhwedher skrin XFCE, ha'n
      modh resek FIDO2 res rag dasweles.
- [ ] Prevya Wi-Fi, Ethernet, sons, hokya/dihokya, pryntya ha Bluetooth war
      vatriks kedhwel an dylans.
- [ ] Prevya an dhew dhesedhans XFCE ha filtr ranndir an papir fos.
- [ ] Prevya `apt update`, `unattended-upgrades --dry-run` ha nowedhyans
      diogeledh.
- [ ] Prevya rendrya LightDM, Plymouth ha GRUB.
- [ ] Kovadhwgh patronyow kedhwel, versyonow firmware ha sywyansow.

### Dyllo

- [ ] Genna checksums SHA-256.
- [ ] Genna SBOM ha provenyans.
- [ ] Sine an ISO, checksums ha metadata an repodory.
- [ ] Dyllo notys dylans ha matriks skoodhya.
- [ ] Dyllo an fenten ha kevrynow drehevel.
- [ ] Derivas an venester skoodhya ha'n dydh diwedh-bewnans.

## Studh a-lemmyn

MyrddinOS 1.0 (Afallon) yw **y'n valsya diwedha**. Gwedhen an adapthans ha'n
kynsa drehevyans ISO yw kowal; an imach a vout dhe desktop byw XFCE gans
merkya MyrddinOS, an dhew dhesedhans a skwych yn fyw, ha troyll an papir fos a
ober.

An matriks kowal installya/dasweles/kedhwel, repodory sineys, SBOM ha linen
provenyans yw hwath ow kortos. Bys pan dremenvo an yetys na, kyns-dylans yw
1.0 ha nyns yw omgemmeryans skoodhya produyans profys.

An [folen Iskarga](../download.md) yw an le awtoritaf rag kavadowder dylans ha
manylyon an imach.
