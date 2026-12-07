# Shickyrys as preevaadjys

<p class="mrd-kicker">Reighyn cadjin, garantys as cagliaghyn</p>

Ta MyrddinOS eiraghey proses shickyrys Debian 13 as cur rish reighyn cadjin product.
Ta'n duillag shoh scarrey ny ta currit ayns bree veih ny ta plannit, myr shen nagh
jean y phroject ro-imraa.

## Bun as noaagheyn

- Debian 13 "trixie" stabyl, lesh `main`, `contrib`, `non-free` as
  `non-free-firmware` er ny reagh.
- Ta stoyr shickyrys Debian er ny chur ayns bree.
- Ta `unattended-upgrades` er ny reagh son bunyn shickyrys Debian.
- Ta hook APT MyrddinOS coodaghey yn shirveish `unattended-upgrade-shutdown`
  choud's ta upgrades periodagh er ny chummal ayns bree, myr shen nagh vod check
  shutdown ta ry-heet cur lhiettrimys er Synaptic, y Catalogue App ny `apt-get` er y
  desktop.
- Ta aahoshiaghey hene-obbragh er ny chur magh. Ta ymmydee as reireyderyn stiurey
  traa yn aahoshiaghey.
- Ta `needrestart` soilshaghey shirveishyn ta geearree aahoshiaghey lurg noaaghey.

## Rolagh as shirveishyn

- Cha nel server OpenSSH 'sy jalloo desktop.
- Cha nel shirveish moggyl ta clashtyn dy cadjin çheu mooie jeh mDNS, NetworkManager
  as stack clou cadjin y desktop.
- Ta coontey guest LightDM er ny chur magh.
- Cha nel loggal stiagh root er ny chur ayns bree liorish preseed y soiaghder.
- Cha nel fockle arrey cadjin er ny chur stiagh 'sy preseed. Shegin da soiagheyn gyn
  arrey hash ynnydagh y chur.
- Ta `sudo` ry-gheddyn da'n chied ymmydey, myr ta cadjin son desktop Debian.

## Reighyn cadjin kernel as moggyl

Ta `/etc/sysctl.d/90-myrddinos-desktop.conf` soiaghey reighyn cadjin desktop
freilltagh:

- `kernel.kptr_restrict=1`, `kernel.dmesg_restrict=1`
- `kernel.yama.ptrace_scope=1`
- hardlinks, symlinks, FIFOs as coadanyn cadjin er ny ghaa-dey
- filtering reverse-path as cookies SYN
- cha nel goaill rish ny cur ICMP redirects

She reighyn cadjin desktop ad, cha nel profaal server creoghit. Foddee troggeyder ta
laccal `ptrace` y scope y chur sheese dy hraa lesh `sudo`.

## Preevaadjys desktop

- Ta telemetry, studeyryn, Pocket, top sites sponsyt as stoo sponsyt Firefox er ny
  chur magh liorish polasee.
- Ta lhiasagheyn AI Firefox er ny lhiettrimys trooid polasee `AIControls`; ta Global
  Privacy Control as Do Not Track er ny chur ayns bree.
- Ta Firefox as Thunderbird çheet er Baarle Ghoaldagh my ta çhengey er ny reih gyn
  pacqueyd, cha nel dy bragh er Baarle Americaanagh.
- Ta LibreOffice çheet er locale, argid as cummey date yn ymmydey lesh Baarle
  Ghoaldagh myr fallback.
- Cha nel agent telemetry, feme er coontey ny lhiantyn er kay MyrddinOS.
- Cha nel ayrn 'sy `popularity-contest` Debian.

## Coodaghey disk, Secure Boot as factoraghyn loggal stiagh

Ta'n soiaghder cadjin croo cummey GPT UEFI ny lomarcan lesh partition corys EFI dy
1 GiB as volume group LVM coodit lesh LUKS2 ta goaill stiagh root as swap.

- Ta'n soiaghder geearree fockle arrey y disk. Cha nel fockle arrey bootstrap er ny
  chur stiagh 'sy preseed ny 'syn ISO.
- Ta duillag **Shickyrys as aagheddyn** app y failt stiurey yn çhianey systemd-boot
  + UKI screeuit, cur stiagh MOK, sealey TPM 2.0 PCR 0+7+11 as yn ogher aagheddyn.
- Ta factoraghyn loggal stiagh TOTP as FIDO2 myr reih er ny hickyraghey roish my vel
  y stack PAM currit ayns bree son LightDM as `xfce4-screensaver`.
- My ta ogher FIDO2 er ny chur stiagh ayns LUKS2, ta ny slots TPM2 as fockle arrey er
  ny scughey as ta feme er bentyn rish yn ogher ec dagh goll er bun. Ta'n ogher
  aagheddyn foast y fallback imneagh.
- Ta ogheryn screeu Secure Boot as PCR RSA-4096. Cha nel ML-DSA yn-ymmyd son UEFI
  Secure Boot, shim/MOK ny TPM 2.0 er yiarnrey roie. Cha nel ML-DSA-87 ymmydit agh
  son y CA TLS ynnydagh.

## Reighyn cadjin certificate as host-key SSH

Ta MyrddinOS croo ogheryn server ynnydagh er curve NIST P-521 (`secp521r1`). Cha nel
RSA as Ed25519 er nyn groo dy cadjin.

- Ta generator certificate Debian er ny phaatchail dy chroo ogheryn P-521 lesh
  SHA-512.
- Ta'n certificate snakeoil cadjin er ny chroo gagh soiaghey. Tra ta OpenSSL 3.5+
  soilshaghey ML-DSA-87, ta ogher subject P-521 ec y certificate er ny screeu liorish
  CA ML-DSA-87 ynnydagh. Ta lhiegganyn OpenSSL shinney çheet er certificate
  self-signed P-521 ECDSA.
- Ta shirveish chied gholl er bun aachroo yn certificate snakeoil myr shen dy vod gagh
  greie ogher er lheh y gheddyn ayns ynnyd dy reynn ogher y jalloo troggal.
- Tra ta OpenSSH ayn, cha nel agh host key P-521 ECDSA er ny freayll; ta host keys
  RSA, DSA as Ed25519 er ny scughey ny er ny gcur ayns ynnyd.

## Cre nagh vel y phroject jannoo imraa er

Cha nel MyrddinOS jiu jannoo imraa er:

- shickyraghey FIPS, approvals NCSC ny certification CIS;
- troggalyn aachoobragh bit-for-bit;
- shims Secure Boot screeuit liorish Bilberry ny çhianey goll er bun lane screeuit
  son gagh greie;
- endorsement Debian;
- gealltanas cooney gientynagh son 1.0 (Afallon).

Cha nel ny pacqueydyn Debian, AppArmor, nftables ny coadan sysctl nyn feanish jeh ny
himraaghyn shen. Ta stoyryn screeuit, SBOM as provenance nyn giatyn feaysley plannit
roish feaysley pobbylagh lesh cooney.

## Cur report er cooish shickyrys

Cha nel y contact shickyrys pobbylagh bio foast. Roish y feaysley, curree y
phroject magh address er ny arrey myr `security@myrddinos.org` as polasee
soilshaghey ta coodaghey scope, targetyn freggyrt, reports coodit, cohaggey as
enney.

Ta report mie toshiaghtagh goaill stiagh y lhieggan ta bentyn rish, y component, case
test aachoobragh as y impact. Ny cur credentials, fysseree custym ny fysseree
persoonagh third-party. Ta proof of concept minimal as identifier troggal kiart ny
smoo ymmydagh na attachment mooar.
