---
description: Informyans iskarga ha studh dylans rag MyrddinOS 1.0 (Afallon).
hide:
  - toc
---

# Iskarga MyrddinOS

<p class="mrd-kicker">Studh dylans</p>

!!! warning "Nyns yw an imach 1.0 kavadow yn poblek hwath"

    MyrddinOS 1.0 (Afallon) yw y'n valsya diwedha. An tablen ha'n kevrynow
    a-dhann a dhiskwedh pyth a vydh dyllys ha fatel yllir y wirya. Nyns eus
    kevrennow iskarga byw y'n tor' ma.

    Na iskargowgh MyrddinOS dhyworth wiasvaow mirror a drydedh parti. Pan vo
    an dylans parys, an unnik leow awtoritaf yw an folen ma ha'n kowethyans
    GitHub MyrddinOS sodhogel.

## Dylans a-lemmyn

| Elven | Manylyon |
| --- | --- |
| Dylans | MyrddinOS 1.0 (Afallon) |
| Sylfa | Debian 13 "trixie" |
| Pensaerneth | amd64 |
| Imach | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Myns ogas | 3.2 GB |
| Checksum | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Studh | **Yn valsya diwedha — nag yw kavadow hwath** |

## Ple ma'n ISO dhe vos dyllys

Pan dremenvo yetys an dylans, an imach ha'y checksum a omdhiskwedh y'n leow
ma, y'n aray ma:

1. **An folen ma** dhe `https://www.myrddinos.org/download/`.
2. **GitHub Releases** y'n [kowethyans MyrddinOS](https://github.com/myrddinos).
3. **Mirrors derivys**, gans checksums dyllys a-leth dhyworth an imach may na
   allo mirror kompromysys daslea an dhew yn kosel.

An dylans a syns checksum SHA-256. Checksums sineys, SBOM ha testyansow
provenyans yw yetys dylans towlys kyns dylans poblek skoodhys.

## Gwiriwgh kyns installya

Gwiriwgh pup-prys an imach iskargys kyns y skrifa dhe dhevis USB. Kesskrifewgh
an ervyn gans an restren `.sha256` dyllys.

=== "Linux ha macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    War macOS, `shasum -a 256` yw kavadow ynwedh:

    ```sh
    shasum -a 256 myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

    Kesskrifewgh an dalgh `Hash` gans an checksum dyllys y'n folen ma. Na
    wrewgh krysi an hanow restren yn unnik.

## Skrifa an imach dhe USB

!!! danger "Hwithrewgh an devis medras dhewweyth"

    Skrifa dhe'n devis kamm a dhiswreydh data. Konfirmewgh an medras yw an
    devis USB, a-der disk a-bervedh, kyns gul neb arghadow.

=== "Windows"

    Devnydhyewgh [Rufus](https://rufus.ie/) yn modh DD po [Ventoy](https://www.ventoy.net/)
    dhe skrifa an ISO hybrid dhe vash USB a 4 GB dhe'n lyha (8 GB komendys).

=== "Linux"

    ```sh
    lsblk
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
    ```

    Kemmewgh `/dev/sdX` gans an devis USB kowal, a-der rann kepar ha
    `/dev/sdX1`.

=== "macOS"

    ```sh
    diskutil list
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/rdiskN bs=4m
    ```

    Kemmewgh `/dev/rdiskN` gans an devis disk kowal kriv. Devnydhyewgh
    `diskutil unmountDisk` kynsa mara kwrug macOS mownya neb volum dhyworth
    an devis.

## Pyth dhe waytya

MyrddinOS a dheu avel imach byw gans an Debian Installer avel an entra bout
dre dhefowt. An desktop XFCE byw a drig unn wask-alhwedh dhe-ves, may
hyllywgh assaya an desktop kyns installya po y dhevnydhya rag quilheans.

- An fordh installya skoodhys yw **UEFI hepken**, gans desedhans GPT ha rann
  system EFI a 1 GiB. Installyans BIOS/legacy nyns yw skoodhys yn tybyes.
- An desedhans dre dhefowt a wra **bagas volum LVM enkryptys gans LUKS2** a
  syns gwreydhenn ha swap. An installyer a wovyn orthowgh rag geryow-tremen
  an disk; nyns eus ger-tremen dre dhefowt kudhys y'n imach.
- War an kynsa bout, an app dynnargh a wovyn rag an yeth gynsa hag eyl, an
  le tre, an klavya, gwel an desktop ha ranndiryow an leolegydh.
- An folen **Diogeledh ha quilheans** a yll rollya TPM 2.0 erbynn an gadon
  sineys systemd-boot + UKI, genna alhwedh quilheans unn-tro, ha keworra
  alhwedh FIDO2 opcyonal po awtenthegydh TOTP.
- Troyll papir fos dydhyel, dewisyow yeth ha desedhansow desktop a yll bos
  chanjys diwettha heb dasinstallya.

## Govynnow an system

- Jynn-amontya **amd64** 64-bit gans firmware **UEFI**.
- Bash USB a **4 GB** dhe'n lyha; 8 GB po moy yw komendys.
- Kopia-gwitha a neb data war an disk medras. Installyans a rann an disk arta.
- Hedhas dhe'n kesrosweyth wosa installya rag nowedhyansow diogeledh ha
  medhelweyth moy.

## Ha hwi ow kwaytya

<div class="grid cards" markdown>

-   [:lucide-book-open: __Redya an dhogvennaeth__](documentation/index.md)

    Pensaerneth, settys diogeledh, process drehevel hag adaptyans.

-   [:lucide-shield-check: __Diogeledh ha prenter__](documentation/security.md)

    Pyth a wul settys 1.0, ha pyth na wul an provyans omglemm
    anodho.

-   [:lucide-git-branch: __Holya an provyans__](https://github.com/myrddinos)

    Derivasow dylans ha gwrians repodory a omdhiskwedh y'n kowethyans GitHub
    MyrddinOS.

</div>
