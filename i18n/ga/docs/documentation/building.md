# An íomhá a thógáil

<p class="mrd-kicker">Sreabhadh oibre tógála in-atáirgthe</p>

Tógtar MyrddinOS le `live-build` Debian taobh istigh de choimeádán Debian 13
atá ceaptha. Ná tóg an ISO go díreach ar Windows; is é an coimeádán an slabhra
uirlisí le tacaíocht agus coinníonn sé an toradh neamhspleách ar dháileadh an
óstaigh.

## Réamhriachtanais

- Docker Desktop (ag rith) nó Podman le hinneall coimeádán Linux.
- Git.
- Tuairim is **25 GB de spás diosca saor** do thógáil ghlan, chomh maith leis
  an stór agus na páipéir balla.
- Moltar 8 GB RAM agus 4 LAP.
- Rochtain líonra chuig `deb.debian.org` agus `security.debian.org`.

Ar Windows, cumasaigh inneall WSL 2 Docker Desktop. Onnmhairíonn an timfhilleadh
PowerShell an crann **tiomnaithe** (`git archive HEAD`) isteach i dtoirt
dhúchasach Docker agus tógann sé ansin. Ní sholáthraíonn feistiú bind NTFS an
tséimeantaic chóras comhad a theastaíonn ó debootstrap agus teipeann siad agus
pacáistí á n-eastóscadh. Tiomnaigh athruithe sula rithfidh tú tógáil Windows; ní
chuimsítear comhaid neamhthiomnaithe.

## Tús tapa

Ó fhréamh an stóir:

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

Tógann an chéad rith íomhá an tslabhra uirlisí, ansin déanann sé bootstrap ar
Debian agus cóimeálann sé an ISO. Bí ag súil le 20–60 nóiméad ag brath ar luas
an líonra agus an diosca.

Aschur:

```text
myrddinos-1.0-afallon-amd64.hybrid.iso
```

Scríobhann `live-build` an íomhá chuig fréamh an stóir. Cuimsíonn an ISO:

- seisiún deisce XFCE beo;
- Suiteálaí Debian i mód live-installer;
- cosán tosaithe **UEFI amháin** (baintear suiteáil BIOS/oidhreachta d'aon
  ghnó);
- pacáistí, brandáil, páipéir balla agus réamhshocruithe céad-tosaithe
  MyrddinOS;
- na huirlisí LUKS2/LVM/UKI/Secure Boot a úsáideann leathanach slándála an
  fheidhmchláir fáilte.

## Spriocanna

| Ordú | Gníomh |
| --- | --- |
| `.\build\build.ps1 config` / `make config` | Gin cumraíocht live-build amháin |
| `.\build\build.ps1 build` / `make build` | Cumraigh agus tóg an ISO |
| `.\build\build.ps1 shell` / `make shell` | Blaosc tógála Debian 13 idirghníomhach |
| `.\build\build.ps1 clean` / `make clean` | Bain staid live-build agus íomhánna ginte |
| `make verify` | Seiceálacha stóir, comhad téacs, XML, JSON agus meiteashonraí páipéar balla |
| `make test` | Tástálacha CLI leagan amach agus páipéar balla |
| `make sheets` | Bileoga teagmhála QA páipéar balla ó iarrthóirí a bailíodh |
| `make wallpapers` | Athíoslódáil an pacáiste páipéar balla roghnaithe agus an chreidiúint |

Teastaíonn blaosc POSIX ó `make`. Ar Windows, úsáid an timfhilleadh PowerShell
nó rith an Makefile in WSL. Is é an timfhilleadh PowerShell an príomhchosán ar
Windows.

## Cad a dhéanann an timfhilleadh

1. Tógann sé `build/Dockerfile` mar `myrddinos/build:13` ó `debian:13-slim`.
2. Ar Windows, glanann sé toirt Docker `myrddinos-build-13` agus eastóscann sé
   `git archive HEAD` inti; ar Linux feistíonn sé an crann oibre le bind.
3. Cuireann sé `CAP_SYS_ADMIN` leis le haghaidh oibríochtaí chroot live-build.
4. Forghníomhaíonn sé `./auto/build` (nó an gníomh iarrtha).
5. Tar éis tógála Windows rathúil, cóipeálann sé an ISO agus an tsuim sheiceála
   ar ais chuig fréamh an stóir.

Mura féidir le d'inneall feistithe live-build a dhéanamh le `SYS_ADMIN`, úsáid:

```powershell
$env:MYRDDINOS_PRIVILEGED = "1"
.\build\build.ps1 build
```

```sh
MYRDDINOS_PRIVILEGED=1 ./build/build.sh build
```

Is cúltaca é `--privileged`, ní hé an réamhshocrú. B'fhearr cumraíocht cumais
an innill coimeádáin a dheisiú.

## Leagan amach tógála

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

Déantar neamhaird git ar staid live-build ginte (`config/binary`,
`config/chroot`, `config/bootstrap`, `config/rootfs`) agus ar dhéantáin ISO. Ná
tiomnaigh meáin suiteála don stór; foilseofar scaoiltí ar leithligh.

## Sula bhfoilseoidh tú tógáil

Ní scaoileadh é tógáil ISO rathúil. Rith seiceálacha an stóir agus tástálacha an
deisce, ansin bailíochtaigh an íomhá ar chrua-earraí fíor agus fíorúla.
Liostaíonn leathanach an phróisis scaoilte na geataí nach mór a chomhlíonadh, lena
n-áirítear an mhaitrís suiteála, déantáin shínithe, SBOM agus bunús.
