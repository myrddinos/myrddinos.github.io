# Goaill toshiaght

<p class="mrd-kicker">Veih laadey neose gys y chied gholl er bun</p>

Ta'n duillag shoh goll trooid y raad soiaghey MyrddinOS 1.0 ta ry-heet. Ta'n
ISO foast ayns shickyraghey jerrinagh, myr shen cha nel y laadey neose hene bio
foast; ta ny ceimyn heese soilshaghey cre vees jeant tra vees eh.

!!! warning "Roie-feaysley"

    Ny cur MyrddinOS 1.0 stiagh er greie gientyn foast. Ta'n raad soiaghey cadjin
    UEFI ny lomarcan as t'eh coodaghey yn disk. Jean coip hickyrys jeh dty fysseree
    hoshiaght.

## Roish my toshiaghey oo

- Co-earrooder **amd64** 64-bit lesh firmware **UEFI**. Cha nel soiaghey BIOS/legacy
  er ny chur rish.
- USB stick dy **4 GB** er y chooid sloo; 8 GB ny smoo er ny hoilshaghey.
- Coip hickyrys jeh dy chooilley nhee er y disk target. Ta soiaghey rheynn y disk
  reesht.
- Rolagh er yn eddyr-voggyl lurg soiaghey son noaagheyn shickyrys as software
  elley.

## 1. Shickyree yn jalloo

Laad neose yn ISO as e choadan `.sha256` veih ny h-ynnydyn oikoil ta lhiht er y
[duillag laadey neose](../download.md). Shickyree yn checksum roish my screeu oo
nhee erbee gys USB.

=== "Linux as macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    Er macOS foddee oo `shasum -a 256` ymmyd ayns ynnyd.

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

Cur y magh rish y checksum er ny hoilshaghey er y duillag laadey neose.

## 2. Screeu yn jalloo gys USB

Ymmyd greie ta screeu yn ISO ayns modus raw/DD. Er Windows, ta Rufus ayns modus DD
ny Ventoy cooie. Er Linux ny macOS, ymmyd `dd` as jeeagh daa cheayrt er y saase
target hoshiaght.

!!! danger "Bee y saase aggairagh er ny scryssey magh"

    Shickyree dy nee yn USB stick y target, cha nel disk sthie. Trog magh drives
    scughagh elley my t'ou gyn shickyrys.

## 3. Cur yn jalloo er bun

She jalloo bio hybrid eh yn ISO. Ta menu GRUB cur:

- **Cur stiagh MyrddinOS** — Soiaghder Debian ayns modus live-installer. Shen y
  reih cadjin.
- **Prowal MyrddinOS** — y desktop XFCE bio, ymmydagh son prowal yiarnrey as son
  aagheddyn.

Ta Secure Boot er ny chur rish trooid çhianey systemd-boot + UKI screeuit lesh cur
stiagh MOK. Foddee y chied reagh Secure Boot aahoshiaghey MOK Manager laue y
geearree; ta'n app failt soilshaghey yn immeeaght lurg soiaghey.

## 4. Cur stiagh

She raad y soiaghder lesh cooney:

1. Cummey disk **GPT UEFI ny lomarcan** lesh partition corys EFI dy 1 GiB.
2. **Volume group LVM coodit lesh LUKS2** ta goaill stiagh root as swap.
3. Fockle arrey disk ta oo hene er reih. Cha nel fockle arrey cadjin ny secret
   bootstrap er ny chur stiagh 'sy jalloo.
4. Hostname er ny chroo ayns cummey sauchey `adjective-noun`, roie-lhieant as
   so-chaghlaa.
5. Y chied choontey ymmydey, lesh `sudo` ry-gheddyn myr ta cadjin er desktop
   Debian.

Ta'n matrix slane soiaghey/aahoshiaghey/yiarnrey foast er ny hickyraghey son 1.0.
My ta soiaghey failleil, freill loggyn y soiaghder as checksum kiart y jalloo.

## 5. Y chied gholl er bun

Ta app Failt MyrddinOS roie er y chied loggal stiagh. T'eh geearree:

- çhengey ghooie as nah çhengey,
- balley,
- cummey keyboard,
- cummey as oardagh desktop,
- ardjyn localiser son pabyryn boalley as noteyn cultooragh.

Ta cummaghyn y desktop, ayns y chlaare: **MyrddinOS** (geayney as cobbyr, y reih
cadjin), **Bilberry Developer**, **Windows 10 Blue** as **macOS (McOS)**. Ta ny
reihyn Windows as macOS myrgeddin caghlaa yn panel gys y chummey taskbar ny dock ta
co-reggyrt.

She'n duillag **Shickyrys as aagheddyn** y boayl raad t'ou cur stiagh cagleeaghyn
shickyrys y ghreie:

- sealey TPM 2.0 rish y çhianey goll er bun screeuit (PCR 0+7+11),
- ogher aagheddyn un cheayrt ta shegin dhyt y hashtey dy sauchey,
- factoraghyn loggal stiagh FIDO2 ny TOTP myr reih son LightDM as locker scaailan
  XFCE.

My t'ou cur ogher FIDO2 stiagh ayns LUKS2, bee eh eignit ec dagh goll er bun.
Freill yn ogher aagheddyn ayns boayl er lheh veih'n ghreie.

## 6. Feddyn dty raad

Foddee cummey y panel ve caghlaait ec traa erbee:

```sh
myrddinos-layout list
myrddinos-layout apply windows
myrddinos-layout apply macos
myrddinos-layout current
```

Ta cassey pabyryn boalley geiyrt er yn ard t'ou er reih dy cadjin. Dy chaghlaa eh:

```sh
myrddinos-wallpaper region wales
myrddinos-wallpaper regions wales,scotland
myrddinos-wallpaper all
```

Ta **Catalogue App MyrddinOS** 'sy menu. T'eh lhaih rolley pacqueydyn kiarit,
soilshaghey filteryn kied as mynphointyn pacqueydyn, cur soiagheyn ayns queue, as
freayll y çhymney as magh apt/dpkg noa ayns y linney. Ta'n rheynn **Shickyrys as
preevaadjys** goaill stiagh Proton VPN, Proton Pass as ClamAV/rkhunter myr reih
elley da Malwarebytes.

## Cummal gagh laa

- Ta noaagheyn shickyrys Debian er ny chur ayns bree liorish `unattended-upgrades`.
- Ta aahoshiaghey hene-obbragh er ny chur magh; t'ou hene reih tra dy aahoshiaghey.
- Ta `needrestart` soilshaghey shirveishyn ta geearree aahoshiaghey lurg noaagheyn.
- Ta telemetry, studeyryn, stoo sponsyt as lhiasaghey AI Firefox er ny chur magh
  liorish polasee. Ta Global Privacy Control as Do Not Track er ny chur ayns bree.
- Cha nel agent telemetry, feme er coontey ny lhiantyn er kay MyrddinOS.

## My ta nhee erbee goll ass y raad

She'n session bio y raad aagheddyn: cur yn USB er bun, reih **Prowal MyrddinOS**, as
ymmyd y desktop bio dy ronsey ny dy lhiassaghey yn corys soiaghit. Freill loggyn y
soiaghder as checksum y jalloo marish report bug erbee.

Lhisagh reports shickyrys geiyrt er y pholasee er y duillag [Shickyrys as
preevaadjys](security.md). Ny cur credentials, fysseree custym ny fysseree
persoonagh third-party ayns chied report.
