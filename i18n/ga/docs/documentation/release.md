# Próiseas scaoilte

<p class="mrd-kicker">Leaganú, geataí agus déantáin</p>

Úsáideann MyrddinOS leagan táirge móide ainm cóid, neamhspleách ar leagan bhonn
Debian:

```text
MyrddinOS 1.0 (Afallon)
Base: Debian 13 "trixie"
```

## Leaganú

Iompraíonn `/etc/os-release` féiniúlacht an táirge:

```text
NAME="MyrddinOS"
VERSION="1.0 (Afallon)"
VERSION_ID="1.0"
VERSION_CODENAME=afallon
ID=myrddinos
ID_LIKE=debian
DEBIAN_CODENAME=trixie
```

Clúdaíonn scaoiltí pointe (`1.0.1`, `1.0.2`) meáin ath-thógtha nó deisiúcháin
ar an suiteálaí, gan traein an táirge a athrú. Tagann bonn nua Debian chun
bheith ina scaoileadh mion nó mór nua MyrddinOS le cosán uasghrádaithe
doiciméadaithe. Ní aistrítear an bonn go ciúin faoi leagan atá ann cheana.

## Déantáin

| Déantán | Ainmniú |
| --- | --- |
| ISO hibrideach | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Suim sheiceála | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Síniú | Síniú scartha nuair a bheidh eochracha sínithe ann |
| SBOM | CycloneDX nó SPDX in aghaidh an scaoilte |
| Bunús | Deimhniú ar stíl SLSA in aghaidh an scaoilte |
| Nótaí scaoilte | Crua-earraí le tacaíocht, saincheisteanna aitheanta, deilt pacáistí |

Is é `MYRDDINOS_1_0_AFALLON` lipéad toirte an ISO.

## Geataí scaoilte

Ní scaoileadh é tógáil rathúil. Baineann na geataí seo a leanas le scaoileadh
poiblí le tacaíocht.

### Roimh an tógáil

- [ ] Éiríonn le `make verify`.
- [ ] Tuairiscíonn `python scripts/wallpapers.py verify` 90 íomhá ag 3840×2160.
- [ ] Tá `wallpapers/ATTRIBUTION.md` agus `MANIFEST.json` cothrom le dáta.
- [ ] Aontaíonn `os-release`, `lsb-release`, `issue`, `motd`, `auto/config`
      agus an doiciméadú ar an leagan agus ar an ainm cóid.
- [ ] Réitíonn liostaí pacáistí le Debian 13, gan aon bhaint chiúin.
- [ ] Níl aon phasfhocal réamhshocraithe ná rún sa preseed.
- [ ] Tá cosán uasghrádaithe na tógála le tacaíocht roimhe seo doiciméadaithe.

### Tógáil agus tástáil

- [ ] Tógáil ghlan sa choimeádán Debian 13 ceaptha.
- [ ] Tosaigh an seisiún beo ar UEFI.
- [ ] Suiteáil ar UEFI, le `/home` ar leith agus gan é.
- [ ] Tástáil an tsuiteáil réamhshocraithe LUKS2 UEFI amháin, pasfhrása an
      chéad tosaithe, clárú TPM, cúltaca eochrach aisghabhála agus sreabhadh
      Secure Boot/MOK.
- [ ] Tástáil logáil isteach TOTP agus FIDO2 ar LightDM agus ar ghlais scáileáin
      XFCE, agus an mód éigeantach díghlasála tosaithe FIDO2.
- [ ] Tástáil Wi-Fi, Ethernet, fuaim, fionraí/athchromadh, priontáil agus
      Bluetooth ar mhaitrís crua-earraí an scaoilte.
- [ ] Tástáil an dá leagan amach XFCE agus scagaire réigiúin na bpáipéar balla.
- [ ] Tástáil `apt update`, `unattended-upgrades --dry-run` agus nuashonrú
      slándála.
- [ ] Tástáil rindreáil LightDM, Plymouth agus GRUB.
- [ ] Taifead múnlaí crua-earraí, leaganacha firmware agus torthaí.

### Foilsigh

- [ ] Gin suimeanna seiceála SHA-256.
- [ ] Gin SBOM agus bunús.
- [ ] Sínigh an ISO, na suimeanna seiceála agus meiteashonraí an stóir.
- [ ] Foilsigh nótaí scaoilte agus an mhaitrís tacaíochta.
- [ ] Foilsigh an fhoinse agus treoracha tógála.
- [ ] Fógair an fhuinneog tacaíochta agus an dáta deiridh saoil.

## An staid reatha

Tá MyrddinOS 1.0 (Afallon) **i mbailíochtú deiridh**. Tá an crann saincheaptha
agus an chéad tógáil ISO críochnaithe; tosaíonn an íomhá go deasc beo XFCE le
brandáil MyrddinOS, aistríonn an dá leagan amach go beo, agus oibríonn rothlú na
bpáipéar balla.

Tá an mhaitrís iomlán suiteála/atosaigh/crua-earraí, an stór sínithe, SBOM agus
an píblín bunúis fós gan chríochnú. Go dtí go mbeidh na geataí sin rite, is
réamhscaoileadh é 1.0 agus ní thairgtear aon ghealltanas tacaíochta táirgthe.

Is é an [leathanach Íoslódála](../download.md) an áit údarásach maidir le
hinfhaighteacht an scaoilte agus sonraí na híomhá.
