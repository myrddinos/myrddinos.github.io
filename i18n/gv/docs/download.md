---
description: Fys laadey neose as staidys feaysley son MyrddinOS 1.0 (Afallon).
hide:
  - toc
---

# Laadey neose MyrddinOS

<p class="mrd-kicker">Staidys y feaysley</p>

!!! warning "Cha nel y jalloo 1.0 ry-gheddyn da'n phobble foast"

    Ta MyrddinOS 1.0 (Afallon) ayns shickyraghey jerrinagh. Ta'n taabyl as ny
    coyrleyn heese soilshaghey cre vees er ny hoilshaghey as kys dy hickyraghey eh.
    Cha nel kianglaghyn laadey neose bio ec y traa shoh.

    Ny laad neose MyrddinOS veih ynnydyn scaaney third-party. Tra vees y feaysley
    aarloo, cha bee agh y duillag shoh as y sheshaght oikoil GitHub MyrddinOS myr ny
    h-ynnydyn oikoil.

## Y feaysley roie

| Nhee | Mynphoint |
| --- | --- |
| Feaysley | MyrddinOS 1.0 (Afallon) |
| Bun | Debian 13 "trixie" |
| Ard-obbrinys | amd64 |
| Jalloo | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Mooads faggys | 3.2 GB |
| Checksum | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Staid | **Ayns shickyraghey jerrinagh — cha nel eh ry-gheddyn foast** |

## C'raad vees yn ISO er ny hoilshaghey

Tra vees giatyn y feaysley harrish, bee yn jalloo as e checksum ry-akin ayns ny
h-ynnydyn shoh, ayns y chlaare shoh:

1. **Y duillag shoh** ec `https://www.myrddinos.org/download/`.
2. **GitHub Releases** ayns [sheshaght MyrddinOS](https://github.com/myrddinos).
3. **Scaaneyryn fogrit**, lesh checksumyn er ny hoilshaghey er lheh veih'n jalloo
   myr shen nagh vod scaane vrastit caghlaa yn daa jeu dy chiun.

Bee SHA-256 checksum 'sy feaysley. Ta checksumyn screeuit, SBOM as attestations
provenance nyn giatyn feaysley plannit roish feaysley pobbylagh lesh cooney.

## Shickyree roish my cur oo stiagh eh

Shickyree dy bragh y jalloo laadit neose roish my screeu oo eh gys saase USB. Cur
y magh rish y coadan `.sha256` er ny hoilshaghey.

=== "Linux as macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    Er macOS, ta `shasum -a 256` ry-gheddyn myrgeddin:

    ```sh
    shasum -a 256 myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

    Cur y brig `Hash` rish y checksum er ny hoilshaghey er y duillag shoh. Ny cur
    treisht er ennym y choadan ny lomarcan.

## Screeu yn jalloo gys USB

!!! danger "Jeeagh er y saase target daa cheayrt"

    Ta screeu gys y saase aggairagh stroie fysseree. Shickyree dy nee yn USB stick
    y target, cha nel disk sthie, roish my roie oo sarey erbee.

=== "Windows"

    Ymmyd [Rufus](https://rufus.ie/) ayns modus DD ny [Ventoy](https://www.ventoy.net/)
    dy screeu yn ISO hybrid gys USB stick dy 4 GB er y chooid sloo (8 GB er ny
    hoilshaghey).

=== "Linux"

    ```sh
    lsblk
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
    ```

    Cur saase USB slane ayns ynnyd `/dev/sdX`, cha nel partition myr `/dev/sdX1`.

=== "macOS"

    ```sh
    diskutil list
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/rdiskN bs=4m
    ```

    Cur y saase slane-disk aw ayns ynnyd `/dev/rdiskN`. Ymmyd `diskutil unmountDisk`
    hoshiaght my ta macOS er chur seose volumes erbee veih'n stick.

## Cre t'ou dy yerkal

Ta MyrddinOS çheet myr jalloo bio lesh Soiaghder Debian myr y chied reih goll er
bun. Ta'n desktop XFCE bio foast un vwoalley ogher er shoh, myr shen foddee oo yn
desktop y phrowal roish my cur oo stiagh eh ny ymmyd eh son aagheddyn.

- She **UEFI ny lomarcan** y raad soiaghey lesh cooney, lesh cummey GPT as
  partition corys EFI dy 1 GiB. Cha nel soiaghey BIOS/legacy er ny chur rish dy
  chiarail.
- Ta'n cummey cadjin croo **volume group LVM coodit lesh LUKS2** ta goaill stiagh
  root as swap. Ta'n soiaghder geearree yn fockle arrey disk ort; cha nel fockle
  arrey cadjin er ny chur stiagh 'sy jalloo.
- Er y chied gholl er bun, ta'n app failt geearree çhengey ghooie as nah çhengey,
  balley, keyboard, cummey desktop as ardjyn localiser.
- Foddee y duillag **Shickyrys as aagheddyn** TPM 2.0 y chur stiagh rish y çhianey
  systemd-boot + UKI screeuit, ogher aagheddyn un cheayrt y chroo, as ogher FIDO2
  ny authenticator TOTP y chur rish myr reih.
- Foddee cassey pabyryn boalley gagh laa, baren çhengey as cummaghyn desktop ve
  caghlaait ny s'anmey fegooish cur stiagh reesht.

## Aghinyn y chorys

- Co-earrooder **amd64** 64-bit lesh firmware **UEFI**.
- USB stick dy **4 GB** er y chooid sloo; 8 GB ny smoo er ny hoilshaghey.
- Coip hickyrys jeh fysseree erbee er y disk target. Ta soiaghey rheynn y disk
  reesht.
- Rolagh er yn eddyr-voggyl lurg soiaghey son noaagheyn shickyrys as software
  elley.

## Choud's t'ou fuirraght

<div class="grid cards" markdown>

-   [:lucide-book-open: __Lhaih y doamadys__](documentation/index.md)

    Ard-obbrinys, reighyn cadjin shickyrys, proses troggal as cliaghtey.

-   [:lucide-shield-check: __Shickyrys as preevaadjys__](documentation/security.md)

    Cre ta reighyn cadjin 1.0 cur ayns bree, as cre nagh vel y phroject jannoo imraa
    er.

-   [:lucide-git-branch: __Eiyrt er y phroject__](https://github.com/myrddinos)

    Bee fograghyn feaysley as obbraghey y stoyr ry-akin ayns sheshaght GitHub
    MyrddinOS.

</div>
