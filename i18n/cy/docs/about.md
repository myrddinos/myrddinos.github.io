---
title: Am MyrddinOS
description: Tarddiad, cymhelliant ac egwyddorion MyrddinOS, system weithredu sy'n gydnaws â Debian ac sy'n canolbwyntio ar Brydain ac Iwerddon.
---

# Am MyrddinOS

<p class="mrd-kicker">Tarddiad a chymhelliant</p>

Mae MyrddinOS yn system weithredu bwrdd gwaith sy'n gydnaws â Debian ac a
adeiladwyd ar gyfer Prydain ac Iwerddon. Mae'n cymryd sylfaen sefydlog a diogel
Debian ac yn ychwanegu wyneb cynnyrch wedi'i ystyried: bwrdd gwaith cyfarwydd,
ieithoedd a thirluniau rhanbarthol, a rhagosodiadau sy'n rhoi preifatrwydd yn
gyntaf.

Mae'r prosiect yn cael ei ddatblygu gan **Bilberry Software Ltd**. Mae fersiwn
1.0 yn dwyn y coden **Afallon**.

## Pam bwrdd gwaith Linux arall?

Mae'r rhan fwyaf o systemau gweithredu yn gofyn i chi addasu iddynt. Maent yn
tybio un iaith, un fframwaith diwylliannol a chyfrif cwmwl yng nghanol y profiad.
Mae MyrddinOS yn dechrau o'r cyfeiriad arall.

Roeddem am fwrdd gwaith sy'n teimlo'n gyfarwydd yn barod, sy'n trin Cymraeg,
Gwyddeleg, Gaeleg, Llydaweg a Basgeg fel dewisiadau dosbarth cyntaf, sy'n newid
ei olygfa gyda'r tirlun y tu allan, ac nad yw'n casglu data am y bobl sy'n ei
ddefnyddio yn dawel. Roeddem hefyd am i'r peirianneg aros yn ddealladwy: delta
bach ar Debian, wedi'i ddogfennu fel y gall unrhyw un weld beth a newidiodd a
pham.

Dyna'r cymhelliant. Nid kernel newydd na rheolwr pecynnau newydd, ond diwrnod
cyntaf gwell i bobl yn yr ynysoedd hyn sy'n dymuno bwrdd gwaith Linux tawel a
chymwys.

## Yr enw

> *Myrddin* yw enw Cymraeg Merlin. Mae'r ffugenw *Wyllt* yn golygu "y Gwyllt";
> mae enw'r system yn anrhydeddu **Myrddin Wyllt — Merlin the Wild**.

Mae'r enw'n dod o draddodiad llenyddol a mytholegol Cymreig sydd ym mharth y
cyhoedd. Mae'n gyfeiriad at y tirluniau, yr ieithoedd a'r straeon a luniodd y
prosiect — nid hawliad ar unrhyw ailadrodd penodol o'r chwedl.

## Beth yw MyrddinOS — a beth nad yw

<div class="grid cards" markdown>

-   **Cynnyrch sy'n deillio o Debian**

    ---

    Daw'r kernel, y rheolwr pecynnau, yr ABI a'r broses ddiogelwch o Debian 13
    "trixie". Mae MyrddinOS yn ychwanegu brandio, rhagosodiadau, proffiliau
    gosodwr ac integreiddio bwrdd gwaith.

-   **Bwrdd gwaith â safbwynt**

    ---

    XFCE 4.20 gyda chynlluniau cyflawn tebyg i Windows a macOS, casgliad papur
    wal wedi'i guradu, cefnogaeth ieithoedd rhanbarthol a phrofiad croeso ar y
    cychwyn cyntaf.

-   **Nid fforc Debian**

    ---

    Nid oes libc, kernel na rheolwr pecynnau wedi'u fforcio. Cedwir y delta yn
    fach ac wedi'i ddogfennu fel bod gwaith diogelwch Debian yn cyrraedd
    defnyddwyr yn gyflym.

-   **Nid teclyn wedi'i gloi**

    ---

    Rydych yn cael ecosystem pecynnau arferol Debian, terfynell, `sudo` ar gyfer
    y defnyddiwr cyntaf a'r rhyddid i newid y bwrdd gwaith. Mae'r rhagosodiadau'n
    gryf eu barn; nid ydynt yn gaeth.

</div>

## Yr hyn rydym yn credu

1. **Cadw Debian yn sylfaen.** Mae'r kernel, y rheolwr pecynnau, yr ABI a'r
   gwaith diogelwch yn aros i fyny'r afon. MyrddinOS sy'n berchen ar haen y
   cynnyrch: brandio, rhagosodiadau, proffiliau gosodwr a phrofiad y bwrdd
   gwaith.
2. **Un sylfaen, sawl cynnyrch.** Mae'r un goeden adeiladu wedi'i threfnu ar
   gyfer bwrdd gwaith, datblygwr a gweinydd. Y bwrdd gwaith yw targed 1.0
   gweithredol; mae'r proffiliau eraill yn stwbiau wedi'u dogfennu.
3. **Rhagosodiadau diogel, honiadau onest.** Defnyddiwch Debian sefydlog, set
   becynnau ffocysedig, diweddariadau diogelwch awtomatig, gosodiadau wedi'u
   hamgryptio ac adfer wedi'i brofi. Peidiwch â honni ardystiadau na
   chymeradwyaethau nad yw'r prosiect yn eu dal.
4. **Dim cwmwl na telemetreg gorfodol.** Nid oes angen cyfrif, ni chasglir
   telemetreg parti cyntaf ac nid oes angen gwasanaeth cwmwl i ddefnyddio'r
   bwrdd gwaith. Mae rheolyddion preifatrwydd ymlaen yn ddiofyn.
5. **Dylai adeiladau fod yn ailadroddadwy.** Mae adeiladau'n rhedeg mewn
   cynhwysydd Debian 13 wedi'i binio. Mae ystorfeydd wedi'u llofnodi, SBOM a
   phrovenance yn gatiau ar gyfer rhyddhau cyhoeddus â chefnogaeth, nid honiadau
   am heddiw.
6. **Mae'r bwrdd gwaith yn gildroadwy.** Mae'r ddau gynllun yn broffiliau
   cyflawn y tu ôl i ryngwyneb llinell orchymyn, felly nid oes angen ailosod i
   newid.

## Ble mae'r prosiect nawr

| Maes | Cyflwr |
| --- | --- |
| Ffurfweddiad live-build Debian 13 | Wedi'i weithredu |
| Cynlluniau XFCE tebyg i Windows a macOS | Wedi'i weithredu a'i brofi'n fyw |
| Cylchdro papur wal dyddiol | Wedi'i weithredu a'i brofi'n fyw |
| Pecyn papur wal 90 delwedd, naw rhanbarth | Wedi'i weithredu gyda chydnabyddiaeth |
| Profiad croeso ar y cychwyn cyntaf | Wedi'i weithredu a'i brofi yn y rhyngwyneb |
| Brandio, Plymouth, GRUB a dewislenni cychwyn ISO | Wedi'i weithredu a'i brofi wrth gychwyn |
| Gosodwr | Yn cychwyn; matrics gosod/ailgychwyn/caledwedd llawn yn yr arfaeth |
| Ystorfa wedi'i llofnodi, SBOM, CI ailadroddadwy | Wedi'i gynllunio |
| Rhyddhau cyhoeddus 1.0 (Afallon) | Yn y cam dilysu terfynol |

Nid yw'r prosiect yn honni ymrwymiad cefnogaeth cynhyrchu ar gyfer 1.0 eto. Mae'r
dudalen broses rhyddhau yn disgrifio'r gatiau y mae'n rhaid eu pasio'n gyntaf.

## Pwy sydd y tu ôl iddo

Mae MyrddinOS yn brosiect **Bilberry Software Ltd**. Mae'r cwmni'n berchen ar y
brand a'r broses adeiladu, ac mae cynnwys y wefan yn cael ei gyhoeddi o dan
CC BY-SA 4.0 fel y gellir ailddefnyddio a gwella'r ddogfennaeth.

Nid yw MyrddinOS yn cael ei gymeradwyo gan Brosiect Debian. Mae Debian yn nod
masnach cofrestredig Software in the Public Interest, Inc.

## Ble i fynd nesaf

<div class="grid cards" markdown>

-   [:lucide-download: __Lawrlwytho a statws rhyddhau__](download.md)

    Gweler manylion y ddelwedd, y statws cyfredol a ble y bydd yr ISO yn cael ei
    gyhoeddi.

-   [:lucide-book-open: __Darllen y ddogfennaeth__](documentation/index.md)

    Pensaernïaeth, diogelwch, adeiladu, addasu a phroses rhyddhau.

-   [:lucide-scale: __Trwydded a chydnabyddiaethau__](license.md)

    Beth sy'n cael ei gwmpasu gan CC BY-SA 4.0, beth sydd heb ei gwmpasu, a phwy
    a gyfrannodd beth.

-   [:lucide-camera: __Cydnabyddiaethau__](credits.md)

    Brandio, ffotograffiaeth, teipograffeg a'r asedau eraill a ddefnyddir ar y
    wefan hon.

</div>
