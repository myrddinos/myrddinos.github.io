# Hasten

<p class="mrd-kicker">Deskargatik lehen abiora</p>

Orri honek MyrddinOS 1.0-ren espero den instalazio-bidea zeharkatzen du. ISOa
oraindik azken baliozkotze-fasean dago, beraz deskarga bera ez dago oraindik
aktibo; beheko urratsek prest dagoenean gertatuko dena deskribatzen dute.

!!! warning "Aurreargitalpena"

    Ez instalatu MyrddinOS 1.0 ekoizpen-makina batean oraindik. Instalazio-bide
    lehenetsia UEFI soilik da eta diskoa zifratzen du. Egin datuen segurtasun-kopia
    lehenik.

## Hasi aurretik

- **amd64** 64 biteko ordenagailua, **UEFI** firmwarearekin. BIOS/legacy
  instalazioa ez da onartzen.
- Gutxienez **4 GB**-ko USB memoria; 8 GB edo handiagoa gomendatzen da.
- Helburuko diskoko guztiaren segurtasun-kopia. Instalazioak diskoa
  birpartizionatzen du.
- Instalatu ondoren Interneterako sarbidea, segurtasun-eguneratzeetarako eta
  software gehigarrirako.

## 1. Egiaztatu irudia

Deskargatu ISOa eta haren `.sha256` fitxategia [Deskarga-orrian](../download.md)
zerrendatutako leku ofizialetatik. Egiaztatu kontrol-batuketa USBan ezer idatzi
aurretik.

=== "Linux eta macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    macOSen `shasum -a 256` erabil dezakezu horren ordez.

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

Konparatu emaitza deskarga-orrian argitaratutako kontrol-batuketarekin.

## 2. Idatzi irudia USBan

Erabili ISOa raw/DD moduan idazten duen tresna bat. Windowsen, Rufus DD moduan edo
Ventoy egokiak dira. Linux edo macOSen, erabili `dd` eta egiaztatu helburuko
gailua birritan lehenik.

!!! danger "Gailu okerra ezabatuko da"

    Egiaztatu helburua USB memoria dela, ez barne-disko bat. Deskonektatu beste
    unitate kengarriak zalantzan bazaude.

## 3. Abiarazi irudia

ISOa irudi bizi hibridoa da. GRUB menuak hauek eskaintzen ditu:

- **Instalatu MyrddinOS** — Debian Installer live-installer moduan. Hau da sarrera
  lehenetsia.
- **Probatu MyrddinOS** — XFCE mahaigain bizia, hardwarea probatzeko eta
  berreskuratzeko erabilgarria.

Secure Boot sinatutako systemd-boot + UKI katearen bidez onartzen da, MOK
erregistroarekin. Secure Boot-en lehen konfigurazioak MOK Manager-en berrabiarazte
manual bat behar dezake; ongietorri-aplikazioak prozesua azaltzen du instalatu
ondoren.

## 4. Instalatu

Onartutako instalatzaile-bidea hau da:

1. **UEFI soilik GPT** disko-diseinua, 1 GiB-ko EFI sistema-partizioarekin.
2. **LUKS2-rekin zifratutako LVM bolumen-talde** bat, root eta swap dituena.
3. Zuk aukeratutako disko-pasahitza. Ez dago pasahitz lehenetsirik edo bootstrap
   sekreturik irudian txertatuta.
4. `adjective-noun` forma seguruan sortutako ostalari-izena, aurrez beteta eta
   editagarria.
5. Lehen erabiltzaile-kontua, `sudo` eskuragarri duela Debian mahaigain batean
   ohikoa den bezala.

Instalazio/berrabiarazte/hardware matrize osoa oraindik baliozkotzen ari da
1.0-rako. Instalazioak huts egiten badu, gorde instalatzailearen erregistroak eta
irudiaren kontrol-batuketa zehatza.

## 5. Lehen abioa

MyrddinOS Welcome aplikazioa lehen saio-hasieran exekutatzen da. Honek
eskatzen ditu:

- hizkuntza nagusia eta bigarrena,
- bizilekua,
- teklatu-diseinua,
- mahaigainaren itxura eta diseinua,
- horma-paperetarako eta ohar kulturaletarako lokalizatzailearen eskualdeak.

Mahaigain-itxurak, ordenan: **MyrddinOS** (berdea eta kobrea, lehenetsia),
**Bilberry Developer**, **Windows 10 Blue** eta **macOS (McOS)**. Windows eta
macOS aukerek panela dagokion ataza-barra edo dock diseinura aldatzen dute,
halaber.

**Segurtasuna eta berreskuratzea** orria da makinaren segurtasun-ezaugarriak
erregistratzeko lekua:

- TPM 2.0 sinatutako abio-katearen aurka zigilatzea (PCR 0+7+11),
- behin erabiliko den berreskuratze-gako bat, seguru gorde behar duzuna,
- aukerako FIDO2 edo TOTP saio-hasierako faktoreak LightDM eta XFCE
  pantaila-blokeatzailearentzat.

FIDO2 gako bat LUKS2-n erregistratzen baduzu, abio bakoitzean beharrezkoa
bihurtzen da. Gorde berreskuratze-gakoa makinatik bereizitako leku batean.

## 6. Orientatu

Panelaren diseinua edozein unetan alda daiteke:

```sh
myrddinos-layout list
myrddinos-layout apply windows
myrddinos-layout apply macos
myrddinos-layout current
```

Horma-paperen txandakatzeak zuk hautatutako eskualdeari jarraitzen dio
lehenespenez. Aldatzeko:

```sh
myrddinos-wallpaper region wales
myrddinos-wallpaper regions wales,scotland
myrddinos-wallpaper all
```

**MyrddinOS App Catalogue** menuan dago. Pakete-zerrenda zaindu bat irakurtzen du,
lizentzia-iragazkiak eta paketeen xehetasunak erakusten ditu, instalazioak ilaran
jartzen ditu, eta laburpena eta azken apt/dpkg irteera bertan mantentzen ditu.
**Segurtasuna eta Pribatutasuna** atalak Proton VPN, Proton Pass eta
Malwarebytes-en alternatiba bat (ClamAV/rkhunter) barne hartzen ditu.

## Eguneroko mantentze-lana

- Debian segurtasun-eguneratzeak `unattended-upgrades`-ek aplikatzen ditu.
- Berrabiarazte automatikoak desgaituta daude; zuk aukeratzen duzu noiz
  berrabiarazi.
- `needrestart`-ek eguneratzeen ondoren berrabiarazi behar diren zerbitzuak
  jakinarazten ditu.
- Firefoxen telemetria, ikerketak, babesle bidezko edukia eta AI hobekuntzak
  politikaz desgaituta daude. Global Privacy Control eta Do Not Track gaituta
  daude.
- Ez dago MyrddinOS telemetria-agenterik, ez konturik behar eta ez hodeiarekiko
  mendekotasunik.

## Zerbait oker badoa

Saio bizia da berreskuratze-bidea: abiarazi USBa, aukeratu **Probatu MyrddinOS**,
eta erabili mahaigain bizia instalatutako sistema ikuskatzeko edo konpontzeko.
Gorde instalatzailearen erregistroak eta irudiaren kontrol-batuketa errore-txosten
bakoitzarekin.

Segurtasun-txostenek [Segurtasuna eta pribatutasuna](security.md) orriko
politikari jarraitu behar diote. Ez sartu kredentzialik, bezero-daturik edo
hirugarrenen datu pertsonalik lehen txostenean.
