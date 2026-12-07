# Drehevel an imach

<p class="mrd-kicker">Resegva drehevel a yll bos daswrys</p>

MyrddinOS yw drehevys gans `live-build` Debian a-bervedh yn kontayner Debian
13 pynnys. Na wrewgh drehevel an ISO war Windows yn tiskwedh; an kontayner yw
an toolchain skoodhys hag a with an sywyans anserghogol dhyworth lesrann an
host.

## Ragwiryow

- Docker Desktop (ow resek) po Podman gans jynn kontayner Linux.
- Git.
- A-dro dhe **25 GB a spas disk rydh** rag drehevyans glan, ha war benn
  henna an repodory ha'n papiryow fos.
- 8 GB RAM ha 4 CPU komendys.
- Hedhas kesrosweyth dhe `deb.debian.org` ha `security.debian.org`.

War Windows, bywhewgh backend WSL 2 Docker Desktop. An wrapper PowerShell a
dhaskorr an wedhen **kowlwrys** (`git archive HEAD`) yn volum Docker genesik
hag a dhrehav ena. Bind mounts NTFS ny brovi an semantek restrensystem a's
teves edhom debootstrap hag a fyll pan vo ow tenna pakasow. Kowlwrewgh
chanjyow kyns resek drehevyans Windows; restrennow heb kowlwrys nyns yns i
synsys.

## Dalleth uskis

Dhyworth gwreydhenn an repodory:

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

An kynsa resek a dhrehav an imach toolchain, hag ena bootstrapya Debian hag
assembla an ISO. Gwaytyewgh 20–60 mynysen herwydh uskder an kesrosweyth ha'n
disk.

Ervyn:

```text
myrddinos-1.0-afallon-amd64.hybrid.iso
```

`live-build` a skrif an imach dhe wreydhenn an repodory. An ISO a syns:

- esedh desktop XFCE byw;
- an Debian Installer yn modh live-installer;
- fordh bout **UEFI hepken** (installyans BIOS/legacy yw removys yn tybyes);
- pakasow, merkya, papiryow fos ha settys an kynsa bout MyrddinOS;
- an toulow LUKS2/LVM/UKI/Secure Boot devnydhys gans folen dhiogeledh an
  dynnargh.

## Medrasow

| Arghadow | Gwrians |
| --- | --- |
| `.\build\build.ps1 config` / `make config` | Genna konfigurasyon live-build yn unnik |
| `.\build\build.ps1 build` / `make build` | Konfigurya ha drehevel an ISO |
| `.\build\build.ps1 shell` / `make shell` | Krenk drehevel Debian 13 ynterweythresek |
| `.\build\build.ps1 clean` / `make clean` | Removya studh live-build hag imajys gennys |
| `make verify` | Hwithransow repodory, restren tekst, XML, JSON ha metadata papir fos |
| `make test` | Prevyansow CLI desedhans ha papir fos |
| `make sheets` | Folennow kestav QA papir fos dhyworth ombrofysi trevasys |
| `make wallpapers` | Dasiskarga an pakkas papir fos dewisys ha'n atrybyshyon |

`make` a wovyn krenk POSIX. War Windows, devnydhyewgh an wrapper PowerShell po
resek an Makefile yn WSL. An wrapper PowerShell yw an fordh Windows gynsa.

## Pyth a wul an wrapper

1. Drehevel `build/Dockerfile` avel `myrddinos/build:13` dhyworth
   `debian:13-slim`.
2. War Windows, glanhe an volum Docker `myrddinos-build-13` ha tenna
   `git archive HEAD` ynno; war Linux, bind-mount an wedhen oberi.
3. Keworra `CAP_SYS_ADMIN` rag gwriansow chroot live-build.
4. Eghekuta `./auto/build` (po an gwrians govynys).
5. Wosa drehevyans Windows sewen, kopia an ISO ha'n checksum dhe wreydhenn an
   repodory arta.

Mar ny yll agas jynn gul mounts live-build gans `SYS_ADMIN`, devnydhyewgh:

```powershell
$env:MYRDDINOS_PRIVILEGED = "1"
.\build\build.ps1 build
```

```sh
MYRDDINOS_PRIVILEGED=1 ./build/build.sh build
```

`--privileged` yw fallback, a-der an defowt. Gwell yw ewnhe konfigurasyon
galladewder an jynn kontayner.

## Desedhans drehevel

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

Nyns yw studh live-build gennys (`config/binary`, `config/chroot`,
`config/bootstrap`, `config/rootfs`) na artefaktys ISO holys gans git. Na
wrewgh kowlwul media installya y'n repodory; dyllo dylansow a-leth.

## Kyns dyllo drehevyans

Drehevyans ISO sewen nyns yw dylans. Resewgh hwithransow an repodory ha
prevyansow an desktop, hag ena valsya an imach war gedhwel gwir hag
artysyel. An folen process dylans a rol an yetys a dal bos passys, y'n unn
rann matriks an installyans, artefaktys sineys, SBOM ha provenyans.
