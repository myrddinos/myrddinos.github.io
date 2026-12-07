# Proses feaysley

<p class="mrd-kicker">Lhiegganaghey, giatyn as artefactyn</p>

Ta MyrddinOS goaill ymmyd jeh lhieggan product as cood-ennym, neuchrogheydagh jeh
lhieggan bun Debian:

```text
MyrddinOS 1.0 (Afallon)
Base: Debian 13 "trixie"
```

## Lhiegganaghey

Ta `/etc/os-release` goaill enney y product:

```text
NAME="MyrddinOS"
VERSION="1.0 (Afallon)"
VERSION_ID="1.0"
VERSION_CODENAME=afallon
ID=myrddinos
ID_LIKE=debian
DEBIAN_CODENAME=trixie
```

Ta point releases (`1.0.1`, `1.0.2`) coodaghey media aahroggit ny lhiassagheyn
soiaghder nagh vel caghlaa train y product. Ta bun Debian noa çheet dy ve ny
feaysley beg ny mooar MyrddinOS lesh raad ardaghey docamadit. Cha nel y bun dy
bragh er ny scughey dy chiun fo lhieggan ta ayn.

## Artefactyn

| Artefact | Enmys |
| --- | --- |
| ISO hybrid | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Checksum | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Screeuys | Screeuys scarrit tra vees ogheryn screeu ayn |
| SBOM | CycloneDX ny SPDX gagh feaysley |
| Provenance | Attestation SLSA-style gagh feaysley |
| Noteyn feaysley | Yiarnrey lesh cooney, issues er fys, delta pacqueydyn |

She `MYRDDINOS_1_0_AFALLON` label volume yn ISO.

## Giatyn feaysley

Cha nel troggal rahoil ny feaysley. Ta ny giatyn shoh bentyn roish feaysley
pobbylagh lesh cooney.

### Roish y troggal

- [ ] `make verify` cheet trooid.
- [ ] `python scripts/wallpapers.py verify` soilshaghey 90 jalloo ec 3840×2160.
- [ ] Ta `wallpapers/ATTRIBUTION.md` as `MANIFEST.json` roie.
- [ ] Ta `os-release`, `lsb-release`, `issue`, `motd`, `auto/config` as y doamadys
      coardail er y lhieggan as y cood-ennym.
- [ ] Ta rollyn pacqueydyn çheet trooid rish Debian 13, fegooish scughey dy chiun.
- [ ] Cha nel fockle arrey cadjin ny secret 'sy preseed.
- [ ] Ta raad ardaghey y troggal roish y troggal shoh lesh cooney docamadit.

### Troggal as prowal

- [ ] Troggal glen 'sy container Debian 13 pinnit.
- [ ] Cur y session bio er bun er UEFI.
- [ ] Cur stiagh er UEFI, lesh as fegooish `/home` er lheh.
- [ ] Prowal y soiaghey LUKS2 UEFI ny lomarcan, fockle arrey y chied gholl er bun,
      cur stiagh TPM, coip hickyrys ogher aagheddyn as immeeaght Secure Boot/MOK.
- [ ] Prowal loggal stiagh TOTP as FIDO2 er LightDM as locker scaailan XFCE, as y
      modus eignit fosley FIDO2 er goll er bun.
- [ ] Prowal Wi-Fi, Ethernet, sheean, suspend/resume, clou as Bluetooth er matrix
      yiarnrey y feaysley.
- [ ] Prowal y daa chummey XFCE as filter ard pabyryn boalley.
- [ ] Prowal `apt update`, `unattended-upgrades --dry-run` as noaaghey shickyrys.
- [ ] Prowal rendering LightDM, Plymouth as GRUB.
- [ ] Screeu modellyn yiarnrey, lhiegganyn firmware as results.

### Soilshaghey

- [ ] Croo checksumyn SHA-256.
- [ ] Croo SBOM as provenance.
- [ ] Screeu yn ISO, ny checksumyn as metadata y stoyr.
- [ ] Soilshaghey noteyn feaysley as y matrix cooney.
- [ ] Soilshaghey y bun as coyrleyn troggal.
- [ ] Fogrey yn window cooney as date jerrey bea.

## Staid roie

Ta MyrddinOS 1.0 (Afallon) **ayns shickyraghey jerrinagh**. Ta billey y chliaghtey
as y chied troggal ISO slane; ta'n jalloo goll er bun gys desktop XFCE bio lesh
brandalys MyrddinOS, ta'n daa chummey caghlaa bio, as ta cassey ny pabyryn boalley
gobbraghey.

Ta'n matrix slane soiaghey/aahoshiaghey/yiarnrey, stoyr screeuit, SBOM as pipeline
provenance foast gyn jerrey. Derrey vees ny giatyn shen harrish, cha nel 1.0 agh
roie-feaysley as cha nel gealltanas cooney gientynagh er ny chur.

She [y duillag laadey neose](../download.md) yn ynnyd oikoil son ry-gheddyn y
feaysley as mynphointyn y jalloo.
