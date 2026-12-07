# Dalleth

<p class="mrd-kicker">Dhyworth iskarga dhe'n kynsa bout</p>

An folen ma a gerdh dre fordh installya dell waytyir rag MyrddinOS 1.0. An
ISO yw hwath y'n valsya diwedha, ytho nyns yw an iskarga y honan byw hwath;
an kammow a-dhann a dheskrif pyth a hwyrvydh pan vo.

!!! warning "Kyns-dylans"

    Na installeywgh MyrddinOS 1.0 war jynn produyans hwath. An fordh
    installya dre dhefowt yw UEFI hepken hag a enkrypt an disk. Gwrewgh
    kopia-gwitha agas data kynsa.

## Kyns dalleth

- Jynn-amontya **amd64** 64-bit gans firmware **UEFI**. Installyans BIOS/legacy
  nyns yw skoodhys.
- Bash USB a **4 GB** dhe'n lyha; 8 GB po moy yw komendys.
- Kopia-gwitha a bup-tra war an disk medras. Installyans a rann an disk arta.
- Hedhas dhe'n kesrosweyth wosa installya rag nowedhyansow diogeledh ha
  medhelweyth moy.

## 1. Gwiriwgh an imach

Iskargowgh an ISO ha'y restren `.sha256` dhyworth an leow sodhogel kovadhys
war an [folen Iskarga](../download.md). Gwiriwgh an checksum kyns skrifa
travyth dhe USB.

=== "Linux ha macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    War macOS hwi a yll devnydhya `shasum -a 256` yn le henna.

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

Kesskrifewgh an ervyn gans an checksum dyllys war an folen iskarga.

## 2. Skrifewgh an imach dhe USB

Devnydhyewgh toul a skrif an ISO yn modh raw/DD. War Windows, Rufus yn modh DD
po Ventoy yw gwiw. War Linux po macOS, devnydhyewgh `dd` ha dhewwirya an
devis medras kynsa.

!!! danger "An devis kamm a vydh diles"

    Konfirmewgh bos an medras an devis USB, a-der disk a-bervedh. Dihonowgh
    dramellow removadow arall mar ny wosowgh sur.

## 3. Boutyewgh an imach

An ISO yw imach byw hybrid. An menu GRUB a brovi:

- **Installya MyrddinOS** — an Debian Installer yn modh live-installer. Hemma
  yw an entra dre dhefowt.
- **Assaya MyrddinOS** — an desktop XFCE byw, dhe les rag prevya kedhwel ha
  rag quilheans.

Secure Boot yw skoodhys dre gadon sineys systemd-boot + UKI gans rollyans
MOK. An kynsa settyans Secure Boot a yll govyn unn dasweles manuel MOK
Manager; an app dynnargh a dheskrif an resegva wosa installya.

## 4. Installyewgh

An fordh installyer skoodhys yw:

1. Desedhans disk **UEFI hepken GPT** gans rann system EFI a 1 GiB.
2. **Bagas volum LVM enkryptys gans LUKS2** a syns gwreydhenn ha swap.
3. Geryow-tremen disk dewisys genowgh hwi. Nyns eus ger-tremen dre dhefowt
   po sekret bootstrap kudhys y'n imach.
4. Hanow-jynn gennys yn furv dhiogel `adjective-noun`, raklenwys ha
   golegadow.
5. An kynsa akont devnydhyer, gans `sudo` kavadow kepar dell yw standard war
   desktop Debian.

An matriks kowal installya/dasweles/kedhwel yw hwath ow pos valsyes rag 1.0.
Mar falla installyans, gwithowgh kovadhow an installyer ha'n checksum imach
poran.

## 5. An kynsa bout

An app Dynnargh MyrddinOS a res war an kynsa ynsela. Hi a wovyn rag:

- yeth gynsa hag eyl,
- le tre,
- desedhans an klavya,
- gwel ha desedhans an desktop,
- ranndiryow leolegydh rag papiryow fos ha notys gonisek.

An gwelow desktop yw, y'n aray: **MyrddinOS** (gwyrdh ha kober, an defowt),
**Bilberry Developer**, **Windows 10 Blue** ha **macOS (McOS)**. An dewisyow
Windows ha macOS a skwych ynwedh an panel dhe'n desedhans barr-ober po dock a
gesskrif.

An folen **Diogeledh ha quilheans** yw le may rollyowgh nasow diogeledh an
jynn:

- sela TPM 2.0 erbynn an gadon bout sineys (PCR 0+7+11),
- alhwedh quilheans unn-tro a dal bos gwithys genowgh yn diogel,
- faktorow ynsela FIDO2 po TOTP opcyonal rag LightDM ha alhwedher skrin XFCE.

Mar rollyowgh alhwedh FIDO2 yn LUKS2, yma edhom anodho orth pub bout. Gwithowgh
an alhwedh quilheans yn neb le diberthys dhyworth an jynn.

## 6. Kevydh agas fordh a-dro

Desedhans an panel a yll bos chanjys prys pynag:

```sh
myrddinos-layout list
myrddinos-layout apply windows
myrddinos-layout apply macos
myrddinos-layout current
```

Troyll an papir fos a hol agas ranndir dewisys dre dhefowt. Dhe y janjya:

```sh
myrddinos-wallpaper region wales
myrddinos-wallpaper regions wales,scotland
myrddinos-wallpaper all
```

An **Katalog App MyrddinOS** yw y'n menu. Ev a red rol pakasow hwithrys, a
dhiskwedh filtrys leshyans ha manylyon pakasow, a worr installyansow yn renk,
hag a with an berrskrif hag ervyn apt/dpkg a-gynsow yn-linen. An rann
**Diogeledh ha Prenter** a syns Proton VPN, Proton Pass hag alternatyv
ClamAV/rkhunter dhe Malwarebytes.

## Mentenans pemdhyek

- Nowedhyansow diogeledh Debian yw gorrys gans `unattended-upgrades`.
- Daswelesow awtomatek yw diweythys; hwi a dhewis prys dasweles.
- `needrestart` a dheriv gastonethow a's teves edhom a dhasweles wosa
  nowedhyansow.
- Telemetreg Firefox, studhyansow, dalgh skoedhys ha gwelleansow AI yw
  diweythys dre bolisi. Global Privacy Control ha Do Not Track yw byw.
- Nyns eus ajent telemetreg MyrddinOS, edhom a akont na dependens a cloud.

## Mar kwra travyth mos kamm

An esedh byw yw an fordh quilheans: boutyewgh an USB, dewisewgh **Assaya
MyrddinOS**, ha devnydhyewgh an desktop byw dhe hwithra po ewnhe an system
installys. Gwithowgh kovadhow an installyer ha checksum an imach gans neb
derivas bug.

Derivadow diogeledh a dal holya an polisi war an folen [Diogeledh ha
prenter](security.md). Na guntellewgh kredensyals, data kustomer po data
personel tredhynsi parti yn kynsa derivas.
