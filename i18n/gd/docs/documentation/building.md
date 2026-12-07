# A' togail an ìomhaigh

<p class="mrd-kicker">Sruth-obrach togail ath-aithriseach</p>

Tha MyrddinOS air a thogail le `live-build` Debian am broinn soitheach Debian 13
air a phinnadh. Na tog an ISO gu dìreach air Windows; 's e an soitheach an
t-sreath-innealan le taic agus cumaidh e an toradh neo-eisimeileach bho
chuairteachadh an òstair.

## Riatanasan

- Docker Desktop (a' ruith) no Podman le einnsean soithich Linux.
- Git.
- Mu **25 GB de rùm diosga saor** airson togail ghlan, a bharrachd air an stòr
  agus na pàipearan-balla.
- 8 GB de RAM agus 4 CPU air am moladh.
- Cothrom air an lìonra gu `deb.debian.org` agus `security.debian.org`.

Air Windows, cuir backend WSL 2 Docker Desktop an comas. Bidh an còmhdach
PowerShell a' cur a-mach a' chraoibh **gheallta** (`git archive HEAD`) gu leabhar
Docker dùthchasach agus a' togail an sin. Chan eil bind mount NTFS a' toirt
seachad na brìgh siostaim-fhaidhle a dh'fheumas debootstrap agus fàillichidh
iad nuair a thathar a' toirt a-mach pacaidean. Geallaich atharrachaidhean mus
ruith thu togail Windows; chan eil faidhlichean nach deach a ghealltainn air an
gabhail a-steach.

## Tòiseachadh luath

Bhon fhreumh an stòir:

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

Bidh a' chiad ruith a' togail ìomhaigh na sreath-innealan, an uairsin a'
bootstrapadh Debian agus a' co-chur an ISO. Dùil ri 20–60 mionaid a rèir luaths
an lìonra agus an diosga.

Toradh:

```text
myrddinos-1.0-afallon-amd64.hybrid.iso
```

Bidh `live-build` a' sgrìobhadh na h-ìomhaigh gu freumh an stòir. Tha na leanas
anns an ISO:

- seisean deasg XFCE beò;
- an Debian Installer ann am modh live-installer;
- slighe tòiseachaidh **UEFI-a-mhàin** (tha stàladh BIOS/dìleab air a thoirt
  air falbh a dh'aona ghnothaich);
- pacaidean MyrddinOS, suaicheantas, pàipearan-balla agus bunaitean a' chiad
  tòiseachaidh;
- na h-innealan LUKS2/LVM/UKI/Secure Boot a chleachdas duilleag tèarainteachd na
  fàilte.

## Targaidean

| Àithne | Gnìomh |
| --- | --- |
| `.\build\build.ps1 config` / `make config` | Gin rèiteachadh live-build a-mhàin |
| `.\build\build.ps1 build` / `make build` | Rèitich agus tog an ISO |
| `.\build\build.ps1 shell` / `make shell` | Slige togail eadar-ghnìomhach Debian 13 |
| `.\build\build.ps1 clean` / `make clean` | Thoir air falbh staid live-build agus ìomhaighean a chaidh a ghineadh |
| `make verify` | Sgrùdaidhean stòir, faidhlichean teacsa, XML, JSON agus meata-dàta phàipearan-balla |
| `make test` | Deuchainnean CLI dealbhaidh agus pàipearan-balla |
| `make sheets` | Duilleagan-conaltraidh QA phàipearan-balla bho thagraichean a chaidh a bhuain |
| `make wallpapers` | Ath-luchdaich a-nuas am paca pàipearan-balla a chaidh a thaghadh agus na buill-aithne |

Feumaidh `make` slige POSIX. Air Windows, cleachd an còmhdach PowerShell no
ruith am Makefile ann an WSL. 'S e an còmhdach PowerShell am prìomh shlighe air
Windows.

## Dè a nì an còmhdach

1. Togaidh e `build/Dockerfile` mar `myrddinos/build:13` bho `debian:13-slim`.
2. Air Windows, glanaidh e leabhar Docker `myrddinos-build-13` agus bheir e
   a-mach `git archive HEAD` ann; air Linux, bidh e a' dèanamh bind mount den
   chraoibh-obrach.
3. Cuiridh e `CAP_SYS_ADMIN` ris airson obrachaidhean chroot live-build.
4. Ruithidh e `./auto/build` (no an gnìomh a chaidh iarraidh).
5. Às dèidh togail Windows soirbheachail, bheir e lethbhreac den ISO agus den
   checksum air ais gu freumh an stòir.

Mur urrainn don einnsean agad a bhith a' dèanamh mountaichean live-build le
`SYS_ADMIN`, cleachd:

```powershell
$env:MYRDDINOS_PRIVILEGED = "1"
.\build\build.ps1 build
```

```sh
MYRDDINOS_PRIVILEGED=1 ./build/build.sh build
```

'S e `--privileged` cùl-taic, chan e am bun-roghainn. 'S fheàrr rèiteachadh
comasachd an einnsein soithich a chàradh.

## Dealbhadh an togail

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

Tha staid live-build a chaidh a ghineadh (`config/binary`, `config/chroot`,
`config/bootstrap`, `config/rootfs`) agus toraidhean an ISO air an leigeil
seachad le git. Na geallaich meadhan stàlaidh don stòr; foillsich sgaoilidhean
air leth.

## Mus foillsich thu togail

Chan e sgaoileadh a th' ann an togail ISO soirbheachail. Ruith sgrùdaidhean an
stòir agus deuchainnean an deasg, agus an uairsin dearbhaich an ìomhaigh air
bathar-cruaidh fìor agus brìgheil. Tha duilleag a' phròiseis sgaoileidh a'
liostadh nan geataichean a dh'fheumas a dhol seachad, a' gabhail a-steach a'
mhaitris stàlaidh, toraidhean soidhnichte, SBOM agus tùsachd.
