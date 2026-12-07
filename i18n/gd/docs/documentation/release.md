# Pròiseas sgaoileidh

<p class="mrd-kicker">Tionndadh, geataichean agus toraidhean</p>

Cleachdaidh MyrddinOS tionndadh toraidh agus far-ainm, neo-eisimeileach bho
thionndadh bunait Debian:

```text
MyrddinOS 1.0 (Afallon)
Base: Debian 13 "trixie"
```

## Tionndadh

Tha `/etc/os-release` a' giùlan dearbh-aithne an toraidh:

```text
NAME="MyrddinOS"
VERSION="1.0 (Afallon)"
VERSION_ID="1.0"
VERSION_CODENAME=afallon
ID=myrddinos
ID_LIKE=debian
DEBIAN_CODENAME=trixie
```

Bidh sgaoilidhean puinge (`1.0.1`, `1.0.2`) a' còmhdach mheadhan ath-thogte no
càradh stàlaicheir nach atharraich sreath an toraidh. Bidh bunait Debian ùr na
sgaoileadh beag no mòr ùr MyrddinOS le slighe ùrachaidh sgrìobhte. Cha tèid am
bunait a ghluasad gu sàmhach fo thionndadh a tha ann mar-thà.

## Toraidhean

| Toradh | Ainmeachadh |
| --- | --- |
| ISO hibrid | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Checksum | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Soidhn | Soidhn air a sgaradh bhon fhaidhle aon uair a bhios iuchraichean soidhnidh ann |
| SBOM | CycloneDX no SPDX gach sgaoileadh |
| Tùsachd | Teisteanas ann an stoidhle SLSA gach sgaoileadh |
| Nòtaichean sgaoileidh | Bathar-cruaidh le taic, cùisean aithnichte, eadar-dhealachadh phacaidean |

'S e `MYRDDINOS_1_0_AFALLON` leubail leabhair an ISO.

## Geataichean sgaoileidh

Chan e sgaoileadh a th' ann an togail soirbheachail. Tha na geataichean a leanas
a' buntainn ro sgaoileadh poblach le taic.

### Ron togail

- [ ] Tha `make verify` a' dol seachad.
- [ ] Tha `python scripts/wallpapers.py verify` ag aithris 90 ìomhaigh aig
      3840×2160.
- [ ] Tha `wallpapers/ATTRIBUTION.md` agus `MANIFEST.json` làithreach.
- [ ] Tha `os-release`, `lsb-release`, `issue`, `motd`, `auto/config` agus na
      sgrìobhainnean ag aontachadh air an tionndadh agus an t-ainm-còd.
- [ ] Tha liostaichean phacaidean a' freagairt do Debian 13, gun toirt air
      falbh gu sàmhach.
- [ ] Chan eil facal-faire bunaiteach no dìomhaireachd sam bith sa preseed.
- [ ] Tha slighe ùrachaidh an togail le taic roimhe air a clàradh.

### Tog agus deuchainn

- [ ] Togail ghlan sa soitheach phinnichte Debian 13.
- [ ] Tòisich an seisean beò air UEFI.
- [ ] Stàlaich air UEFI, le agus gun `/home` air leth.
- [ ] Dèan deuchainn air an stàladh LUKS2 UEFI-a-mhàin bunaiteach, abairt-fhaire
      a' chiad tòiseachaidh, clàradh TPM, cùl-taic na h-iuchrach faighinn air
      ais agus sruth Secure Boot/MOK.
- [ ] Dèan deuchainn air clàradh a-steach TOTP is FIDO2 air LightDM agus
      glasadair na sgrìn XFCE, agus air a' mhodh èigneachail fuasglaidh le FIDO2
      aig tòiseachadh.
- [ ] Dèan deuchainn air Wi-Fi, Ethernet, fuaim, cuir gu cadal/no dùisg,
      clò-bhualadh agus Bluetooth air maitris bhathar-cruaidh an sgaoileidh.
- [ ] Dèan deuchainn air an dà dhealbhadh XFCE agus sìoladh roinne nam
      pàipearan-balla.
- [ ] Dèan deuchainn air `apt update`, `unattended-upgrades --dry-run` agus
      ùrachadh tèarainteachd.
- [ ] Dèan deuchainn air taisbeanadh LightDM, Plymouth agus GRUB.
- [ ] Clàraich modailean bathar-cruaidh, dreachan firmware agus toraidhean.

### Foillsich

- [ ] Gin checksums SHA-256.
- [ ] Gin SBOM agus tùsachd.
- [ ] Soidhnich an ISO, na checksums agus meata-dàta an stòir.
- [ ] Foillsich nòtaichean sgaoileidh agus am maitris taice.
- [ ] Foillsich an stòr agus stiùireadh an togail.
- [ ] Ainmich an uinneag taice agus ceann-latha deireadh-beatha.

## Suidheachadh làithreach

Tha MyrddinOS 1.0 (Afallon) **ann an dearbhadh deireannach**. Tha a' chraobh
ghnàthachaidh agus a' chiad togail ISO deiseil; tha an ìomhaigh a' tòiseachadh gu
deasg beò XFCE le suaicheantas MyrddinOS, bidh an dà dhealbhadh ag atharrachadh
beò, agus tha cuairteachadh nam pàipearan-balla ag obair.

Tha am maitris slàn stàlaidh/ath-thòiseachaidh/bathar-cruaidh, an stòr
soidhnichte, an SBOM agus loidhne na tùsachd fhathast ri dhèanamh. Gus an tèid
na geataichean sin seachad, 's e ro-sgaoileadh a th' ann an 1.0 agus chan eilear
a' tabhann gealltanas taice cinneasachaidh sam bith.

'S e [duilleag an luchdaidh a-nuas](../download.md) an t-àite ùghdarrais airson
fiosrachadh mu càite a bheil an sgaoileadh ri fhaighinn agus mion-fhiosrachadh
na h-ìomhaigh.
