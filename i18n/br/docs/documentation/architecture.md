# Arkitektouriezh

<p class="mrd-kicker">Arkitektouriezh ar produ hag ar savadur</p>

MyrddinOS a zo **ur savenn brodu diwar Debian**, n'eo ket ur skourr Debian. An
arkitektouriezh a vir a-ratozh ekosistam pakadoù an dour-red, an argerzh
surentez hag an ABI, en ur vezañ perc'henn war ar merk, an arventennoù dre
ziouer, profil ar staler, an ervaotadur burev hag ar rivlin embann.

## Identelezh ar produ

| Elfenn | Talvoud |
| --- | --- |
| Anv | MyrddinOS |
| Embannadur | 1.0 |
| Anv-kod | Afallon |
| Diazez | Debian 13 "trixie" |
| Burev | XFCE 4.20 |
| Init | systemd |
| Arkitektouriezh pennañ | amd64 |
| Arkitektouriezh raktreset | arm64 |
| Anv ISO | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Skritell volum ISO | `MYRDDINOS_1_0_AFALLON` |

`Myrddin` eo anv kembraek Merlin. `Myrddin Wyllt` a dalvez "Merlin an Hini
Gouez"; setu ar riez a enor an anv. Ar produ a zo ur burev troet war-zu ar
Rouantelezh-Unanet, kenglotus gant Debian, gant ur saviad surentez kreñv dre
ziouer hag ur c'hemm bihan a-ratozh.

## Reolennoù an tres

1. **Derc'hel an diazez en dour-red.** Ar c'hernelezh, glibc hag ar merour
   pakadoù a zo re Debian. MyrddinOS a cheñch gwiskad ar produ: merkoù,
   arventennoù dre ziouer, profiloù staler, enaouadur ar firmware, politikerezh
   surentez ha produioù an embregerezh.
2. **Un diazez, meur a brodu.** An hevelep gwezenn sevel a zo aozet evit ar
   burev, an diorren hag ar servijer. Ar burev eo pal oberiant 1.0; ar profiloù
   all a zo danvez teuliaouet.
3. **Arventennoù sur, goulennoù onest.** Implij Debian stabil, ur strollad
   pakadoù resis, hizivadurioù surentez emgefre, staliadurioù sifret hag
   adreizhañ amprouet. Na c'houlennit ket FIPS, aotre NCSC pe klotegezh CIS.
4. **Tamm ebet a goumoul pe a delemetriezh ret.** N'eus kont ebet ret, ne vez
   dastumet telemetriezh ebet eus an embregerezh ha n'eus servij koumoul ebet
   ezhomm evit implijout ar burev. Telemetriezh ha studioù Firefox a zo
   diweredekaet dre bolitikerezh.
5. **Ar savadurioù a dle bezañ adc'hanadus.** Ar savadurioù a red en ur c'honteiner
   Debian 13 spilhennet. Dielloù sinet, un SBOM hag ar provadur a zo
   treuzoù evit un embannadur foran skoret, n'int ket goulennoù war an deiz
   hiziv.
6. **Ar burev a zo distroüs.** An daou dres a zo profiloù klok a-dreñv un
   etrefas pennañ-linenn, setu ne ranker ket adstaliañ evit treiñ.

## Rivlin ar savadur

```text
Git working tree
      |
      v
Debian 13 container (build/Dockerfile)
  live-build + debootstrap + xorriso + squashfs-tools
      |
      v
config/
  package-lists/         union of base + desktop + fuller + firmware + languages
  includes.chroot/       files copied into the live/installed root
  hooks/normal/          chroot hooks (identity, systemd, Plymouth, GRUB, caches)
  preseed/               Debian Installer profile
      |
      v
squashfs + Debian Installer + UEFI boot
      |
      v
myrddinos-1.0-afallon-amd64.hybrid.iso
```

An ostiz savadur n'eo ket ar produ. `build/build.sh` ha `build/build.ps1` a
dro-dro d'ar c'honteiner; `auto/config`, `auto/build` hag `auto/clean` eo
poentoù enmont live-build.

## Berniad ar burev

| Gwiskad | Dibab | Perak |
| --- | --- | --- |
| Merour skramm | LightDM + GTK greeter | Boas Debian/XFCE, skañv, a c'hell bezañ temet |
| Estrez | XFCE 4.20 | Skañv, anavezet, erbedet gant an danevell |
| Merour prenester | XFWM4 gant Arc-Dark | Kenaozañ, stagañ/teuliañ, tem klok |
| Panell | Panell XFCE, daou brofil | Doare Windows ha doare macOS, hep kreoñ skourret |
| Lañser | Whisker Menu | Klaskadus, anavezet, genidik eus XFCE |
| Diazez an tem | Arc-Dark + Papirus-Dark | Klok, paket e Debian, kenstag |
| Letreuzioù | Inter UI, JetBrains Mono, Noto fallback | Aes da lenn ha paket e Debian |
| Soniñ | PipeWire + WirePlumber | Berniad burev Debian a-vremañ |
| Rouedad | NetworkManager | Skoazell Wi-Fi, VPN hag arloadoù bihan ar burev |
| Mouladur | CUPS + system-config-printer | Goulenn pemdeziek |
| Hizivadurioù | unattended-upgrades (surentez) | Antretien surentez emgefre |

Daou brofil panell glok a zo e
`config/includes.chroot/usr/share/myrddinos/layouts/`:

- `windows` — barrenn-ostilhoù en traoñ, lañser Whisker, lañserioù buan, roll
  an trevioù.
- `macos` — barrenn stad en nec'h, pager an takadoù labour, dok en traoñ
  kreizet ha gweladus atav.

An hini staliet dre ziouer eo `windows`. `myrddinos-layout` a eil ar profil
dibabet e kefluniadur XFCE an implijer, a laka tres ar botonoù prenestr hag a
adloc'h ar banell. Ar meziant degemer Go/Fyne a zo un diell disrann hag a c'halv
an CLI-mañ.

## Profiloù

MyrddinOS a zo frammet en-dro d'un diazez boutin gant manifestoù disrann:

| Profil | Stad | Pal |
| --- | --- | --- |
| Burev | Oberiant evit 1.0 | Burev XFCE evit an implijer boas |
| Diorren | Danvez teuliaouet | IDE/binvegoù ha arventennoù diorren dre ziouer |
| Servijer | Danvez teuliaouet | Profil servij hep penn |

Skeudenn ar burev eo ar pal embann kentañ. Ar profiloù diorren ha servijer a
zo er wezenn sevel evit na ranker ket adarkitektouriñ an diazez pa zeuio da
vezañ oberiant.

## Reizhiad ar papelioù-moger

- 90 luc'hskeudenn, dek eus pep hini eus Bro-Saoz, Kembre, Bro-Skos,
  Norzhiwerzhon, Republik Iwerzhon, Kernev-Veur, Enez-Vanav, Breizh ha
  Bro-Vask, mui luc'hskeudennoù dibar evit ar gouelioù broadel.
- Miret int e renkadurioù rannvro e
  `/usr/share/backgrounds/myrddinos/<region>/`.
- JPEG 3840×2160, tennet eus ar c'hreiz eus orinoù Wikimedia Commons, gant
  menegoù orin hag ur manifist lennadus gant ur mekanik.
- `localiser-highlights` a zo perc'henn war ar papel-voger diskouezet. Dibab a
  ra skeudenn an deiz eus ur steuñv 366 devezh, he laka, neuze ouzhpenn
  deskrivadur al lec'h, arroudoù ha forzh pe notenn a-vremañ diwar-benn ur
  gouel broadel pe foran.
- Determinant eo an dibab: ur roll sonerezh mesket evit pep mekanik ha pep
  rannvro, renablet dre an deiziad lec'hel. An hevelep deiz a ro an hevelep
  skeudenn goude un adloc'hañ, ha ne vez ket disrenablet an treiñ gant un
  horell c'hwitet.

## Identelezh an embannadur ha harzoù ar skoazell

Handelv ar produ a zo dizalc'h diouzh handelv diazez Debian. An embannadurioù
poent (`1.0.1`, `1.0.2`) a c'holo media adsavet pe ratreoù staler. Un diazez
Debian nevez a zeu da vezañ un embannadur MyrddinOS bihan pe bras nevez gant un
hent hizivadur teuliaouet; an diazez ne vez ket biken dilec'hiet en un doare mut
dindan un handelv zo anezhañ.

Debian a bourchas ekosistam ar pakadoù hag an argerzh surentez. MyrddinOS a
bourchas gorre ar produ ha gwiriekaat an embannadur. Teuliadur Debian an dour-red
a chom an dave evit ar pakadoù hiniennel.
