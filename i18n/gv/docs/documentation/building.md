# Troggal y jalloo

<p class="mrd-kicker">Immeeaght troggal aachoobragh</p>

Ta MyrddinOS er ny hroggal lesh `live-build` Debian çheu sthie jeh container Debian
13 pinnit. Ny trogg y ISO dy jeeragh er Windows; she'n container y toolchain lesh
cooney as t'eh freayll y result neuchrogheydagh jeh distribution y host.

## Aghinyn roie

- Docker Desktop (roie) ny Podman lesh engine container Linux.
- Git.
- Mysh **25 GB dy reamys disk seyr** son troggal glen, as y stoyr as ny pabyryn
  boalley.
- 8 GB RAM as 4 CPU er ny hoilshaghey.
- Rolagh moggyl gys `deb.debian.org` as `security.debian.org`.

Er Windows, cur backend WSL 2 Docker Desktop ayns bree. Ta wrapper PowerShell
exportail y villey **committed** (`git archive HEAD`) gys volume Docker
dooghyssagh as troggal ayns shen. Cha nel bind mounts NTFS cur semantics filesystem
ta debootstrap geearree as t'ad failleil choud's t'ad cur pacqueydyn magh. Commit
caghlaaghyn roish my roie oo troggal Windows; cha nel coadanyn gyn commit er nyn
goaill stiagh.

## Toshiaght tappee

Veih bun y stoyr:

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

Ta'n chied roie troggal jalloo y toolchain, eisht bootstrap Debian as çhaglym yn
ISO. Bee 20–60 minnid ayd, rere bieauid y moggyl as y disk.

Magh:

```text
myrddinos-1.0-afallon-amd64.hybrid.iso
```

Ta `live-build` screeu yn jalloo gys bun y stoyr. Ta'n ISO goaill stiagh:

- session desktop XFCE bio;
- Soiaghder Debian ayns modus live-installer;
- raad goll er bun **UEFI ny lomarcan** (ta soiaghey BIOS/legacy er ny scughey dy
  chiarail);
- pacqueydyn MyrddinOS, brandalys, pabyryn boalley as reighyn cadjin y chied gholl
  er bun;
- tooling LUKS2/LVM/UKI/Secure Boot ta ymmydit liorish duillag shickyrys y failt.

## Targetyn

| Sarey | Obbyr |
| --- | --- |
| `.\build\build.ps1 config` / `make config` | Croo reaghys live-build ny lomarcan |
| `.\build\build.ps1 build` / `make build` | Reagh as trogg y ISO |
| `.\build\build.ps1 shell` / `make shell` | Shell troggal Debian 13 eddyr-vooagh |
| `.\build\build.ps1 clean` / `make clean` | Scugh staid live-build as jallooyn crooit |
| `make verify` | Checkyn stoyr, coadan teks, XML, JSON as metadata pabyryn boalley |
| `make test` | Testyn CLI cummey as pabyryn boalley |
| `make sheets` | Contact sheets QA pabyryn boalley veih candidates er ny haglym |
| `make wallpapers` | Aalaad neose y pack pabyryn boalley er ny reih as enney |

Ta `make` geearree shell POSIX. Er Windows, ymmyd y wrapper PowerShell ny roie y
Makefile ayns WSL. She'n wrapper PowerShell y raad primaragh Windows.

## Cre ta'n wrapper jannoo

1. Troggal `build/Dockerfile` myr `myrddinos/build:13` veih `debian:13-slim`.
2. Er Windows, glen volume Docker `myrddinos-build-13` as cur `git archive HEAD`
   stiagh ayn; er Linux t'eh bind-mount y villey obbree.
3. Cur `CAP_SYS_ADMIN` rish son obbragheyn chroot live-build.
4. Roie `./auto/build` (ny yn obbyr er ny yeearree).
5. Lurg troggal Windows rahoil, coipail yn ISO as y checksum gys bun y stoyr.

My nagh vod dty engine mounts live-build y yannoo lesh `SYS_ADMIN`, ymmyd:

```powershell
$env:MYRDDINOS_PRIVILEGED = "1"
.\build\build.ps1 build
```

```sh
MYRDDINOS_PRIVILEGED=1 ./build/build.sh build
```

She fallback eh `--privileged`, cha nel eh yn reih cadjin. S'mie lhiat reaghys
cagleeaght engine y container y lhiassaghey.

## Cummey troggal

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

Ta staid live-build crooit (`config/binary`, `config/chroot`, `config/bootstrap`,
`config/rootfs`) as artefactyn ISO ta git lhiggey harrish. Ny commit media
soiaghey gys y stoyr; soilshaghey feaysleyn er lheh.

## Roish my hoilshaghey oo troggal

Cha nel troggal ISO rahoil ny feaysley. Roie checkyn y stoyr as testyn y desktop,
eisht shickyree yn jalloo er yiarnrey firrinagh as virtual. Ta duillag y proses
feaysley rolley ny giatyn lhisagh ve harrish, goaill stiagh y matrix soiaghey,
artefactyn screeuit, SBOM as provenance.
