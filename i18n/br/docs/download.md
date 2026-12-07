---
description: Titouroù pellgargañ ha stad an embannadur evit MyrddinOS 1.0 (Afallon).
hide:
  - toc
---

# Pellgargañ MyrddinOS

<p class="mrd-kicker">Stad an embannadur</p>

!!! warning "Skeudenn 1.0 n'eo ket hegerz d'ar foran c'hoazh"

    MyrddinOS 1.0 (Afallon) a zo e gwiriekaat diwezhañ. An daolenn hag an
    urzhioù amañ-dindan a ziskouez petra a vo embannet ha penaos e c'heller
    gwiriekaat. N'eus liamm pellgargañ ebet oberiant bremañ.

    Na bellgargit ket MyrddinOS eus lec'hiennoù melezour all. Pa vo prest an
    embannadur, ar bajenn-mañ hag aozadur GitHub ofisiel MyrddinOS hepken a vo
    al lec'hioù aotreet.

## An embannadur bremañ

| Elfenn | Munud |
| --- | --- |
| Embannadur | MyrddinOS 1.0 (Afallon) |
| Diazez | Debian 13 "trixie" |
| Arkitektouriezh | amd64 |
| Skeudenn | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Ment dre vras | 3.2 GB |
| Sammad gwiriekaat | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Stad | **E gwiriekaat diwezhañ — n'eo ket hegerz c'hoazh** |

## Pelec'h e vo embannet an ISO

Pa vo tremenet treuzoù an embannadur, ar skeudenn hag he sammad a zeuio war
wel el lec'hioù-mañ, en urzh-mañ:

1. **Ar bajenn-mañ** e `https://www.myrddinos.org/download/`.
2. **GitHub Releases** en [aozadur MyrddinOS](https://github.com/myrddinos).
3. **Melezourioù embannet**, gant ar sammadoù gwiriekaat embannet a-ziforc'h
   diouzh ar skeudenn evit na c'hellfe ket ur melezour taget kemer o flas en
   daou goust hep gouzout.

An embannadur a vo ennañ ur sammad gwiriekaat SHA-256. Sammadoù sinet, un SBOM
ha testenioù provadur a zo treuzoù embann raktreset a-raok un embannadur foran
skoret.

## Gwiriit a-raok staliañ

Gwiriit atav ar skeudenn bellgarget a-raok he skrivañ war un ardivink USB.
Keñveriit an disoc'h gant ar restr `.sha256` embannet.

=== "Linux ha macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    War macOS, `shasum -a 256` a zo hegerz ivez:

    ```sh
    shasum -a 256 myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

    Keñveriit talvoud `Hash` gant ar sammad gwiriekaat embannet war ar
    bajenn-mañ. Na fidiit ket war anv ar restr hepken.

## Skrivañ ar skeudenn war USB

!!! danger "Gwiriit an ardivink pal div wech"

    Skrivañ war an ardivink fall a zistruj roadennoù. Gwiriañ eo an ardivink
    pal ar vazh-USB, n'eo ket ur bladenn diabarzh, a-raok seveniñ forzh pe
    urzh.

=== "Windows"

    Implijit [Rufus](https://rufus.ie/) en argerzh DD pe
    [Ventoy](https://www.ventoy.net/) evit skrivañ an ISO kenngeset war ur
    vazh-USB a 4 GB da nebeutañ (8 GB a ginnigomp).

=== "Linux"

    ```sh
    lsblk
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
    ```

    Amsavit `/dev/sdX` gant an ardivink USB a-bezh, n'eo ket ur rannadur evel
    `/dev/sdX1`.

=== "macOS"

    ```sh
    diskutil list
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/rdiskN bs=4m
    ```

    Amsavit `/dev/rdiskN` gant an ardivink bladenn kriz a-bezh. Implijit
    `diskutil unmountDisk` da gentañ mar en deus macOS koublet forzh pe voulum
    eus ar vazh.

## Petra a c'heller gortoz

MyrddinOS a zeu evel ur skeudenn vev gant Staler Debian da enmont loc'hañ dre
ziouer. Ar burev XFCE bev a chom da gregiñ gant ur pouezadenn klec'h hepken,
setu e c'hellit amprouiñ ar burev a-raok staliañ pe implijout anezhañ evit
adreizhañ.

- An hent staliañ skoret a zo **UEFI hepken**, gant un tres GPT hag ur rannadur
  reizhiad EFI a 1 GiB. An staliadur BIOS/hengounel n'eo ket skoret a-ratozh.
- An tres dre ziouer a grou ur **strollad volum LVM sifret gant LUKS2** ennañ
  gwrizienn ha swap. Ar staler a c'houlenn diganeoc'h frazezenn ar bladenn;
  n'eus ger-tremen dre ziouer ebet enskrivet er skeudenn.
- D'al loc'hañ kentañ, ar meziant degemer a c'houlenn ar yezh kentañ hag an eil
  yezh, al lec'h-orin, ar c'hlavier, neuz ar burev ha rannvroioù an adaozer.
- Ar bajenn **Surolded hag adreizhañ** a c'hell enskrivañ TPM 2.0 ouzh ar
  chadenn sinet systemd-boot + UKI, genel ur c'helc'h adreizhañ a dalvez ur
  wech, hag ouzhpennañ ur c'helc'h FIDO2 diret pe un authenticator TOTP.
- Treiñ pemdeziek ar papelioù-moger, ar gwellvezioù yezh ha tresoù ar burev a
  c'hell bezañ cheñchet diwezhatoc'h hep adstaliañ.

## Goulennoù reizhiad

- Ur c'homputer **amd64** 64 bit gant firmware **UEFI**.
- Ur vazh-USB a **4 GB** da nebeutañ; 8 GB pe vuioc'h a zo erbedet.
- Ur savete eus forzh pe roadenn war ar bladenn pal. An staliadur a rann ar
  bladenn en-dro.
- Haeziadur d'ar rouedad goude ar staliadur evit hizivadurioù surentez ha
  meziantoù ouzhpenn.

## E-keit ma c'hortozit

<div class="grid cards" markdown>

-   [:lucide-book-open: __Lenn an teuliadur__](documentation/index.md)

    Arkitektouriezh, arventennoù surentez dre ziouer, argerzh ar savadur ha
    personeladur.

-   [:lucide-shield-check: __Surolded ha buhez prevez__](documentation/security.md)

    Petra a laka arventennoù dre ziouer 1.0 da dalvezout, ha petra ne c'houlenn
    ket ar raktres.

-   [:lucide-git-branch: __Heuilh ar raktres__](https://github.com/myrddinos)

    Kemennoù embann hag obererezh an dielloù a zeuio war wel en aozadur GitHub
    MyrddinOS.

</div>
