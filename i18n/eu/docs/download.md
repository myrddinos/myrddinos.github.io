---
description: "MyrddinOS 1.0 (Afallon) deskargatzeko informazioa eta argitalpenaren egoera."
hide:
  - toc
---

# Deskargatu MyrddinOS

<p class="mrd-kicker">Argitalpenaren egoera</p>

!!! warning "1.0 irudia ez dago oraindik publikoki eskuragarri"

    MyrddinOS 1.0 (Afallon) azken baliozkotze-fasean dago. Beheko taulak eta
    argibideek zer argitaratuko den eta nola egiaztatu erakusten dute. Une
    honetan ez dago deskarga-estekarik aktibo.

    Ez deskargatu MyrddinOS hirugarrenen ispilu-guneetatik. Argitalpena prest
    dagoenean, leku ofizial bakarrak orri hau eta MyrddinOS GitHub erakunde
    ofiziala izango dira.

## Egungo argitalpena

| Elementua | Xehetasuna |
| --- | --- |
| Argitalpena | MyrddinOS 1.0 (Afallon) |
| Oinarria | Debian 13 "trixie" |
| Arkitektura | amd64 |
| Irudia | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Gutxi gorabeherako tamaina | 3.2 GB |
| Kontrol-batuketa | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Egoera | **Azken baliozkotzean — oraindik ez dago eskuragarri** |

## Non argitaratuko den ISOa

Argitalpen-atariak gainditzen direnean, irudia eta haren kontrol-batuketa leku
hauetan agertuko dira, ordena honetan:

1. **Orri hau**, `https://www.myrddinos.org/download/` helbidean.
2. **GitHub Releases**, [MyrddinOS erakundean](https://github.com/myrddinos).
3. **Iragarritako ispiluak**, kontrol-batuketak iruditik bereiz argitaratuta,
   ispilu konprometitu batek biak isilka ordezkatu ezin ditzan.

Argitalpenak SHA-256 kontrol-batuketa bat barne hartuko du. Sinatutako
kontrol-batuketak, SBOM bat eta jatorri-egiaztagiriak laguntza duen argitalpen
publikoaren aurreko argitalpen-atariak dira.

## Egiaztatu instalatu aurretik

Beti egiaztatu deskargatutako irudia USB gailu batean idatzi aurretik. Konparatu
emaitza argitaratutako `.sha256` fitxategiarekin.

=== "Linux eta macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    macOSen, `shasum -a 256` ere badago erabilgarri:

    ```sh
    shasum -a 256 myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

    Konparatu `Hash` balioa orri honetan argitaratutako kontrol-batuketarekin. Ez
    fidatu soilik fitxategi-izenaz.

## Idatzi irudia USBan

!!! danger "Egiaztatu helburuko gailua birritan"

    Gailu okerrean idazteak datuak suntsitzen ditu. Egiaztatu helburua USB memoria
    dela, ez barne-disko bat, edozein komando exekutatu aurretik.

=== "Windows"

    Erabili [Rufus](https://rufus.ie/) DD moduan edo
    [Ventoy](https://www.ventoy.net/) ISO hibridoa gutxienez 4 GB-ko USB memorian
    idazteko (8 GB gomendatzen da).

=== "Linux"

    ```sh
    lsblk
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
    ```

    Ordeztu `/dev/sdX` USB gailu osoarekin, ez `/dev/sdX1` bezalako partizio
    batekin.

=== "macOS"

    ```sh
    diskutil list
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/rdiskN bs=4m
    ```

    Ordeztu `/dev/rdiskN` disko osoko gailu gordinarekin. Erabili
    `diskutil unmountDisk` lehenik macOSek memoriaren bolumenak muntatu baditu.

## Zer espero

MyrddinOS irudi bizia da, Debian Installer lehenetsitako abio-sarrera duela.
XFCE mahaigain bizia tekla-sakatze batera dago, beraz mahaigaina proba dezakezu
instalatu aurretik edo berreskuratzeko erabil dezakezu.

- Onartutako instalazio-bidea **UEFI soilik** da, GPT diseinuarekin eta 1 GiB-ko
  EFI sistema-partizioarekin. BIOS/legacy instalazioa nahita ez da onartzen.
- Diseinu lehenetsiak **LUKS2-rekin zifratutako LVM bolumen-talde** bat sortzen
  du, root eta swap dituena. Instalatzaileak diskoaren pasahitza eskatzen dizu; ez
  dago pasahitz lehenetsirik irudian txertatuta.
- Lehen abioan, ongietorri-aplikazioak hizkuntza nagusia eta bigarrena,
  bizilekua, teklatua, mahaigainaren itxura eta lokalizatzailearen
  eskualdeak eskatzen ditu.
- **Segurtasuna eta berreskuratzea** orriak TPM 2.0 sinatutako systemd-boot + UKI
  katearen aurka erregistra dezake, behin erabiliko den berreskuratze-gako bat
  sortu eta aukerako FIDO2 gako bat edo TOTP autentifikatzaile bat gehitu.
- Eguneko horma-paperen txandakatzea, hizkuntza-hobespenak eta mahaigaineko
  diseinuak geroago alda daitezke, berriro instalatu gabe.

## Sistemaren baldintzak

- **amd64** 64 biteko ordenagailua, **UEFI** firmwarearekin.
- Gutxienez **4 GB**-ko USB memoria; 8 GB edo handiagoa gomendatzen da.
- Helburuko diskoan dagoen edozein daturen segurtasun-kopia. Instalazioak diskoa
  birpartizionatzen du.
- Instalatu ondoren Interneterako sarbidea, segurtasun-eguneratzeetarako eta
  software gehigarrirako.

## Itxaron bitartean

<div class="grid cards" markdown>

-   [:lucide-book-open: __Irakurri dokumentazioa__](documentation/index.md)

    Arkitektura, segurtasun-balio lehenetsiak, eraikuntza-prozesua eta
    pertsonalizazioa.

-   [:lucide-shield-check: __Segurtasuna eta pribatutasuna__](documentation/security.md)

    Zer inplementatzen duten 1.0-ren balio lehenetsiek eta zer ez duen proiektuak
    aldarrikatzen.

-   [:lucide-git-branch: __Jarraitu proiektua__](https://github.com/myrddinos)

    Argitalpen-iragarkiak eta biltegiaren jarduera MyrddinOS GitHub erakundean
    agertuko dira.

</div>
