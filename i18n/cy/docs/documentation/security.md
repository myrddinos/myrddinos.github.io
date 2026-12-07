---
title: Diogelwch a phreifatrwydd
description: Rhagosodiadau diogelwch a phreifatrwydd MyrddinOS, gan gynnwys amgryptio, Secure Boot, ffactorau mewngofnodi a'r honiadau nad yw'r prosiect yn eu gwneud.
---

# Diogelwch a phreifatrwydd

<p class="mrd-kicker">Rhagosodiadau, gwarantau a chyfyngiadau</p>

Mae MyrddinOS yn etifeddu proses ddiogelwch Debian 13 ac yn ychwanegu
rhagosodiadau cynnyrch. Mae'r dudalen hon yn gwahanu'r hyn sydd wedi'i weithredu
oddi wrth yr hyn sydd wedi'i gynllunio, fel nad yw'r prosiect yn gor-honni.

## Sylfaen a diweddariadau

- Debian 13 "trixie" sefydlog, gyda `main`, `contrib`, `non-free` a
  `non-free-firmware` wedi'u ffurfweddu.
- Mae archif ddiogelwch Debian wedi'i galluogi.
- Mae `unattended-upgrades` wedi'i ffurfweddu ar gyfer tarddiadau diogelwch
  Debian.
- Mae bachyn APT MyrddinOS yn cuddio'r gwasanaeth `unattended-upgrade-shutdown`
  wrth gadw uwchraddiadau cyfnodol ymlaen, fel na all gwiriad cau sydd ar ddod
  rwystro Synaptic, y Catalog Ap neu `apt-get` ar y bwrdd gwaith.
- Mae ailgychwyn awtomatig wedi'i analluogi. Defnyddwyr a gweinyddwyr sy'n
  rheoli amser ailgychwyn.
- Mae `needrestart` yn datgelu gwasanaethau sydd angen ailgychwyn ar ôl
  diweddariad.

## Mynediad a gwasanaethau

- Dim gweinydd OpenSSH yn y ddelwedd bwrdd gwaith.
- Dim gwasanaeth rhwydwaith gwrando diofyn y tu hwnt i mDNS arferol y bwrdd
  gwaith, NetworkManager a'r stac argraffu.
- Mae cyfrif gwâr LightDM wedi'i analluogi.
- Nid yw mewngofnodi root wedi'i alluogi gan preseed y gosodwr.
- Nid oes cyfrinair diofyn wedi'i fewnosod yn y preseed. Rhaid i osodiadau heb
  oruchwyliaeth ddarparu hash lleol.
- Mae `sudo` ar gael i'r defnyddiwr cyntaf, fel y mae'n arferol ar fwrdd gwaith
  Debian.

## Rhagosodiadau kernel a rhwydwaith

Mae `/etc/sysctl.d/90-myrddinos-desktop.conf` yn gosod rhagosodiadau bwrdd
gwaith ceidwadol:

- `kernel.kptr_restrict=1`, `kernel.dmesg_restrict=1`
- `kernel.yama.ptrace_scope=1`
- hardlinks, symlinks, FIFOs a ffeiliau rheolaidd wedi'u hamddiffyn
- hidlo llwybr gwrthdro a chwcis SYN
- dim derbyn na hanfon ailgyfeiriadau ICMP

Rhagosodiadau bwrdd gwaith yw'r rhain, nid proffil gweinydd wedi'i galedu. Gall
datblygwr sydd angen `ptrace` ostwng y cwmpas dros dro gyda `sudo`.

## Preifatrwydd y bwrdd gwaith

- Mae telemetreg Firefox, astudiaethau, Pocket, safleoedd uchaf a noddir a
  chynnwys a noddir wedi'u hanalluogi gan bolisi.
- Mae gwelliannau AI Firefox wedi'u rhwystro trwy bolisi `AIControls`; mae Global
  Privacy Control a Do Not Track ymlaen.
- Mae Firefox a Thunderbird yn diofyn i Saesneg Prydain pan nad yw'r iaith a
  ddewiswyd wedi'i phecynnu, byth i Saesneg yr Unol Daleithiau.
- Mae LibreOffice yn diofyn i locale, arian ac amserlen dyddiad y defnyddiwr gyda
  chwymp yn ôl i Saesneg Prydain.
- Dim asiant telemetreg MyrddinOS, gofyniad cyfrif na dibyniaeth ar y cwmwl.
- Dim cyfranogiad yn `popularity-contest` Debian.

## Amgryptio disg, Secure Boot a ffactorau mewngofnodi

Mae'r gosodwr diofyn yn creu cynllun GPT UEFI yn unig gyda rhaniad system EFI o
1 GiB a grŵp cyfrol LVM wedi'i amgryptio â LUKS2 sy'n cynnwys root a swap.

- Mae'r gosodwr yn gofyn am gyfrinair y disg. Nid oes cyfrinair bootstrap wedi'i
  fewnosod yn y preseed na'r ISO.
- Mae tudalen **Diogelwch ac adfer** yr app croeso yn rheoli'r gadwyn systemd-boot
  + UKI wedi'i llofnodi, cofrestriad MOK, selio TPM 2.0 PCR 0+7+11 a'r allwedd
  adfer.
- Mae ffactorau mewngofnodi TOTP a FIDO2 dewisol yn cael eu gwirio cyn i'r stac
  PAM gael ei actifadu ar gyfer LightDM a `xfce4-screensaver`.
- Os yw allwedd FIDO2 wedi'i chofrestru yn LUKS2, mae slotiau TPM2 a chyfrinair yn
  cael eu dileu ac mae angen cyffwrdd â'r allwedd ar bob cychwyn. Yr allwedd
  adfer yw'r cwymp yn ôl brys.
- Mae allweddi llofnodi Secure Boot a PCR yn RSA-4096. Nid yw ML-DSA yn
  ddefnyddiol ar gyfer Secure Boot UEFI, shim/MOK na TPM 2.0 ar galedwedd
  gyfredol. Defnyddir ML-DSA-87 yn unig ar gyfer CA TLS lleol.

## Rhagosodiadau tystysgrif ac allwedd westeiwr SSH

Mae MyrddinOS yn cynhyrchu allweddi gweinydd lleol ar gromlin NIST P-521
(`secp521r1`). Nid yw RSA ac Ed25519 yn cael eu cynhyrchu yn ddiofyn.

- Mae generadur tystysgrif Debian wedi'i glytio i greu allweddi P-521 gyda
  SHA-512.
- Mae'r dystysgrif snakeoil ddiofyn yn cael ei chynhyrchu fesul gosodiad. Pan
  fydd OpenSSL 3.5+ yn datgelu ML-DSA-87, mae gan y dystysgrif allwedd pwnc P-521
  wedi'i llofnodi gan CA ML-DSA-87 lleol. Mae fersiynau OpenSSL hŷn yn cwympo'n
  ôl i dystysgrif hunan-lofnodedig ECDSA P-521.
- Mae gwasanaeth cychwyn cyntaf yn ailgynhyrchu'r dystysgrif snakeoil fel bod pob
  peiriant yn cael allwedd unigryw yn hytrach na rhannu allwedd y ddelwedd
  adeiladu.
- Pan fydd OpenSSH yn bresennol, dim ond allwedd westeiwr ECDSA P-521 sy'n cael
  ei chadw; mae allweddi gwesteiwr RSA, DSA ac Ed25519 yn cael eu dileu neu eu
  disodli.

## Beth nad yw'r prosiect yn ei honni

Nid yw MyrddinOS ar hyn o bryd yn honni:

- dilysu FIPS, cymeradwyaeth NCSC nac ardystiad CIS;
- adeiladau ailadroddadwy fesul darn;
- shims Secure Boot wedi'u llofnodi gan Bilberry na chadwyn gychwyn wedi'i
  llofnodi'n llawn ar gyfer pob peiriant;
- cymeradwyaeth Debian;
- ymrwymiad cefnogaeth cynhyrchu ar gyfer 1.0 (Afallon).

Nid yw presenoldeb pecynnau Debian, AppArmor, nftables na ffeil sysctl yn brawf
o'r honiadau hynny. Mae ystorfeydd wedi'u llofnodi, SBOM a phrovenance yn gatiau
rhyddhau wedi'u cynllunio cyn rhyddhau cyhoeddus â chefnogaeth.

## Adrodd am fater diogelwch

Nid yw'r cyswllt diogelwch cyhoeddus yn fyw eto. Cyn rhyddhau, bydd y prosiect yn
cyhoeddi cyfeiriad a fonitrwyd fel `security@myrddinos.org` a pholisi datgelu sy'n
cwmpasu cwmpas, targedau ymateb, adroddiadau wedi'u hamgryptio, cydlynu a
chredyd.

Mae adroddiad cyntaf defnyddiol yn cynnwys y fersiwn yr effeithir arni, y gydran,
achos prawf ailadroddadwy a'r effaith. Peidiwch â chynnwys credentials, data
cwsmeriaid na data personol trydydd parti. Mae prawf cysyniad byr a dynodwr
adeiladu union yn fwy defnyddiol na atodiad mawr.
