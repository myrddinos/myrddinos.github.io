---
title: Dogfennaeth
description: "Dogfennaeth dechnegol ar gyfer MyrddinOS 1.0 (Afallon): dechrau, pensaernïaeth, diogelwch, adeiladu, addasu a phroses rhyddhau."
---

# Dogfennaeth

<p class="mrd-kicker">MyrddinOS 1.0 &middot; Afallon</p>

Mae'r adran hon yn dogfennu dyluniad a gweithrediad technegol MyrddinOS: sut mae'r
ddelwedd yn cael ei hadeiladu, beth mae'r bwrdd gwaith yn ei newid, pa
ragosodiadau diogelwch sy'n weithredol, a sut mae'r prosiect yn cael ei addasu
a'i ryddhau.

!!! note "Dogfennaeth cyn-rhyddhad"

    Mae'r tudalennau hyn yn disgrifio llinell sylfaen peirianneg 1.0 (Afallon).
    Mae'r prosiect yn y cam dilysu terfynol, ac mae rhai galluoedd yn cael eu
    dogfennu gyda'u cyfyngiadau presennol. Mae tudalennau'n nodi beth sydd wedi'i
    weithredu, beth sydd ar y gweill a beth nad yw'r prosiect yn ei honni.

## Dechreuwch yma

<div class="grid cards" markdown>

-   [:lucide-rocket: __Dechrau__](getting-started.md)

    ---

    Gwirio delwedd, ei hysgrifennu i USB, gosod MyrddinOS a dod o hyd i'ch ffordd
    o amgylch profiad y cychwyn cyntaf.

-   [:lucide-layers: __Pensaernïaeth__](architecture.md)

    ---

    Sylfaen Debian, piblinell adeiladu, stac bwrdd gwaith, proffiliau a system
    papur wal.

-   [:lucide-shield-check: __Diogelwch a phreifatrwydd__](security.md)

    ---

    Amgryptio, Secure Boot, ffactorau mewngofnodi, rhagosodiadau preifatrwydd a'r
    honiadau nad yw'r prosiect yn eu gwneud.

</div>

## Adeiladu a gweithredu

<div class="grid cards" markdown>

-   [:lucide-hammer: __Adeiladu'r ddelwedd__](building.md)

    ---

    Rhagofynion, y cynhwysydd Debian 13 wedi'i binio, targedau Make ac arteffactau
    adeiladu.

-   [:lucide-paintbrush: __Addasu__](customisation.md)

    ---

    Ble i newid pecynnau, cynlluniau, papur wal a brandio, a beth i'w ailgynhyrchu
    wedyn.

-   [:lucide-git-commit: __Proses rhyddhau__](release.md)

    ---

    Fersiynu, enwi arteffactau, gatiau rhyddhau a'r sefyllfa cefnogaeth
    gyhoeddus.

</div>

## Egwyddorion dogfennaeth

Mae'r ddogfennaeth yn dilyn tair rheol:

1. **Gwahanu'r hyn sydd wedi'i weithredu oddi wrth yr hyn sydd wedi'i gynllunio.**
   Nid yw ffeil yn yr ystorfa na phecyn yn y ddelwedd yn brawf bod gallu'n barod
   i'w ryddhau.
2. **Enwi'r ffin gefnogaeth.** Debian sy'n darparu'r swbstrad; MyrddinOS sy'n
   berchen ar wyneb y cynnyrch. Mae dogfennaeth i fyny'r afon yn parhau'n
   awdurdodol ar gyfer pecynnau Debian.
3. **Cadw'r delta yn archwiliadwy.** Dylai pob newid cynnyrch fod yn
   olrheiniadwy i ffeil, bachyn, manifest pecyn neu gofnod penderfyniad yn y
   goeden adeiladu.

Os ydych yn dod o hyd i gamgymeriad, amwysedd neu honiad nad yw'r adeilad yn ei
gefnogi, triniwch ef fel nam dogfennaeth. Dylai'r ddogfennaeth fod mor onest â'r
ddelwedd.
