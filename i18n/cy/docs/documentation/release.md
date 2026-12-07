---
title: Proses rhyddhau
description: Fersiynu, enwi arteffactau, gatiau rhyddhau a sefyllfa gefnogaeth MyrddinOS 1.0 (Afallon).
---

# Proses rhyddhau

<p class="mrd-kicker">Fersiynu, gatiau ac arteffactau</p>

Mae MyrddinOS yn defnyddio fersiwn cynnyrch ynghyd â choden, yn annibynnol o
fersiwn sylfaen Debian:

```text
MyrddinOS 1.0 (Afallon)
Base: Debian 13 "trixie"
```

## Fersiynu

Mae `/etc/os-release` yn cario hunaniaeth y cynnyrch:

```text
NAME="MyrddinOS"
VERSION="1.0 (Afallon)"
VERSION_ID="1.0"
VERSION_CODENAME=afallon
ID=myrddinos
ID_LIKE=debian
DEBIAN_CODENAME=trixie
```

Mae rhyddhau pwynt (`1.0.1`, `1.0.2`) yn cwmpasu cyfryngau wedi'u hailadeiladu
neu atgyweiriadau gosodwr nad ydynt yn newid y trên cynnyrch. Mae sylfaen Debian
newydd yn dod yn rhyddhau bach neu fawr newydd MyrddinOS gyda llwybr uwchraddio
wedi'i ddogfennu. Ni symudir y sylfaen yn dawel o dan fersiwn sy'n bodoli.

## Arteffactau

| Arteffact | Enwi |
| --- | --- |
| ISO hybrid | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Swm gwirio | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Llofnod | Llofnod ar wahân unwaith y bydd allweddi llofnodi yn bodoli |
| SBOM | CycloneDX neu SPDX fesul rhyddhau |
| Provenance | Tystlythyrau arddull SLSA fesul rhyddhau |
| Nodiadau rhyddhau | Caledwedd a gefnogir, problemau hysbys, delta pecynnau |

Label cyfrol yr ISO yw `MYRDDINOS_1_0_AFALLON`.

## Gatiau rhyddhau

Nid yw adeilad llwyddiannus yn rhyddhau. Mae'r gatiau canlynol yn berthnasol cyn
rhyddhau cyhoeddus â chefnogaeth.

### Cyn yr adeilad

- [ ] Mae `make verify` yn pasio.
- [ ] Mae `python scripts/wallpapers.py verify` yn adrodd 90 o ddelweddau ar
      3840×2160.
- [ ] Mae `wallpapers/ATTRIBUTION.md` a `MANIFEST.json` yn gyfredol.
- [ ] Mae `os-release`, `lsb-release`, `issue`, `motd`, `auto/config` a'r
      ddogfennaeth yn cytuno ar y fersiwn a'r coden.
- [ ] Mae rhestrau pecynnau'n datrys yn erbyn Debian 13, heb ddileu'n dawel.
- [ ] Nid oes cyfrinair diofyn na chyfrinach yn y preseed.
- [ ] Mae llwybr uwchraddio'r adeilad â chefnogaeth blaenorol wedi'i ddogfennu.

### Adeiladu a phrofi

- [ ] Adeilad glân yn y cynhwysydd Debian 13 wedi'i binio.
- [ ] Cychwyn y sesiwn fyw ar UEFI.
- [ ] Gosod ar UEFI, gyda ac heb `/home` ar wahân.
- [ ] Profi'r gosodiad LUKS2 UEFI yn unig diofyn, cyfrinair cychwyn cyntaf,
      cofrestriad TPM, copi wrth gefn allwedd adfer a llif Secure Boot/MOK.
- [ ] Profi mewngofnodi TOTP a FIDO2 ar LightDM a chlo tîm XFCE, a'r modd datgloi
      cychwyn FIDO2 gorfodol.
- [ ] Profi Wi-Fi, Ethernet, sain, cysgu/deffro, argraffu a Bluetooth ar fatrics
      caledwedd y rhyddhau.
- [ ] Profi'r ddau gynllun XFCE a hidl rhanbarth y papur wal.
- [ ] Profi `apt update`, `unattended-upgrades --dry-run` a diweddariad diogelwch.
- [ ] Profi rendro LightDM, Plymouth a GRUB.
- [ ] Cofnodi modelau caledwedd, fersiynau firmware a chanlyniadau.

### Cyhoeddi

- [ ] Cynhyrchu swmau gwirio SHA-256.
- [ ] Cynhyrchu SBOM a provenance.
- [ ] Llofnodi'r ISO, y swmau gwirio a metadata'r ystorfa.
- [ ] Cyhoeddi nodiadau rhyddhau a'r matrics cefnogaeth.
- [ ] Cyhoeddi'r ffynhonnell a chyfarwyddiadau adeiladu.
- [ ] Cyhoeddi'r ffenestr gefnogaeth a dyddiad diwedd oes.

## Y sefyllfa bresennol

Mae MyrddinOS 1.0 (Afallon) **yn y cam dilysu terfynol**. Mae'r goeden addasu a'r
adeilad ISO cyntaf wedi'u cwblhau; mae'r ddelwedd yn cychwyn i fwrdd gwaith XFCE
byw gyda brandio MyrddinOS, mae'r ddau gynllun yn newid yn fyw, ac mae cylchdro'r
papur wal yn gweithio.

Mae'r matrics gosod/ailgychwyn/caledwedd llawn, ystorfa wedi'i llofnodi, SBOM a
phiblinell provenance yn dal ar ôl. Hyd nes y bydd y gatiau hynny'n pasio, mae 1.0
yn gyn-rhyddhad ac nid oes ymrwymiad cefnogaeth cynhyrchu yn cael ei gynnig.

Y [dudalen lawrlwytho](../download.md) yw'r man awdurdodol ar gyfer argaeledd
rhyddhau a manylion delwedd.
