---
description: Fiosrachadh luchdaidh a-nuas agus inbhe an sgaoileidh airson MyrddinOS 1.0 (Afallon).
hide:
  - toc
---

# Luchdaich a-nuas MyrddinOS

<p class="mrd-kicker">Inbhe an sgaoileidh</p>

!!! warning "Chan eil ìomhaigh 1.0 ri fhaighinn gu poblach fhathast"

    Tha MyrddinOS 1.0 (Afallon) ann an dearbhadh deireannach. Tha an clàr agus
    an stiùireadh gu h-ìosal a' sealltainn dè a thèid fhoillseachadh agus mar a
    nì thu dearbhadh air. Chan eil ceanglaichean luchdaidh a-nuas beò an-dràsta.

    Na luchdaich a-nuas MyrddinOS bho làraich sgàthan treas-phàrtaidh. Nuair a
    bhios an sgaoileadh deiseil, 's e an duilleag seo agus buidheann oifigeil
    MyrddinOS air GitHub a-mhàin a bhios nan àiteachan ùghdarrais.

## An sgaoileadh làithreach

| Nì | Mion-fhiosrachadh |
| --- | --- |
| Sgaoileadh | MyrddinOS 1.0 (Afallon) |
| Bunait | Debian 13 "trixie" |
| Ailtireachd | amd64 |
| Ìomhaigh | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Meud tuairmseach | 3.2 GB |
| Checksum | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Staid | **Ann an dearbhadh deireannach — chan eil e ri fhaighinn fhathast** |

## Càite an tèid an ISO fhoillseachadh

Nuair a thèid na geataichean sgaoileidh seachad, nochdaidh an ìomhaigh agus a
checksum anns na h-àiteachan seo, san òrdugh seo:

1. **An duilleag seo** aig `https://www.myrddinos.org/download/`.
2. **Sgaoilidhean GitHub** ann am [buidheann MyrddinOS](https://github.com/myrddinos).
3. **Sgàthan ainmichte**, le checksums air am foillseachadh air leth bhon
   ìomhaigh gus nach urrainn do sgàthan air a chur an cunnart an dà chuid a
   chur an àite gu sàmhach.

Bidh checksum SHA-256 a' dol leis an sgaoileadh. Tha checksums soidhnichte, SBOM
agus teisteanasan tùsachd nam geataichean sgaoileidh a tha air am planadh ro
sgaoileadh poblach le taic.

## Dearbhaich mus stàlaich thu

Dearbhaich an ìomhaigh a chaidh a luchdadh a-nuas an-còmhnaidh mus sgrìobh thu
gu inneal USB i. Dèan coimeas eadar an toradh agus am faidhle `.sha256` a chaidh
fhoillseachadh.

=== "Linux is macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    Air macOS, tha `shasum -a 256` ri fhaighinn cuideachd:

    ```sh
    shasum -a 256 myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

    Dèan coimeas eadar luach `Hash` agus an checksum a chaidh fhoillseachadh air
    an duilleag seo. Na bi an urra ris an ainm-fhaidhle a-mhàin.

## Sgrìobh an ìomhaigh gu USB

!!! danger "Thoir sùil dhà air an inneal targaid"

    Tha sgrìobhadh chun an inneil cheàrr a' sgrios dàta. Dearbhaich gur e am
    maide USB an targaid, chan e diosga a-staigh, mus ruith thu àithne sam bith.

=== "Windows"

    Cleachd [Rufus](https://rufus.ie/) ann am modh DD no
    [Ventoy](https://www.ventoy.net/) gus an ISO hibrid a sgrìobhadh gu maide USB
    de 4 GB aig a' char as lugha (8 GB air a mholadh).

=== "Linux"

    ```sh
    lsblk
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
    ```

    Cuir `/dev/sdX` an àite an inneil USB slàn, chan e earrann leithid
    `/dev/sdX1`.

=== "macOS"

    ```sh
    diskutil list
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/rdiskN bs=4m
    ```

    Cuir `/dev/rdiskN` an àite an inneil diosga amh slàn. Cleachd
    `diskutil unmountDisk` an toiseach ma tha macOS air leabhar sam bith bhon
    mhaide a cheangal.

## Dè a bhios ri choinneamh

Tha MyrddinOS a' tighinn mar ìomhaigh bheò leis an Debian Installer mar an
t-inntrigeadh tòiseachaidh bunaiteach. Tha an deasg XFCE beò fhathast aon
phutan air falbh, gus an urrainn dhut an deasg fheuchainn mus stàlaich thu e no
a chleachdadh airson faighinn air ais.

- 'S e **UEFI-a-mhàin** an t-slighe stàlaidh le taic, le dealbhadh GPT agus
  earrann siostaim EFI de 1 GiB. Chan eil stàladh BIOS/dìleab a' faighinn taic
  a dh'aona ghnothaich.
- Bidh an dealbhadh bunaiteach a' cruthachadh **buidheann-leabhar LVM
  crioptaichte le LUKS2** anns a bheil root agus swap. Tha an stàlaichear ag
  iarraidh na habairt-fhaire diosga ort; chan eil facal-faire bunaiteach air a
  chur a-steach don ìomhaigh.
- Aig a' chiad tòiseachadh, bidh an aplacaid fàilte ag iarraidh prìomh chànan
  is dàrna cànan, àite dachaigh, meur-chlàr, coltas an deasg agus roinnean an
  ionadachaidh.
- Faodaidh duilleag **Tèarainteachd is faighinn air ais** TPM 2.0 a chlàradh an
  aghaidh an t-sèine soidhnichte systemd-boot + UKI, iuchair faighinn air ais
  aon-ùine a ghineadh, agus iuchair FIDO2 roghnach no dearbhaiche TOTP a chur
  ris.
- Faodar cuairteachadh làitheil phàipearan-balla, roghainnean cànain agus
  dealbhaidhean an deasg atharrachadh uile nas fhaide air adhart gun
  ath-stàladh.

## Riatanasan siostaim

- Coimpiutair **amd64** 64-bit le firmware **UEFI**.
- Maide USB de **4 GB** aig a' char as lugha; thathar a' moladh 8 GB no
  barrachd.
- Cùl-taic de dhàta sam bith air an diosga thargaid. Bidh an stàladh ag
  ath-roinn an diosga.
- Cothrom air an eadar-lìon às dèidh an stàlaidh airson ùrachaidhean
  tèarainteachd agus bathar-bog a bharrachd.

## Fhad 's a tha thu a' feitheamh

<div class="grid cards" markdown>

-   [:lucide-book-open: __Leugh na sgrìobhainnean__](documentation/index.md)

    Ailtireachd, bunaitean tèarainteachd, pròiseas togail agus gnàthachadh.

-   [:lucide-shield-check: __Tèarainteachd is dìomhaireachd__](documentation/security.md)

    Dè a chuireas bunaitean 1.0 an gnìomh, agus dè nach eil am pròiseact a'
    tagradh.

-   [:lucide-git-branch: __Lean am pròiseact__](https://github.com/myrddinos)

    Nochdaidh fiosan sgaoileidh agus gnìomhachd an stòir ann am buidheann
    MyrddinOS air GitHub.

</div>
