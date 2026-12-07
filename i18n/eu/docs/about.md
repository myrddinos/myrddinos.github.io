# MyrddinOS-i buruz

<p class="mrd-kicker">Jatorriak eta motibazioa</p>

MyrddinOS Britainia Handirako eta Irlandarako eraikitako Debianekin bateragarria
den mahaigaineko sistema eragilea da. Debianen oinarri egonkor eta segurua
hartzen du, eta produktu-azalera landua gehitzen dio: mahaigain ezaguna,
eskualdeko hizkuntzak eta paisaiak, eta pribatutasuna lehenesten duten balio
lehenetsiak.

Proiektua **Bilberry Software Ltd**-k garatzen du. 1.0 bertsioak **Afallon**
kode-izena darama.

## Zergatik beste Linux mahaigain bat?

Sistema eragile gehienek haietara egokitzeko eskatzen dizute. Hizkuntza bakarra,
kultura-esparru bakarra eta hodei-kontu bat esperientziaren erdigunean suposatzen
dituzte. MyrddinOS beste norabidetik abiatzen da.

Mahaigain bat nahi genuen: jada ezaguna sentitzen dena, galesera, irlandera,
gaelikoa, bretainiera eta euskara lehen mailako aukera gisa tratatzen dituena,
kanpoko paisaiarekin batera bere ikuspegia aldatzen duena eta erabiltzen duten
pertsonen datuak isilka biltzen ez dituena. Ingeniaritza ulergarria izatea ere
nahi genuen: Debianen gaineko delta txiki bat, dokumentatuta, edonork zer aldatu
zen eta zergatik ikus dezan.

Hori da motibazioa. Ez kernel berri bat edo pakete-kudeatzaile berri bat, baizik
eta uharte hauetan Linux mahaigain lasai eta gaitasundun bat nahi duten
pertsonentzako lehen egun hobea.

## Izena

> *Myrddin* Merlinen galeserazko izena da. *Wyllt* epitetoa "Basatia" esan nahi
> du; sistema eragilearen izenak **Myrddin Wyllt — Merlin Basatia** omentzen du.

Izena galesezko literatura- eta mitologia-tradizio jabari publikotik dator.
Proiektua eratu zuten paisaiak, hizkuntzak eta istorioak aipatzen ditu — ez da
kondairaren berrinterpretazio jakin baten gaineko aldarrikapena.

## Zer da MyrddinOS — eta zer ez

<div class="grid cards" markdown>

-   **Debianetik eratorritako produktua**

    ---

    Kernela, pakete-kudeatzailea, ABI-a eta segurtasun-prozesua Debian 13
    "trixie"-tik datoz. MyrddinOSek marka, balio lehenetsiak,
    instalatzaile-profilak eta mahaigaineko integrazioa gehitzen ditu.

-   **Ikuspegi propioa duen mahaigaina**

    ---

    XFCE 4.20, Windows eta macOS antzeko diseinu osoekin, horma-paper bilduma
    zaindu bat, eskualdeko hizkuntza-euskarria eta lehen abioan ongietorri
    esperientzia.

-   **Ez da Debian fork bat**

    ---

    Ez dago forkatutako libc, kernel edo pakete-kudeatzailerik. Delta txiki
    mantentzen da eta dokumentatuta dago, Debianen segurtasun-lana azkar irits
    dadin erabiltzaileengana.

-   **Ez da gailu itxi bat**

    ---

    Debianen pakete-ekosistema normala, terminal bat, `sudo` lehen
    erabiltzailearentzat eta mahaigaina aldatzeko askatasuna dituzu. Balio
    lehenetsiek iritzi propioa dute; ez dira kaiola bat.

</div>

## Zertan sinesten dugun

1. **Mantendu Debian oinarri gisa.** Kernela, pakete-kudeatzailea, ABI-a eta
   segurtasun-lana upstream mantentzen dira. MyrddinOSek produktu-geruza du:
   marka, balio lehenetsiak, instalatzaile-profilak eta mahaigaineko esperientzia.
2. **Oinarri bat, hainbat produktu.** Eraikuntza-zuhaitz bera mahaigain, garatzaile
   eta zerbitzari erabilerarako antolatuta dago. Mahaigaina da 1.0-ren helburu
   aktiboa; beste profilak dokumentatutako zirriborroak dira.
3. **Balio lehenetsi seguruak, aldarrikapen zintzoak.** Erabili Debian egonkorra,
   pakete-multzo fokuratu bat, segurtasun-eguneratze automatikoak, instalazio
   zifratuak eta probatutako berreskuratzea. Ez aldarrikatu proiektuak ez dituen
   ziurtagiriak edo onespenak.
4. **Ez dago derrigorrezko hodeirik edo telemetriarik.** Ez da konturik behar, ez
   da lehen alderdiko telemetriarik biltzen eta ez da hodei-zerbitzurik behar
   mahaigaina erabiltzeko. Pribatutasun-kontrolak lehenespenez aktibatuta daude.
5. **Eraikuntzak errepikagarriak izan behar dira.** Eraikuntzak Debian 13
   edukiontzi finkatu batean exekutatzen dira. Sinatutako biltegiek, SBOMek eta
   jatorriak laguntza duen argitalpen publiko baterako atariak dira, ez gaur
   egungo aldarrikapenak.
6. **Mahaigaina itzulgarria da.** Bi diseinuak profil osoak dira komando-lerroko
   interfaze baten atzean, beraz aldatzeak ez du inoiz berriro instalatzea
   eskatzen.

## Proiektua non dagoen orain

| Arloa | Egoera |
| --- | --- |
| Debian 13 live-build konfigurazioa | Inplementatuta |
| XFCE Windows eta macOS antzeko diseinuak | Inplementatuta eta zuzenean probatuta |
| Eguneko horma-paperen txandakatzea | Inplementatuta eta zuzenean probatuta |
| 90 irudiko bederatzi eskualdetako horma-paper paketea | Inplementatuta, egiletza-adierazpenarekin |
| Lehen abioan ongietorri esperientzia | Inplementatuta eta interfazean probatuta |
| Marka, Plymouth, GRUB eta ISO abio-menuak | Inplementatuta eta abioan probatuta |
| Instalatzailea | Abiatzen da; instalazio/berrabiarazte/hardware matrize osoa egiteke |
| Sinatutako biltegia, SBOMa, CI errepikagarria | Aurreikusita |
| 1.0 (Afallon) argitalpen publikoa | Azken baliozkotzean |

Proiektuak oraindik ez du 1.0-rako ekoizpen-laguntzarako konpromisorik
aldarrikatzen. Argitalpen-prozesuaren orriak lehenik gainditu behar diren atariak
deskribatzen ditu.

## Nor dago atzean

MyrddinOS **Bilberry Software Ltd**-ren proiektua da. Konpainiak marka eta
eraikuntza ditu, eta webgunearen edukia CC BY-SA 4.0 lizentziarekin argitaratzen
da, dokumentazioa berrerabili eta hobetu ahal izateko.

Debian Proiektuak ez du MyrddinOS onartzen. Debian Software in the Public
Interest, Inc.-ren marka erregistratua da.

## Nora hurrena

<div class="grid cards" markdown>

-   [:lucide-download: __Deskargatu eta argitalpenaren egoera__](download.md)

    Ikusi irudiaren xehetasunak, egungo egoera eta ISOa non argitaratuko den.

-   [:lucide-book-open: __Irakurri dokumentazioa__](documentation/index.md)

    Arkitektura, segurtasuna, eraikuntza, pertsonalizazioa eta argitalpen-prozesua.

-   [:lucide-scale: __Lizentzia eta kredituak__](license.md)

    Zer dagoen CC BY-SA 4.0-ren babesean, zer ez, eta nork zer ematen duen.

-   [:lucide-camera: __Kredituak__](credits.md)

    Marka, argazkilaritza, tipografia eta webgune honetan erabilitako beste
    aktiboak.

</div>
