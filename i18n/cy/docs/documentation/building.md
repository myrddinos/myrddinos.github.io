---
title: Adeiladu'r ddelwedd
description: Llifo gwaith adeiladu MyrddinOS gyda live-build Debian mewn cynhwysydd Debian 13 wedi'i binio.
---

# Adeiladu'r ddelwedd

<p class="mrd-kicker">Llif gwaith adeiladu ailadroddadwy</p>

Mae MyrddinOS yn cael ei adeiladu gyda `live-build` Debian y tu mewn i gynhwysydd
Debian 13 wedi'i binio. Peidiwch ag adeiladu'r ISO yn uniongyrchol ar Windows;
y cynhwysydd yw'r toolchain a gefnogir ac mae'n cadw'r canlyniad yn annibynnol o
ddosbarthiad y gwesteiwr.

## Rhagofynion

- Docker Desktop (yn rhedeg) neu Podman gyda pheiriant cynhwysydd Linux.
- Git.
- Tua **25 GB o le disg rhydd** ar gyfer adeilad glân, ynghyd â'r ystorfa a'r
  papurau wal.
- 8 GB RAM a 4 CPU wedi'u hargymell.
- Mynediad i'r rhwydwaith i `deb.debian.org` a `security.debian.org`.

Ar Windows, galluogwch backend WSL 2 Docker Desktop. Mae'r lapiwr PowerShell yn
allforio'r goeden **wedi'i chyflawni** (`git archive HEAD`) i gyfrol Docker
frodorol ac yn adeiladu yno. Nid yw bind mounts NTFS yn darparu'r semanteg system
ffeiliau sydd ei hangen ar debootstrap ac maent yn methu wrth echdynnu pecynnau.
Cyflawnwch newidiadau cyn rhedeg adeilad Windows; nid yw ffeiliau heb eu cyflawni
yn cael eu cynnwys.

## Dechrau cyflym

O waelod yr ystorfa:

```powershell
# Windows PowerShell
.\build\build.ps1 build
```

```sh
# Linux or WSL
make build
# or
./build/build.sh build
```

Mae'r rhediad cyntaf yn adeiladu delwedd y toolchain, yna'n bootstrap Debian ac
yn cydosod yr ISO. Disgwyliwch 20–60 munud yn dibynnu ar gyflymder y rhwydwaith
a'r disg.

Allbwn:

```text
myrddinos-1.0-afallon-amd64.hybrid.iso
```

Mae `live-build` yn ysgrifennu'r ddelwedd i waelod yr ystorfa. Mae'r ISO yn
cynnwys:

- sesiwn bwrdd gwaith XFCE byw;
- Gosodwr Debian yn y modd live-installer;
- llwybr cychwyn **UEFI yn unig** (mae gosod BIOS/legacy wedi'i dynnu'n fwriadol);
- pecynnau, brandio, papurau wal a rhagosodiadau cychwyn cyntaf MyrddinOS;
- yr offer LUKS2/LVM/UKI/Secure Boot a ddefnyddir gan dudalen diogelwch yr app
  croeso.

## Targedau

| Gorchymyn | Gweithred |
| --- | --- |
| `.\build\build.ps1 config` / `make config` | Cynhyrchu cyfluniad live-build yn unig |
| `.\build\build.ps1 build` / `make build` | Ffurfweddu ac adeiladu'r ISO |
| `.\build\build.ps1 shell` / `make shell` | Plisgyn adeiladu Debian 13 rhyngweithiol |
| `.\build\build.ps1 clean` / `make clean` | Tynnu cyflwr live-build a delweddau a gynhyrchwyd |
| `make verify` | Gwiriadau ystorfa, ffeiliau testun, XML, JSON a metadata papur wal |
| `make test` | Profion CLI cynllun a phapur wal |
| `make sheets` | Taflenni cyswllt QA papur wal o ymgeiswyr a gasglwyd |
| `make wallpapers` | Ail-lawrlwytho'r pecyn papur wal a ddewiswyd a'r gydnabyddiaeth |

Mae `make` angen plisgyn POSIX. Ar Windows, defnyddiwch y lapiwr PowerShell neu
redeg y Makefile yn WSL. Y lapiwr PowerShell yw'r prif lwybr ar Windows.

## Beth mae'r lapiwr yn ei wneud

1. Adeiladu `build/Dockerfile` fel `myrddinos/build:13` o `debian:13-slim`.
2. Ar Windows, glanhau cyfrol Docker `myrddinos-build-13` ac echdynnu
   `git archive HEAD` iddi; ar Linux mae'n bind-mountio'r goeden waith.
3. Ychwanegu `CAP_SYS_ADMIN` ar gyfer gweithrediadau chroot live-build.
4. Gweithredu `./auto/build` (neu'r weithred a ofynnwyd amdani).
5. Ar ôl adeilad Windows llwyddiannus, copïo'r ISO a'r swm gwirio yn ôl i waelod
   yr ystorfa.

Os na all eich peiriant gyflawni mounts live-build gyda `SYS_ADMIN`, defnyddiwch:

```powershell
$env:MYRDDINOS_PRIVILEGED = "1"
.\build\build.ps1 build
```

```sh
MYRDDINOS_PRIVILEGED=1 ./build/build.sh build
```

Mae `--privileged` yn gwymp yn ôl, nid y diofyn. Mae'n well trwsio cyfluniad
galluoedd eich peiriant cynhwysydd.

## Cynllun adeiladu

```text
auto/config          live-build options (distribution, mirrors, ISO identity)
auto/build           `lb build noauto`
auto/clean           `lb clean noauto --purge`
config/package-lists active package manifests
config/includes.chroot files installed into the live root
config/hooks/normal  chroot hooks, run in filename order
config/preseed       Debian Installer preseed profile
build/Dockerfile     Debian 13 toolchain
```

Mae cyflwr live-build a gynhyrchwyd (`config/binary`, `config/chroot`,
`config/bootstrap`, `config/rootfs`) ac arteffactau ISO yn cael eu hanwybyddu gan
git. Peidiwch â chyflawni cyfryngau gosod i'r ystorfa; cyhoeddwch ryddhau ar
wahân.

## Cyn i chi gyhoeddi adeilad

Nid yw adeilad ISO llwyddiannus yn rhyddhau. Rhedwch wiriadau'r ystorfa a
phrofion y bwrdd gwaith, yna dilyswch y ddelwedd ar galedwedd go iawn a rhithwir.
Mae'r dudalen broses rhyddhau yn rhestru'r gatiau y mae'n rhaid eu pasio, gan
gynnwys y matrics gosod, arteffactau wedi'u llofnodi, SBOM a phrovenance.
