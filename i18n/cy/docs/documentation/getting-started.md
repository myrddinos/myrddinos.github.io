---
title: Dechrau
description: O lawrlwytho MyrddinOS i'r cychwyn cyntaf, gan gynnwys gwirio, ysgrifennu i USB, gosod a'r profiad croeso.
---

# Dechrau

<p class="mrd-kicker">O lawrlwytho i'r cychwyn cyntaf</p>

Mae'r dudalen hon yn mynd trwy lwybr gosod disgwyliedig MyrddinOS 1.0. Mae'r ISO
yn dal yn y cam dilysu terfynol, felly nid yw'r lawrlwytho ei hun yn fyw eto;
mae'r camau isod yn disgrifio beth fydd yn digwydd pan fydd.

!!! warning "Cyn-rhyddhad"

    Peidiwch â gosod MyrddinOS 1.0 ar beiriant cynhyrchu eto. Mae'r llwybr gosod
    diofyn yn UEFI yn unig ac yn amgryptio'r disg. Gwnewch gopi wrth gefn o'ch
    data yn gyntaf.

## Cyn i chi ddechrau

- Cyfrifiadur **amd64** 64-bit gyda firmware **UEFI**. Nid yw gosod BIOS/legacy
  yn cael ei gefnogi.
- Ffon USB o leiaf **4 GB**; argymhellir 8 GB neu fwy.
- Copi wrth gefn o bopeth ar y disg targed. Mae gosod yn ailranu'r disg.
- Mynediad i'r rhyngrwyd ar ôl gosod ar gyfer diweddariadau diogelwch a meddalwedd
  ychwanegol.

## 1. Gwirio'r ddelwedd

Lawrlwythwch yr ISO a'i ffeil `.sha256` o'r lleoliadau swyddogol a restrir ar y
[dudalen lawrlwytho](../download.md). Gwirwch y swm gwirio cyn ysgrifennu unrhyw
beth i USB.

=== "Linux a macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    Ar macOS gallwch ddefnyddio `shasum -a 256` yn lle hynny.

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

Cymharwch yr allbwn â'r swm gwirio a gyhoeddwyd ar y dudalen lawrlwytho.

## 2. Ysgrifennu'r ddelwedd i USB

Defnyddiwch offeryn sy'n ysgrifennu'r ISO yn y modd raw/DD. Ar Windows, mae Rufus
yn y modd DD neu Ventoy yn addas. Ar Linux neu macOS, defnyddiwch `dd` a
gwiriwch y ddyfais darged yn gyntaf.

!!! danger "Bydd y ddyfais anghywir yn cael ei dileu"

    Cadarnhewch mai'r ffon USB yw'r targed, nid disg mewnol. Tynnwch y plygiau o
    yriannau symudol eraill os ydych yn ansicr.

## 3. Cychwyn y ddelwedd

Mae'r ISO yn ddelwedd fyw hybrid. Mae dewislen GRUB yn cynnig:

- **Gosod MyrddinOS** — Gosodwr Debian yn y modd live-installer. Dyma'r cofnod
  diofyn.
- **Rhoi cynnig ar MyrddinOS** — bwrdd gwaith XFCE byw, yn ddefnyddiol ar gyfer
  profi caledwedd ac ar gyfer adfer.

Cefnogir Secure Boot trwy gadwyn systemd-boot + UKI wedi'i llofnodi gyda
chofrestriad MOK. Efallai y bydd angen un ailgychwyn â llaw yn y MOK Manager ar
gyfer y gosodiad Secure Boot cyntaf; mae'r app croeso yn egluro'r broses ar ôl
gosod.

## 4. Gosod

Y llwybr gosodwr a gefnogir yw:

1. Cynllun disg **GPT UEFI yn unig** gyda rhaniad system EFI o 1 GiB.
2. **Grŵp cyfrol LVM wedi'i amgryptio â LUKS2** sy'n cynnwys root a swap.
3. Cyfrinair disg a ddewiswch. Nid oes cyfrinair diofyn na chyfrinach bootstrap
   wedi'i fewnosod yn y ddelwedd.
4. Enw gwesteiwr wedi'i gynhyrchu ar ffurf diogel `ansoddair-berf`
   (adjective-noun), wedi'i rag-lenwi ac yn olygadwy.
5. Y cyfrif defnyddiwr cyntaf, gyda `sudo` ar gael fel y mae'n arferol ar fwrdd
   gwaith Debian.

Mae'r matrics gosod/ailgychwyn/caledwedd llawn yn dal i gael ei ddilysu ar gyfer
1.0. Os bydd gosodiad yn methu, cadwch logiau'r gosodwr a swm gwirio union y
ddelwedd.

## 5. Y cychwyn cyntaf

Mae app MyrddinOS Welcome yn rhedeg ar y mewngofnodi cyntaf. Mae'n gofyn am:

- iaith gyntaf ac eilaidd,
- man cartref,
- cynllun bysellfwrdd,
- golwg a chynllun y bwrdd gwaith,
- rhanbarthau'r lleolwr ar gyfer papur wal a nodiadau diwylliannol.

Y golwgau bwrdd gwaith, yn y drefn hon: **MyrddinOS** (gwyrdd a chopr, y diofyn),
**Bilberry Developer**, **Windows 10 Blue** a **macOS (McOS)**. Mae'r opsiynau
Windows a macOS hefyd yn newid y panel i'r bar tasgau neu'r doc cyfatebol.

Y dudalen **Diogelwch ac adfer** yw lle rydych yn cofrestru nodweddion diogelwch
y peiriant:

- selio TPM 2.0 yn erbyn y gadwyn gychwyn wedi'i llofnodi (PCR 0+7+11),
- allwedd adfer unwaith y mae'n rhaid i chi ei chadw'n ddiogel,
- ffactorau mewngofnodi FIDO2 neu TOTP dewisol ar gyfer LightDM a chlo tîm XFCE.

Os ydych yn cofrestru allwedd FIDO2 yn LUKS2, bydd yn ofynnol ar bob cychwyn.
Cadwch yr allwedd adfer yn rhywle ar wahân i'r peiriant.

## 6. Dod o hyd i'ch ffordd o amgylch

Gellir newid cynllun y panel ar unrhyw adeg:

```sh
myrddinos-layout list
myrddinos-layout apply windows
myrddinos-layout apply macos
myrddinos-layout current
```

Mae cylchdro'r papur wal yn dilyn eich rhanbarth a ddewiswyd yn ddiofyn. I'w
newid:

```sh
myrddinos-wallpaper region wales
myrddinos-wallpaper regions wales,scotland
myrddinos-wallpaper all
```

Mae **Catalog Ap MyrddinOS** yn y ddewislen. Mae'n darllen rhestr becynnau
wedi'i churadu, yn dangos hidlwyr trwydded a manylion pecyn, yn ciwio gosodiadau,
ac yn cadw'r crynodeb a'r allbwn apt/dpkg diweddar yn fewnol. Mae'r adran
**Diogelwch a Phreifatrwydd** yn cynnwys Proton VPN, Proton Pass ac amgen
ClamAV/rkhunter i Malwarebytes.

## Cynnal a chadw bob dydd

- Mae diweddariadau diogelwch Debian yn cael eu cymhwyso gan
  `unattended-upgrades`.
- Mae ailgychwyn awtomatig wedi'i analluogi; chi sy'n dewis pryd i ailgychwyn.
- Mae `needrestart` yn adrodd ar wasanaethau sydd angen ailgychwyn ar ôl
  diweddariadau.
- Mae telemetreg Firefox, astudiaethau, cynnwys a noddir a gwelliannau AI wedi'u
  hanalluogi gan bolisi. Mae Global Privacy Control a Do Not Track ymlaen.
- Nid oes asiant telemetreg MyrddinOS, gofyniad cyfrif na dibyniaeth ar y cwmwl.

## Os aiff rhywbeth o'i le

Y sesiwn fyw yw'r llwybr adfer: cychwynnwch y USB, dewiswch **Rhoi cynnig ar
MyrddinOS**, a defnyddiwch y bwrdd gwaith byw i archwilio neu atgyweirio'r system
sydd wedi'i gosod. Cadwch logiau'r gosodwr a swm gwirio'r ddelwedd gydag unrhyw
adroddiad nam.

Dylai adroddiadau diogelwch ddilyn y polisi ar y dudalen [Diogelwch a
phreifatrwydd](security.md). Peidiwch â chynnwys credentials, data cwsmeriaid na
data personol trydydd parti mewn adroddiad cyntaf.
