---
title: "Dokumentazioa"
description: "MyrddinOS 1.0 (Afallon) sistema eragilearen dokumentazio teknikoa: hasten, arkitektura, segurtasuna, eraikitzea, pertsonalizazioa eta argitalpen prozesua."
---

# Dokumentazioa

<p class="mrd-kicker">MyrddinOS 1.0 &middot; Afallon</p>

Atal honek MyrddinOS-en diseinu eta funtzionamendu teknikoa dokumentatzen du: nola
eraikitzen den irudia, zer aldatzen duen mahaigainak, zein segurtasun-balio
lehenetsi dauden aktibo, eta nola pertsonalizatzen eta argitaratzen den proiektua.

!!! note "Argitalpen aurreko dokumentazioa"

    Orri hauek 1.0 (Afallon) ingeniaritzaren oinarria deskribatzen dituzte.
    Proiektua azken baliozkotze-fasean dago, eta gaitasun batzuk haien egungo
    mugekin batera dokumentatzen dira. Orriek adierazten dute zer dagoen
    inplementatuta, zer dagoen egiteke eta zer ez duen proiektuak aldarrikatzen.

## Hasi hemen

<div class="grid cards" markdown>

-   [:lucide-rocket: __Hasten__](getting-started.md)

    ---

    Egiaztatu irudi bat, idatzi USBan, instalatu MyrddinOS eta orienta zaitez
    lehen abioako esperientzian.

-   [:lucide-layers: __Arkitektura__](architecture.md)

    ---

    Debianen oinarria, eraikuntza-pipelinea, mahaigaineko pila, profilak eta
    horma-paper sistema.

-   [:lucide-shield-check: __Segurtasuna eta pribatutasuna__](security.md)

    ---

    Zifratzea, Secure Boot, saio-hasierako faktoreak, pribatutasun-balio
    lehenetsiak eta proiektuak egiten ez dituen aldarrikapenak.

</div>

## Eraiki eta erabili

<div class="grid cards" markdown>

-   [:lucide-hammer: __Irudia eraikitzea__](building.md)

    ---

    Aurrebaldintzak, Debian 13 edukiontzi finkatua, Make helburuak eta
    eraikuntza-artefaktuak.

-   [:lucide-paintbrush: __Pertsonalizazioa__](customisation.md)

    ---

    Non aldatu paketeak, diseinuak, horma-paperak eta marka, eta zer birsortu
    ondoren.

-   [:lucide-git-commit: __Argitalpen prozesua__](release.md)

    ---

    Bertsioak, artefaktuen izendapena, argitalpen-atariak eta laguntza
    publikoaren jarrera.

</div>

## Dokumentazioaren printzipioak

Dokumentazioak hiru arau betetzen ditu:

1. **Bereizi inplementatuta dagoena aurreikusitakotik.** Biltegiko fitxategi
   batek edo irudiko pakete batek ez du frogatzen gaitasun bat argitalpenerako
   prest dagoenik.
2. **Izenda ezazu laguntza-muga.** Debianek substratua ematen du; MyrddinOSek
   produktu-azalera du. Debian paketeetarako, upstream dokumentazioak du azken
   hitza.
3. **Mantendu delta auditagarri.** Produktu-aldaketa bakoitza eraikuntza-zuhaitzeko
   fitxategi, hook, pakete-manifestu edo erabaki-erregistro batera arrastatu ahal
   izan beharko litzateke.

Akats bat, anbiguotasun bat edo eraikuntzak onartzen ez duen aldarrikapen bat
aurkitzen baduzu, dokumentazio-errore gisa har ezazu. Dokumentazioa irudia bezain
zintzoa izan beharko litzateke.
