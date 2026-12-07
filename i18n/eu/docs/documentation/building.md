# Irudia eraikitzea

<p class="mrd-kicker">Eraikuntza-fluxu errepikagarria</p>

MyrddinOS Debian `live-build` erabiliz eraikitzen da Debian 13 edukiontzi finkatu
baten barruan. Ez eraiki ISOa zuzenean Windowsen; edukiontzia da onartutako
tresna-katea eta emaitza ostalariaren banaketarekiko independentea mantentzen du.

## Aurrebaldintzak

- Docker Desktop (martxan) edo Podman Linux edukiontzi-motorrarekin.
- Git.
- **25 GB leku libre inguru** diskoan eraikuntza garbi bat egiteko, gehi biltegia
  eta horma-paperak.
- 8 GB RAM eta 4 CPU gomendatzen dira.
- Sare-sarbidea `deb.debian.org` eta `security.debian.org` helbideetara.

Windowsen, gaitu Docker Desktop-en WSL 2 backend-a. PowerShell wrapper-ak
**commit egindako** zuhaitza (`git archive HEAD`) Docker bolumen natibo batera
esportatzen du eta han eraikitzen du. NTFS bind mount-ek ez dituzte debootstrap-ek
behar dituen fitxategi-sistema-semantikak ematen eta huts egiten dute paketeak
ateratzean. Egin commit aldaketak Windows-eraikuntza bat exekutatu aurretik;
commit egiteke dauden fitxategiak ez dira sartzen.

## Hasiera azkarra

Biltegiaren erroan:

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

Lehen exekuzioak tresna-katearen irudia eraikitzen du, gero Debian bootstrap egiten
du eta ISOa muntatzen du. Espero 20–60 minutu, sarearen eta diskoaren abiaduraren
arabera.

Irteera:

```text
myrddinos-1.0-afallon-amd64.hybrid.iso
```

`live-build`-ek irudia biltegiaren erroan idazten du. ISOak hau dauka:

- XFCE mahaigaineko saio bizia;
- Debian Installer live-installer moduan;
- **UEFI soilik** abio-bidea (BIOS/legacy instalazioa nahita kenduta);
- MyrddinOS paketeak, marka, horma-paperak eta lehen abioako balio lehenetsiak;
- ongietorriaren segurtasun-orriak erabiltzen duen LUKS2/LVM/UKI/Secure Boot
  tresna-katea.

## Helburuak

| Komandoa | Ekintza |
| --- | --- |
| `.\build\build.ps1 config` / `make config` | Sortu live-build konfigurazioa soilik |
| `.\build\build.ps1 build` / `make build` | Konfiguratu eta eraiki ISOa |
| `.\build\build.ps1 shell` / `make shell` | Debian 13 eraikuntza-shell interaktiboa |
| `.\build\build.ps1 clean` / `make clean` | Kendu live-build egoera eta sortutako irudiak |
| `make verify` | Biltegiaren, testu-fitxategien, XML, JSON eta horma-paper metadatuen egiaztapenak |
| `make test` | Diseinuaren eta horma-paperaren CLI probak |
| `make sheets` | Horma-paperen QA kontaktu-orriak bildu diren hautagaiekin |
| `make wallpapers` | Deskargatu berriro hautatutako horma-paper paketea eta egiletza-adierazpena |

`make`-k POSIX shell bat behar du. Windowsen, erabili PowerShell wrapper-a edo
exekutatu Makefile-a WSLn. PowerShell wrapper-a da Windowsen bide nagusia.

## Zer egiten duen wrapper-ak

1. `build/Dockerfile` `myrddinos/build:13` gisa eraikitzen du, `debian:13-slim`-etik.
2. Windowsen, `myrddinos-build-13` Docker bolumena garbitzen du eta
   `git archive HEAD` bertara ateratzen du; Linuxen, lan-zuhaitza bind-mount egiten
   du.
3. `CAP_SYS_ADMIN` gehitzen du live-build-en chroot eragiketetarako.
4. `./auto/build` exekutatzen du (edo eskatutako ekintza).
5. Windowsen egindako eraikuntza arrakastatsu baten ondoren, ISOa eta
   kontrol-batuketa biltegiaren errora kopiatzen ditu.

Zure motorrak ezin baditu live-build-en mount-ak `SYS_ADMIN`-ekin egin, erabili:

```powershell
$env:MYRDDINOS_PRIVILEGED = "1"
.\build\build.ps1 build
```

```sh
MYRDDINOS_PRIVILEGED=1 ./build/build.sh build
```

`--privileged` ordezko bat da, ez lehenetsia. Hobe konpondu edukiontzi-motorraren
gaitasun-konfigurazioa.

## Eraikuntza-egitura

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

Sortutako live-build egoera (`config/binary`, `config/chroot`, `config/bootstrap`,
`config/rootfs`) eta ISO artefaktuak git-ek baztertuta daude. Ez egin commit
instalazio-euskarria biltegira; argitaratu argitalpenak bereiz.

## Eraikuntza bat argitaratu aurretik

ISO eraikuntza arrakastatsu bat ez da argitalpen bat. Exekutatu biltegiaren
egiaztapenak eta mahaigaineko probak, eta gero baliozkotu irudia hardware
errealean eta birtualean. Argitalpen-prozesuaren orriak gainditu behar diren
atariak zerrendatzen ditu, instalazio-matrizea, sinatutako artefaktuak, SBOMa eta
jatorria barne.
