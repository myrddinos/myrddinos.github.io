# Kregiñ gant an traoù

<p class="mrd-kicker">Eus ar pellgargañ d'al loc'hañ kentañ</p>

Ar bajenn-mañ a zispleg an hent staliañ a c'hortozomp evit MyrddinOS 1.0. An
ISO a zo c'hoazh e gwiriekaat diwezhañ, setu n'eo ket oberiant ar pellgargañ
e-unan c'hoazh; an tachoù amañ-dindan a zeskriv petra a c'hoarvezo pa vo.

!!! warning "Kent-embann"

    Na stalit ket MyrddinOS 1.0 war ur mekanik produ c'hoazh. An hent staliañ
    dre ziouer a zo UEFI hepken hag a sifr ar bladenn. Grit ur savete eus ho
    roadennoù da gentañ.

## A-raok kregiñ

- Ur c'homputer **amd64** 64 bit gant firmware **UEFI**. An staliadur
  BIOS/hengounel n'eo ket skoret.
- Ur vazh-USB a **4 GB** da nebeutañ; 8 GB pe vuioc'h a zo erbedet.
- Ur savete eus kement tra a zo war ar bladenn pal. An staliadur a rann ar
  bladenn en-dro.
- Haeziadur d'ar rouedad goude ar staliadur evit hizivadurioù surentez ha
  meziantoù ouzhpenn.

## 1. Gwiriekaat ar skeudenn

Pellgargit an ISO hag he restr `.sha256` eus al lec'hioù ofisiel meneget war
[ar bajenn pellgargañ](../download.md). Gwiriit ar sammad a-raok skrivañ netra
war USB.

=== "Linux ha macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    War macOS e c'hellit implijout `shasum -a 256` e-lec'h.

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

Keñveriit an disoc'h gant ar sammad gwiriekaat embannet war ar bajenn
pellgargañ.

## 2. Skrivañ ar skeudenn war USB

Implijit ur benveg a skriv an ISO en argerzh kriz/DD. War Windows, Rufus en
argerzh DD pe Ventoy a zo mat. War Linux pe macOS, implijit `dd` ha gwiriit div
wech an ardivink pal da gentañ.

!!! danger "An ardivink fall a vo diverket"

    Gwiriañ eo ar vazh-USB an ardivink pal, n'eo ket ur bladenn diabarzh.
    Tennit an trevioù dilamadus all mar n'oc'h ket sur.

## 3. Loc'hañ ar skeudenn

An ISO a zo ur skeudenn vev kenngeset. Lañser GRUB a ginnig:

- **Staliañ MyrddinOS** — Staler Debian en argerzh staler-vev. Setu an enmont
  dre ziouer.
- **Amprouiñ MyrddinOS** — ar burev XFCE bev, talvoudus evit amprouiñ ar
  pereziant hag evit adreizhañ.

Secure Boot a zo skoret dre ur chadenn sinet systemd-boot + UKI gant
enskrivadur MOK. Ar c'hentañ kefluniadur Secure Boot a c'hell goulenn un
adloc'hañ manuel e Merour MOK; ar meziant degemer a zispleg an argerzh goude ar
staliadur.

## 4. Staliañ

An hent staler skoret eo:

1. **UEFI hepken GPT** evel framm ar bladenn, gant ur rannadur reizhiad EFI a
   1 GiB.
2. Ur **strollad volum LVM sifret gant LUKS2** ennañ gwrizienn ha swap.
3. Ur frazezenn bladenn dibabet ganeoc'h. N'eus ger-tremen dre ziouer pe sekred
   loc'hañ ebet enskrivet er skeudenn.
4. Un anv ostiz ganet en ur furmad sur `anv-gwan-anv-kadarn`, raklenvet hag a
   c'heller kemmañ.
5. Ar c'hentañ kont implijer, gant `sudo` hegerz evel boas war ur burev Debian.

Ar vatris glok staliañ/adeloc'hañ/pereziant a zo c'hoazh o vezañ gwiriekaet
evit 1.0. Mar c'hwit ur staliadur, mirit renabl ar staler ha sammad resis ar
skeudenn.

## 5. Al loc'hañ kentañ

Ar meziant Degemer MyrddinOS a red d'ar c'hentañ kevreadur. Goulenn a ra:

- ar yezh kentañ hag an eil yezh,
- al lec'h-orin,
- tres ar c'hlavier,
- neuz ha tres ar burev,
- rannvroioù an adaozer evit ar papelioù-moger hag an notennoù sevenadurel.

An neuzioù burev a zo, en urzh: **MyrddinOS** (gwer ha kouevr, an hini dre
ziouer), **Bilberry Developer**, **Windows 10 Blue** ha **macOS (McOS)**. An
dibaboù Windows ha macOS a dro ivez ar banell d'an tres barrenn-ostilhoù pe
dok a glot.

Ar bajenn **Surolded hag adreizhañ** eo al lec'h ma'z enskrivit barregezhioù
surentez an ardivink:

- sieladur TPM 2.0 ouzh ar chadenn loc'hañ sinet (PCR 0+7+11),
- ur c'helc'h adreizhañ a dalvez ur wech ha rankit mirout en un doare sur,
- faktorioù kevreañ FIDO2 pe TOTP diret evit LightDM hag ar c'hlouer skramm
  XFCE.

Mard enskrivit ur c'helc'h FIDO2 e LUKS2, e teu da vezañ ret da bep loc'hañ.
Mirit ar c'helc'h adreizhañ en ul lec'h disrann diouzh an ardivink.

## 6. En em gavout en-dro

Tres ar banell a c'hell bezañ cheñchet d'ar c'houlz ma fell deoc'h:

```sh
myrddinos-layout list
myrddinos-layout apply windows
myrddinos-layout apply macos
myrddinos-layout current
```

Treiñ ar papelioù-moger a heuilh ho rannvro dibabet dre ziouer. Evit he
cheñch:

```sh
myrddinos-wallpaper region wales
myrddinos-wallpaper regions wales,scotland
myrddinos-wallpaper all
```

Katalog Meziantoù MyrddinOS a zo er lañser. Lenn a ra ur roll pakadoù
a-ratozh, diskouez a ra siloù aotreoù ha munudoù ar pakadoù, lakaat a ra ar
staliadurioù en o roudenn, ha derc'hel a ra ar berradur hag an disoc'h apt/dpkg
nevez e-barzh. Ar rann **Surolded ha Buhez prevez** a ginnig Proton VPN, Proton
Pass hag un erlec'hier ClamAV/rkhunter da Malwarebytes.

## Antretien pemdeziek

- Hizivadurioù surentez Debian a vez lakaet gant `unattended-upgrades`.
- An adloc'hañ emgefre a zo diweredekaet; c'hwi a zibab pegoulz adloc'hañ.
- `needrestart` a ro ar servijoù o deus ezhomm bezañ adloc'het goude
  hizivadurioù.
- Telemetriezh Firefox, ar studioù, an endalc'h paeroniet hag ar gwellaennoù IA
  a zo diweredekaet dre bolitikerezh. Global Privacy Control ha Do Not Track a
  zo enaouet.
- N'eus ket a wazour telemetriezh MyrddinOS, a c'houlenn kont pe a zalc'h war
  ar c'houmoul.

## Ma'z a un dra fall

An estez bev eo an hent adreizhañ: loc'hit ar vazh-USB, dibabit **Amprouiñ
MyrddinOS**, hag implijit ar burev bev evit ensellet pe ratreañ ar reizhiad
staliet. Mirit renabl ar staler ha sammad ar skeudenn gant forzh pe rentañ-kont
beug.

An danevelloù surentez a dle heuilh ar bolitikerezh war ar bajenn [Surolded ha
buhez prevez](security.md). Na lakaat ket anvadurioù, roadennoù pratikoù pe
roadennoù personel tredeog en ur rentañ-kont kentañ.
