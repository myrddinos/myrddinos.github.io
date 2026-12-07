# A' tòiseachadh

<p class="mrd-kicker">Bhon luchdadh a-nuas chun a' chiad tòiseachaidh</p>

Tha an duilleag seo a' dol tro shlighe stàlaidh mheasta MyrddinOS 1.0. Tha an
ISO fhathast ann an dearbhadh deireannach, agus mar sin chan eil an luchdadh
a-nuas fhèin beò fhathast; tha na ceumannan gu h-ìosal a' mìneachadh dè a
thachras nuair a bhios e.

!!! warning "Ro-sgaoileadh"

    Na stàlaich MyrddinOS 1.0 air inneal cinneasachaidh fhathast. Tha an
    t-slighe stàlaidh bhunaiteach UEFI-a-mhàin agus tha i a' crioptachadh an
    diosga. Dèan cùl-taic de do dhàta an toiseach.

## Mus tòisich thu

- Coimpiutair **amd64** 64-bit le firmware **UEFI**. Chan eil stàladh
  BIOS/dìleab a' faighinn taic.
- Maide USB de **4 GB** aig a' char as lugha; thathar a' moladh 8 GB no
  barrachd.
- Cùl-taic de gach rud air an diosga thargaid. Bidh an stàladh ag ath-roinn an
  diosga.
- Cothrom air an eadar-lìon às dèidh an stàlaidh airson ùrachaidhean
  tèarainteachd agus bathar-bog a bharrachd.

## 1. Dearbhaich an ìomhaigh

Luchdaich a-nuas an ISO agus am faidhle `.sha256` aige bho na h-àiteachan
oifigeil air an liostadh air [duilleag an luchdaidh a-nuas](../download.md).
Dearbhaich an checksum mus sgrìobh thu rud sam bith gu USB.

=== "Linux is macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    Air macOS faodaidh tu `shasum -a 256` a chleachdadh na àite.

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

Dèan coimeas eadar an toradh agus an checksum a chaidh fhoillseachadh air
duilleag an luchdaidh a-nuas.

## 2. Sgrìobh an ìomhaigh gu USB

Cleachd inneal a sgrìobhas an ISO ann am modh amh/DD. Air Windows, tha Rufus ann
am modh DD no Ventoy freagarrach. Air Linux no macOS, cleachd `dd` agus thoir
sùil dhà air an inneal targaid an toiseach.

!!! danger "Thèid an t-inneal ceàrr a sguabadh às"

    Dearbhaich gur e am maide USB an targaid, chan e diosga a-staigh.
    Tionndaidh a-mach draibhearan so-ghiùlain eile ma tha thu mì-chinnteach.

## 3. Tòisich an ìomhaigh

Tha an ISO na ìomhaigh bheò hibrid. Tha clàr GRUB a' tabhann:

- **Stàlaich MyrddinOS** — an Debian Installer ann am modh live-installer. 'S e
  seo an t-inntrigeadh bunaiteach.
- **Feuch MyrddinOS** — an deasg XFCE beò, feumail airson bathar-cruaidh
  fheuchainn agus airson faighinn air ais.

Tha Secure Boot a' faighinn taic tro shèine soidhnichte systemd-boot + UKI le
clàradh MOK. Dh'fhaodadh gum feum a' chiad rèiteachadh Secure Boot aon
ath-thòiseachadh MOK Manager le làimh; mìnichidh an aplacaid fàilte an t-sruth
às dèidh an stàlaidh.

## 4. Stàlaich

'S e an t-slighe stàlaicheir le taic:

1. **UEFI-a-mhàin GPT** dealbhadh diosga le earrann siostaim EFI de 1 GiB.
2. **Buidheann-leabhar LVM crioptaichte le LUKS2** anns a bheil root agus swap.
3. Abairt-fhaire diosga air a taghadh leat fhèin. Chan eil facal-faire
   bunaiteach no dìomhaireachd bootstrap air a chur a-steach don ìomhaigh.
4. Ainm-òstair air a ghineadh ann an cruth sàbhailte `adjective-noun`, air a
   lìonadh ro-làimh agus so-dheasaichte.
5. A' chiad chunntas cleachdaiche, le `sudo` ri fhaighinn mar as àbhaist air
   deasg Debian.

Tha am maitris slàn stàlaidh/ath-thòiseachaidh/bathar-cruaidh fhathast ga
dhearbhadh airson 1.0. Ma dh'fhàillicheas stàladh, cùm logaichean an
stàlaicheir agus dearbh checksum na h-ìomhaigh.

## 5. A' chiad tòiseachadh

Bidh aplacaid fàilte MyrddinOS a' ruith air a' chiad chlàradh a-steach. Tha i
ag iarraidh:

- prìomh chànan is dàrna cànan,
- àite dachaigh,
- dealbhadh a' mheur-chlàir,
- coltas agus dealbhadh an deasg,
- roinnean an ionadachaidh airson pàipearan-balla agus nòtaichean cultarail.

'S iad coltas an deasg, san òrdugh: **MyrddinOS** (uaine is copar, am
bun-roghainn), **Bilberry Developer**, **Windows 10 Blue** agus **macOS
(McOS)**. Bidh na roghainnean Windows is macOS cuideachd ag atharrachadh a'
phanail chun an dealbhaidh bàr-gnìomh no doc a tha a' freagairt.

'S ann air duilleag **Tèarainteachd is faighinn air ais** a chlàraicheas tu
feartan tèarainteachd an inneil:

- sèaladh TPM 2.0 an aghaidh an t-sèine tòiseachaidh shoidhnichte
  (PCR 0+7+11),
- iuchair faighinn air ais aon-ùine a dh'fheumas tu a stòradh gu sàbhailte,
- factaran clàraidh a-steach FIDO2 no TOTP roghnach airson LightDM agus
  glasadair na sgrìn XFCE.

Ma chlàraicheas tu iuchair FIDO2 ann an LUKS2, bidh feum oirre aig gach
tòiseachadh. Cùm an iuchair faighinn air ais an àite air leth bhon inneal.

## 6. Lorg do shlighe timcheall

Faodar dealbhadh a' phanail atharrachadh uair sam bith:

```sh
myrddinos-layout list
myrddinos-layout apply windows
myrddinos-layout apply macos
myrddinos-layout current
```

Bidh cuairteachadh nam pàipearan-balla a' leantainn do roinn a chaidh a
thaghadh mar bhun-roghainn. Gus atharrachadh:

```sh
myrddinos-wallpaper region wales
myrddinos-wallpaper regions wales,scotland
myrddinos-wallpaper all
```

Tha **MyrddinOS App Catalogue** sa chlàr-taice. Bidh e a' leughadh liosta
phacaidean taghte, a' sealltainn sìolaidhean cead is mion-fhiosrachadh
phacaidean, a' cur stàlaidhean ann an ciudha, agus a' cumail a' gheàrr-iomraidh
agus toradh apt/dpkg o chionn ghoirid a-staigh san t-susbaint. Tha Proton VPN,
Proton Pass agus roghainn eile ClamAV/rkhunter an àite Malwarebytes anns an
earrann **Tèarainteachd is Dìomhaireachd**.

## Cumail suas làitheil

- Tha ùrachaidhean tèarainteachd Debian air an cur an sàs le
  `unattended-upgrades`.
- Tha ath-thòiseachadh fèin-ghluasadach à comas; 's tusa a thaghas cuin a nì
  thu ath-thòiseachadh.
- Bidh `needrestart` ag aithris air seirbheisean a dh'fheumas ath-thòiseachadh
  às dèidh ùrachaidhean.
- Tha telemeatraidh, sgrùdaidhean, susbaint le taic-airgid agus leasachaidhean
  AI Firefox à comas le poileasaidh. Tha Global Privacy Control agus Do Not
  Track an comas.
- Chan eil àidseant telemeatraidh, feum air cunntas no eisimeileachd air an
  neul aig MyrddinOS.

## Ma thèid rudeigin ceàrr

'S e an seisean beò an t-slighe faighinn air ais: tòisich an USB, tagh **Feuch
MyrddinOS**, agus cleachd an deasg beò gus sgrùdadh no càradh a dhèanamh air
an t-siostam a chaidh a stàladh. Cùm logaichean an stàlaicheir agus checksum na
h-ìomhaigh le aithisg bhuig sam bith.

Bu chòir aithisgean tèarainteachd leantainn a' phoileasaidh air duilleag
[Tèarainteachd is dìomhaireachd](security.md). Na cuir a-steach teisteasan,
dàta luchd-ceachdaidh no dàta pearsanta treas-phàrtaidh ann an ciad aithisg.
