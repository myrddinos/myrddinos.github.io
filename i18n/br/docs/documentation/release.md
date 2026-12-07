# Argerzh an embannadur

<p class="mrd-kicker">Handelvoù, treuzoù hag artefaktoù</p>

MyrddinOS a implij un handelv produ mui un anv-kod, dizalc'h diouzh handelv
diazez Debian:

```text
MyrddinOS 1.0 (Afallon)
Base: Debian 13 "trixie"
```

## Handelvoù

`/etc/os-release` a zoug identelezh ar produ:

```text
NAME="MyrddinOS"
VERSION="1.0 (Afallon)"
VERSION_ID="1.0"
VERSION_CODENAME=afallon
ID=myrddinos
ID_LIKE=debian
DEBIAN_CODENAME=trixie
```

An embannadurioù poent (`1.0.1`, `1.0.2`) a c'holo media adsavet pe ratreoù
staler ha ne cheñchont ket rummad ar produ. Un diazez Debian nevez a zeu da
vezañ un embannadur MyrddinOS bihan pe bras nevez gant un hent hizivadur
teuliaouet. An diazez ne vez ket biken dilec'hiet en un doare mut dindan un
handelv zo anezhañ.

## Artefaktoù

| Artefakt | Anvadur |
| --- | --- |
| ISO kenngeset | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Sammad gwiriekaat | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Sinadur | Sinadur distag pa vo alc'hwezioù sinañ |
| SBOM | CycloneDX pe SPDX evit pep embannadur |
| Provadur | Testeni doare SLSA evit pep embannadur |
| Notennoù embann | Pereziant skoret, kudennoù anavezet, kemm ar pakadoù |

Skritell volum an ISO eo `MYRDDINOS_1_0_AFALLON`.

## Treuzoù an embannadur

Ur savadur deuet mat n'eo ket un embannadur. An treuzoù-mañ a dalvez a-raok un
embannadur foran skoret.

### A-raok ar savadur

- [ ] `make verify` a dremen.
- [ ] `python scripts/wallpapers.py verify` a ro 90 skeudenn e 3840×2160.
- [ ] `wallpapers/ATTRIBUTION.md` ha `MANIFEST.json` a zo a-vremañ.
- [ ] `os-release`, `lsb-release`, `issue`, `motd`, `auto/config` hag an
      teuliadur a glot war an handelv hag an anv-kod.
- [ ] Ar rolloù pakadoù a vez diskoulmet ouzh Debian 13, hep tennadennoù mut.
- [ ] Ar preseed ne zoug ket ger-tremen dre ziouer pe sekred.
- [ ] Hent hizivadur ar savadur skoret kent a zo teuliaouet.

### Sevel hag amprouiñ

- [ ] Savadur naet er c'honteiner Debian 13 spilhennet.
- [ ] Loc'hañ an estez bev war UEFI.
- [ ] Staliañ war UEFI, gant ha hep ur `/home` disrann.
- [ ] Amprouiñ ar staliadur LUKS2 UEFI hepken dre ziouer, ar frazezenn loc'hañ
      kentañ, an enskrivadur TPM, adgwared ar c'helc'h adreizhañ hag argerzh
      Secure Boot/MOK.
- [ ] Amprouiñ kevreañ TOTP ha FIDO2 war LightDM ha klouer skramm XFCE, hag ar
      mod dizalc'hañ loc'hañ dre FIDO2 ret.
- [ ] Amprouiñ Wi-Fi, Ethernet, son, astal/loc'hañ en-dro, mouladur ha Bluetooth
      war vatris bereziant an embannadur.
- [ ] Amprouiñ an daou dres XFCE ha sil rannvro ar papelioù-moger.
- [ ] Amprouiñ `apt update`, `unattended-upgrades --dry-run` hag un hizivadur
      surentez.
- [ ] Amprouiñ rendadur LightDM, Plymouth ha GRUB.
- [ ] Renabliñ ar patromoù pereziant, an handelvoù firmware hag an disoc'hoù.

### Embann

- [ ] Genel sammadoù gwiriekaat SHA-256.
- [ ] Genel un SBOM hag ar provadur.
- [ ] Sinañ an ISO, ar sammadoù hag ar metaroadennoù diell.
- [ ] Embann notennoù an embannadur ha matris ar skoazell.
- [ ] Embann ar mammenn hag an urzhioù sevel.
- [ ] Kemenn ar prantad skoazell hag an deiziad fin-buhez.

## Ar stad a-vremañ

MyrddinOS 1.0 (Afallon) a zo **e gwiriekaat diwezhañ**. Gwezenn ar personeladur
hag ar c'hentañ savadur ISO a zo klok; ar skeudenn a loc'h war ur burev XFCE bev
gant merkoù MyrddinOS, an daou dres a dro e vev, hag an treiñ papelioù-moger
a ya en-dro.

Ar vatris glok staliañ/adeloc'hañ/pereziant, an diell sinet, an SBOM hag ar
rivlin provadur a zo c'hoazh da zont. Ken na vo tremenet an treuzoù-se, ur
c'hent-embann eo 1.0 ha ne vez kinniget komprad skoazell produ ebet.

[Ar bajenn pellgargañ](../download.md) eo al lec'h ofisiel evit hegerzded an
embannadur ha munudoù ar skeudenn.
