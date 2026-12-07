# Sevel ar skeudenn

<p class="mrd-kicker">Labouradeg savadur adc'hanadus</p>

MyrddinOS a vez savet gant `live-build` Debian en ur c'honteiner Debian 13
spilhennet. Na savit ket an ISO war-eeun war Windows; ar c'honteiner eo ar
benvegoù skoret hag e vir an disoc'h dizalc'h diouzh dasparzh an ostiz.

## Goulennoù a-raok

- Docker Desktop (o redek) pe Podman gant ur c'heflusker konteiner Linux.
- Git.
- War-dro **25 GB eus egor bladenn dieub** evit ur savadur naet, mui an diell
  hag ar papelioù-moger.
- 8 GB RAM ha 4 CPU a ginnigomp.
- Haeziadur d'ar rouedad war-du `deb.debian.org` ha `security.debian.org`.

War Windows, enaouit backend WSL 2 Docker Desktop. Ar gwisker PowerShell a
ezporzh ar wezenn **enklozet** (`git archive HEAD`) en ur volum Docker genidik
hag a sav eno. Koublet NTFS n'int ket gouest da reiñ ar sevended reizhiad
restroù a zo ezhomm gant debootstrap ha c'hwitout a reont pa vez dizipaket ar
pakadoù. Enklokit ar c'hemmoù a-raok loc'hañ ur savadur Windows; ar restroù n'int
ket enklozet ne vezont ket enkorfet.

## Loc'hañ buan

Eus gwrizienn an diell:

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

An eilred kentañ a sav ar skeudenn venvegoù, neuze a ziazeza Debian hag a vod
an ISO. Gortozit 20–60 munutenn hervez herr ar rouedad hag ar bladenn.

Disoc'h:

```text
myrddinos-1.0-afallon-amd64.hybrid.iso
```

`live-build` a skriv ar skeudenn e gwrizienn an diell. An ISO a zo ennañ:

- un estez burev XFCE bev;
- Staler Debian en argerzh staler-vev;
- un hent loc'hañ **UEFI hepken** (an staliadur BIOS/hengounel a zo tennet
  a-ratozh);
- pakadoù, merkoù, papelioù-moger hag arventennoù loc'hañ kentañ MyrddinOS;
- benvegoù LUKS2/LVM/UKI/Secure Boot implijet gant pajenn surentez ar meziant
  degemer.

## Palioù

| Urzh | Ober |
| --- | --- |
| `.\build\build.ps1 config` / `make config` | Genel kefluniadur live-build hepken |
| `.\build\build.ps1 build` / `make build` | Kefluniañ ha sevel an ISO |
| `.\build\build.ps1 shell` / `make shell` | Bourkenn savadur Debian 13 etrewezhiat |
| `.\build\build.ps1 clean` / `make clean` | Tennañ stad live-build hag ar skeudennoù ganet |
| `make verify` | Gwirioù an diell, ar restroù testenn, XML, JSON ha metaroadennoù ar papelioù-moger |
| `make test` | Amprouadurioù CLI an tresoù hag ar papelioù-moger |
| `make sheets` | Folennoù-darempred QA papelioù-moger diwar danvezioù dastumet |
| `make wallpapers` | Adpellgargañ ar pakad papelioù-moger dibabet hag ar menegoù orin |

`make` a c'houlenn ur vourkenn POSIX. War Windows, implijit ar gwisker
PowerShell pe redit ar Makefile e WSL. Ar gwisker PowerShell eo an hent pennañ
war Windows.

## Petra a ra ar gwisker

1. Sevel a ra `build/Dockerfile` evel `myrddinos/build:13` eus
   `debian:13-slim`.
2. War Windows, e skarzhañ a ra ar volum Docker `myrddinos-build-13` hag e
   ezporzh `git archive HEAD` ennañ; war Linux e koubl an wezenn labour.
3. Ouzhpennañ a ra `CAP_SYS_ADMIN` evit oberiadurioù chroot live-build.
4. Seveniñ a ra `./auto/build` (pe an ober goulennet).
5. Goude ur savadur Windows deuet mat, e eil an ISO hag ar sammad en-dro e
   gwrizienn an diell.

Mar ne c'hell ket ho keflusker seveniñ koubladennoù live-build gant
`SYS_ADMIN`, implijit:

```powershell
$env:MYRDDINOS_PRIVILEGED = "1"
.\build\build.ps1 build
```

```sh
MYRDDINOS_PRIVILEGED=1 ./build/build.sh build
```

`--privileged` a zo un adeil, n'eo ket an hini dre ziouer. Gwelloc'h eo ratreañ
kefluniadur barregezhioù ar c'heflusker konteiner.

## Framm ar savadur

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

Stad live-build ganet (`config/binary`, `config/chroot`, `config/bootstrap`,
`config/rootfs`) hag artefaktoù ISO a zo lezet a-gostez gant git. Na enklokit
ket media staliañ en diell; embannit an embannadurioù a-ziforc'h.

## A-raok embann ur savadur

Ur savadur ISO deuet mat n'eo ket un embannadur. Redit gwirioù an diell hag
amprouadurioù ar burev, neuze gwiriit ar skeudenn war bereziant gwirion ha
galloudel. Ar bajenn argerzh an embannadur a roll an treuzoù a ranker tremen, en
o zouez matris ar staliadur, an artefaktoù sinet, an SBOM hag ar provadur.
