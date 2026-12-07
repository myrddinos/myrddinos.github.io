---
description: Gwybodaeth lawrlwytho a statws rhyddhau MyrddinOS 1.0 (Afallon).
hide:
  - toc
---

# Lawrlwytho MyrddinOS

<p class="mrd-kicker">Statws rhyddhau</p>

!!! warning "Nid yw'r ddelwedd 1.0 ar gael yn gyhoeddus eto"

    Mae MyrddinOS 1.0 (Afallon) yn y cam dilysu terfynol. Mae'r tabl a'r
    cyfarwyddiadau isod yn dangos beth fydd yn cael ei gyhoeddi a sut i'w wirio.
    Nid oes unrhyw ddolenni lawrlwytho yn weithredol ar hyn o bryd.

    Peidiwch â lawrlwytho MyrddinOS o safleoedd drych trydydd parti. Pan fydd y
    rhyddhau'n barod, y lleoliadau awdurdodol yn unig fydd y dudalen hon a
    sefydliad GitHub swyddogol MyrddinOS.

## Y rhyddhau cyfredol

| Eitem | Manylion |
| --- | --- |
| Rhyddhau | MyrddinOS 1.0 (Afallon) |
| Sylfaen | Debian 13 "trixie" |
| Pensaernïaeth | amd64 |
| Delwedd | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Maint bras | 3.2 GB |
| Swm gwirio | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Statws | **Yn y cam dilysu terfynol — heb fod ar gael eto** |

## Ble bydd yr ISO yn cael ei gyhoeddi

Pan fydd gatiau'r rhyddhau yn pasio, bydd y ddelwedd a'i swm gwirio yn ymddangos
yn y lleoedd hyn, yn y drefn hon:

1. **Y dudalen hon** yn `https://www.myrddinos.org/download/`.
2. **Rhyddhau GitHub** yn [sefydliad MyrddinOS](https://github.com/myrddinos).
3. **Drychau a gyhoeddir**, gyda swmau gwirio yn cael eu cyhoeddi ar wahân i'r
   ddelwedd fel na all drych sydd wedi'i gyfaddawdu ddisodli'r ddau yn dawel.

Bydd y rhyddhau yn cynnwys swm gwirio SHA-256. Mae swmau gwirio wedi'u llofnodi,
SBOM a thystlythyrau provenance yn gatiau rhyddhau wedi'u cynllunio cyn rhyddhau
cyhoeddus â chefnogaeth.

## Gwirio cyn i chi osod

Gwirwch y ddelwedd a lawrlwythwyd bob amser cyn ei hysgrifennu i ddyfais USB.
Cymharwch yr allbwn â'r ffeil `.sha256` a gyhoeddwyd.

=== "Linux a macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    Ar macOS, mae `shasum -a 256` ar gael hefyd:

    ```sh
    shasum -a 256 myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

    Cymharwch y gwerth `Hash` â'r swm gwirio a gyhoeddwyd ar y dudalen hon.
    Peidiwch â dibynnu ar enw'r ffeil yn unig.

## Ysgrifennu'r ddelwedd i USB

!!! danger "Gwiriwch y ddyfais darged ddwywaith"

    Bydd ysgrifennu i'r ddyfais anghywir yn dinistrio data. Cadarnhewch mai'r
    ffon USB yw'r targed, nid disg mewnol, cyn rhedeg unrhyw orchymyn.

=== "Windows"

    Defnyddiwch [Rufus](https://rufus.ie/) yn y modd DD neu
    [Ventoy](https://www.ventoy.net/) i ysgrifennu'r ISO hybrid i ffon USB o
    leiaf 4 GB (argymhellir 8 GB).

=== "Linux"

    ```sh
    lsblk
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
    ```

    Amnewidiwch `/dev/sdX` â'r ddyfais USB gyfan, nid rhaniad fel `/dev/sdX1`.

=== "macOS"

    ```sh
    diskutil list
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/rdiskN bs=4m
    ```

    Amnewidiwch `/dev/rdiskN` â'r ddyfais disg gyfan amrwd. Defnyddiwch
    `diskutil unmountDisk` yn gyntaf os yw macOS wedi mowntio unrhyw gyfrolau
    o'r ffon.

## Beth i'w ddisgwyl

Mae MyrddinOS yn cael ei gludo fel delwedd fyw gyda Gosodwr Debian fel y cofnod
cychwyn diofyn. Mae bwrdd gwaith XFCE byw un pwnc i ffwrdd, felly gallwch roi
cynnig ar y bwrdd gwaith cyn gosod neu ei ddefnyddio ar gyfer adfer.

- Mae'r llwybr gosod a gefnogir yn **UEFI yn unig**, gyda chynllun GPT a rhaniad
  system EFI o 1 GiB. Nid yw gosod BIOS/legacy yn cael ei gefnogi yn fwriadol.
- Mae'r cynllun diofyn yn creu **grŵp cyfrol LVM wedi'i amgryptio â LUKS2** sy'n
  cynnwys root a swap. Mae'r gosodwr yn gofyn i chi am gyfrinair y disg; nid oes
  cyfrinair diofyn wedi'i fewnosod yn y ddelwedd.
- Ar y cychwyn cyntaf, mae'r app croeso yn gofyn am iaith gyntaf ac eilaidd, man
  cartref, bysellfwrdd, golwg y bwrdd gwaith a rhanbarthau'r lleolwr.
- Gall y dudalen **Diogelwch ac adfer** gofrestru TPM 2.0 yn erbyn y gadwyn
  systemd-boot + UKI wedi'i llofnodi, cynhyrchu allwedd adfer unwaith, ac
  ychwanegu allwedd FIDO2 neu ddilysydd TOTP yn ddewisol.
- Gellir newid cylchdro papur wal dyddiol, dewisiadau iaith a chynlluniau bwrdd
  gwaith yn ddiweddarach heb ailosod.

## Gofynion system

- Cyfrifiadur **amd64** 64-bit gyda firmware **UEFI**.
- Ffon USB o leiaf **4 GB**; argymhellir 8 GB neu fwy.
- Copi wrth gefn o unrhyw ddata ar y disg targed. Mae gosod yn ailranu'r disg.
- Mynediad i'r rhyngrwyd ar ôl gosod ar gyfer diweddariadau diogelwch a meddalwedd
  ychwanegol.

## Tra byddwch yn aros

<div class="grid cards" markdown>

-   [:lucide-book-open: __Darllen y ddogfennaeth__](documentation/index.md)

    Pensaernïaeth, rhagosodiadau diogelwch, proses adeiladu ac addasu.

-   [:lucide-shield-check: __Diogelwch a phreifatrwydd__](documentation/security.md)

    Beth mae rhagosodiadau 1.0 yn ei weithredu, a beth nad yw'r prosiect yn ei
    honni.

-   [:lucide-git-branch: __Dilyn y prosiect__](https://github.com/myrddinos)

    Bydd cyhoeddiadau rhyddhau a gweithgarwch ystorfa yn ymddangos yn sefydliad
    GitHub MyrddinOS.

</div>
