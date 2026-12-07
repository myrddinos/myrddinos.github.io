# Ailtireachd

<p class="mrd-kicker">Ailtireachd toraidh is togail</p>

Tha MyrddinOS na **àrd-ùrlar toraidh a thàinig bho Debian**, chan e forc Debian
a th' ann. Tha an ailtireachd a dh'aona ghnothaich a' cumail an eag-shiostaim
phacaidean, a' phròiseis tèarainteachd agus an ABI suas an abhainn fhad 's a tha
i a' sealbhachadh a' bhrannd, nam bunaitean, pròifil an stàlaicheir, eòlas an
deasg agus loidhne sgaoileidh.

## Dearbh-aithne an toraidh

| Nì | Luach |
| --- | --- |
| Ainm | MyrddinOS |
| Sgaoileadh | 1.0 |
| Far-ainm | Afallon |
| Bunait | Debian 13 "trixie" |
| Deasg | XFCE 4.20 |
| Init | systemd |
| Prìomh ailtireachd | amd64 |
| Ailtireachd air a planadh | arm64 |
| Ainm an ISO | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Leubail leabhair an ISO | `MYRDDINOS_1_0_AFALLON` |

'S e `Myrddin` ainm Cuimris Merlin. Tha `Myrddin Wyllt` a' ciallachadh "Merlin am
Fiadhaich"; 's e sin an dealbh air a bheil an t-ainm a' toirt urram. Tha an
toradh na dheasg co-chòrdail ri Debian a tha ag amas air an RA, le deagh
sheasamh tèarainteachd bunaiteach agus eadar-dhealachadh beag a dh'aona
ghnothaich.

## Riaghailtean dealbhaidh

1. **Cum am bun-stuth suas an abhainn.** 'S le Debian an t-eitean, glibc agus am
   manaidsear pacaidean. Bidh MyrddinOS ag atharrachadh ìre an toraidh:
   suaicheantas, bunaitean, pròifilean stàlaicheir, comasachadh firmware,
   poileasaidh tèarainteachd agus toraidhean ciad-phàrtaidh.
2. **Aon bhunait, grunn thoraidhean.** Tha an aon chraobh thogail air a cur air
   dòigh airson deasg, leasaiche agus frithiche. 'S e an deasg targaid
   ghnìomhach 1.0; tha na pròifilean eile nan stùcan sgrìobhte.
3. **Roghainnean sàbhailte, tagraidhean onarach.** Cleachd Debian seasmhach,
   seata pacaidean cuimsichte, ùrachaidhean tèarainteachd fèin-ghluasadach,
   stàlaidhean crioptaichte agus faighinn air ais dearbhte. Na dèan tagradh air
   FIPS, aonta NCSC no gèilleadh CIS.
4. **Gun neul èigneachail no telemeatraidh.** Chan fheumar cunntas, chan eil
   telemeatraidh bhon chiad phàrtaidh air a chruinneachadh agus chan fheumar
   seirbheis neòil sam bith gus an deasg a chleachdadh. Tha telemeatraidh agus
   sgrùdaidhean Firefox à comas le poileasaidh.
5. **Bu chòir togail a bhith ath-aithriseach.** Bidh togail a' ruith ann an
   soitheach Debian 13 air a phinnadh. Tha stòran soidhnichte, SBOM agus
   tùsachd nan geataichean airson sgaoileadh poblach le taic, chan e tagraidhean
   mun latha an-diugh.
6. **Tha e comasach an deasg a thionndadh air ais.** Tha an dà dhealbhadh nam
   pròifilean coileanta air cùl eadar-aghaidh loidhne-àithne, agus mar sin chan
   fheumar ath-stàladh gu bràth gus eadar-dhealachadh.

## Loidhne togail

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

Chan e am pròiseact an t-òstair togail. Tha `build/build.sh` agus
`build/build.ps1` a' cuairteachadh an t-soithich; 's e `auto/config`,
`auto/build` agus `auto/clean` na puingean inntrigidh live-build.

## Stac an deasg

| Ìre | Roghainn | Carson |
| --- | --- | --- |
| Manaidsear taisbeanaidh | LightDM + greeter GTK | Àbhaisteach Debian/XFCE, aotrom, so-chuspair |
| Seisean | XFCE 4.20 | Aotrom, eòlach, air a mholadh san aithisg |
| Manaidsear uinneagan | XFWM4 le Arc-Dark | Co-dhèanamh, snap/tile, cuspair cunbhalach |
| Panal | Panal XFCE, dà phròifil | Coltach ri Windows is macOS, gun t-slige fhorcaichte |
| Lòinsear | Clàr-taice Whisker | So-lorg, eòlach, dùthchasach do XFCE |
| Bun-chuspair | Arc-Dark + Papirus-Dark | Coileanta, air a phacaigeadh ann an Debian, co-fhreagarrach |
| Cruthan-clò | Inter UI, JetBrains Mono, Noto fallback | So-leughaidh agus air am pacaigeadh ann an Debian |
| Fuaim | PipeWire + WirePlumber | Stac deasg Debian làithreach |
| Lìonra | NetworkManager | Taic Wi-Fi deasg, VPN agus applet |
| Clò-bhualadh | CUPS + system-config-printer | Riatanach airson a' chleachdaiche làitheil |
| Ùrachaidhean | unattended-upgrades (tèarainteachd) | Cumail suas tèarainteachd fèin-ghluasadach |

Tha dà phròifil phanail choileanta a' fuireach ann an
`config/includes.chroot/usr/share/myrddinos/layouts/`:

- `windows` — bàr-gnìomh aig a' bhonn, clàr-taice Whisker, lòinsearan luatha,
  liosta ghnìomhan.
- `macos` — bàr inbhe aig a' mhullach, duilleagair àite-obrach, doc aig a'
  bhonn sa mheadhan a tha an-còmhnaidh ri fhaicinn.

'S e `windows` am bun-roghainn stàlaichte. Bidh `myrddinos-layout` a'
lethbhreacadh a' phròifil a chaidh a thaghadh a-steach do rèiteachadh XFCE a'
chleachdaiche, a' suidheachadh dealbhadh putanan uinneagan agus ag
ath-thòiseachadh a' phanail. Tha aplacaid fàilte Go/Fyne na stòr air leth agus
bidh i a' gairm na CLI seo.

## Pròifilean

Tha MyrddinOS air a structaradh timcheall aon bhun-stuth choitcheann le
manifestan air leth:

| Pròifil | Staid | Adhbhar |
| --- | --- | --- |
| Deasg | Gnìomhach airson 1.0 | Deasg XFCE do chleachdaiche àbhaisteach |
| Leasaiche | Stùc sgrìobhte | IDE/sreath-innealan agus bunaitean leasaiche |
| Frithiche | Stùc sgrìobhte | Pròifil seirbheis gun cheann |

'S e ìomhaigh an deasg a' chiad targaid sgaoileidh. Tha na pròifilean leasaiche
is frithiche an làthair sa chraoibh thogail gus nach fheumar am bun-stuth
ath-ailtireachd nuair a dh'fhàsas iad gnìomhach.

## Siostam nam pàipearan-balla

- 90 dealbh, deich à Sasainn, a' Chuimrigh, Alba, Èirinn a Tuath, Poblachd na
  h-Èireann, a' Chòrn, Eilean Mhanainn, a' Bhreatainn Bheag agus Dùthaich nam
  Basgach, a bharrachd air dealbhan sònraichte airson làithean nàiseanta.
- Air an stòradh mar phasganan roinne fo
  `/usr/share/backgrounds/myrddinos/<region>/`.
- JPEG 3840×2160, air a ghearradh bhon mheadhan bho thùsan Wikimedia Commons,
  le buill-aithne agus manifest a ghabhas leughadh le inneal.
- 'S le `localiser-highlights` am pàipear-balla a thathar a' sealltainn. Bidh e
  a' taghadh ìomhaigh an latha bho chlàr-ama 366 latha, ga cur an sàs, agus an
  uairsin a' cur ris tuairisgeul an àite, abairtean agus nòta co-aimsireil sam
  bith mu là nàiseanta no saor-latha poblach.
- Tha an taghadh cinntichte: clàr-cluiche measgaichte airson gach inneal agus
  gach roinn, air a chlàr-amais leis an àm ionadail. Bheir an aon latha an aon
  ìomhaigh às dèidh ath-thòiseachaidh, agus chan eil geàrd-ama a chaidh a chall
  a' cur a' chuairteachaidh à rèir a chèile.

## Dearbh-aithne sgaoileidh agus crìoch na taice

Tha tionndadh an toraidh neo-eisimeileach bho thionndadh bunait Debian. Bidh
sgaoilidhean puinge (`1.0.1`, `1.0.2`) a' còmhdach mheadhan ath-thogte no càradh
stàlaicheir. Bidh bunait Debian ùr na sgaoileadh beag no mòr ùr MyrddinOS le
slighe ùrachaidh sgrìobhte; cha tèid am bunait a ghluasad gu sàmhach fo
thionndadh a tha ann mar-thà.

Bheir Debian an t-eag-shiostam phacaidean agus am pròiseas tèarainteachd. Bheir
MyrddinOS uachdar an toraidh agus dearbhadh sgaoileidh. Tha sgrìobhainnean
Debian suas an abhainn fhathast nan ùghdarras airson phacaidean fa leth.
