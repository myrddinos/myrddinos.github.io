# Ailtireacht

<p class="mrd-kicker">Ailtireacht táirge agus tógála</p>

Is **ardán táirge díorthaithe ó Debian** é MyrddinOS, ní forc Debian.
Coinníonn an ailtireacht éiceachóras pacáistí, próiseas slándála agus ABI
Debian féin go stuama agus í ina húinéir ar an mbranda, ar na réamhshocruithe,
ar phróifíl an tsuiteálaí, ar eispéireas an deisce agus ar an bpíblín scaoilte.

## Féiniúlacht an táirge

| Mír | Luach |
| --- | --- |
| Ainm | MyrddinOS |
| Scaoileadh | 1.0 |
| Ainm cóid | Afallon |
| Bonn | Debian 13 "trixie" |
| Deasc | XFCE 4.20 |
| Init | systemd |
| Príomhailtireacht | amd64 |
| Ailtireacht phleanáilte | arm64 |
| Ainm ISO | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Lipéad toirte ISO | `MYRDDINOS_1_0_AFALLON` |

Is é `Myrddin` ainm Breatnaise Merlin. Ciallaíonn `Myrddin Wyllt` "Merlin an
Fiáin"; sin an figiúr a n-onóraíonn an t-ainm. Is deasc atá dírithe ar an
Ríocht Aontaithe agus comhoiriúnach le Debian é an táirge, le dearcadh slándála
réamhshocraithe láidir agus deilt bheag a dhéantar go stuama.

## Rialacha dearaidh

1. **Coinnigh an fhoshraith le Debian.** Is le Debian iad an eithne, glibc agus
   an bainisteoir pacáistí. Athraíonn MyrddinOS an tsraith táirge: brandáil,
   réamhshocruithe, próifílí suiteálaí, cumasú firmware, polasaí slándála agus
   táirgí céadpháirtí.
2. **Bonn amháin, roinnt táirgí.** Eagraítear an crann tógála céanna le haghaidh
   úsáid deisce, forbróra agus freastalaí. Is é an deasc an sprioc ghníomhach do
   1.0; tá na próifílí eile ina gcreatlach doiciméadaithe.
3. **Réamhshocruithe sábháilte, éilimh mhacánta.** Úsáid Debian cobhsaí, tacar
   pacáistí dírithe, nuashonruithe slándála uathoibríocha, suiteálacha criptithe
   agus aisghabháil thástáilte. Ná héiligh FIPS, ceadú NCSC ná comhlíonadh CIS.
4. **Gan scamall ná teiliméadracht éigeantach.** Ní gá cuntas, ní bhailítear
   aon teiliméadracht chéadpháirtí agus ní gá aon seirbhís scamaill chun an
   deasc a úsáid. Tá teiliméadracht agus staidéir Firefox díchumasaithe de réir
   polasaí.
5. **Ba chóir go mbeadh tógálacha in-athdhéanta.** Ritheann tógálacha i
   gcoimeádán Debian 13 atá ceaptha. Tá stóir shínithe, SBOM agus bunús ina
   ngeataí do scaoileadh poiblí le tacaíocht, ní ina n-éilimh faoi inniu.
6. **Tá an deasc inchúlaithe.** Is próifílí iomlána iad an dá leagan amach
   taobh thiar de chomhéadan líne ordaithe, mar sin ní gá athshuiteáil chun
   aistriú.

## Píblín tógála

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

Ní hé an t-óstach tógála an táirge. Filleann `build/build.sh` agus
`build/build.ps1` an coimeádán; is iad `auto/config`, `auto/build` agus
`auto/clean` pointí iontrála live-build.

## Stac an deisce

| Sraith | Rogha | Cúis |
| --- | --- | --- |
| Bainisteoir taispeána | LightDM + fáilteoir GTK | Caighdeánach Debian/XFCE, éadrom, in-téamú |
| Seisiún | XFCE 4.20 | Éadrom, aithnidiúil, molta sa tuarascáil |
| Bainisteoir fuinneog | XFWM4 le Arc-Dark | Comhdhéanamh, greamú/leacú, téama comhsheasmhach |
| Painéal | Painéal XFCE, dhá phróifíl | Ar stíl Windows agus macOS, gan aon bhlaosc forctha |
| Seoltóir | Whisker Menu | Inchuardaithe, aithnidiúil, dúchasach do XFCE |
| Bonn téama | Arc-Dark + Papirus-Dark | Iomlán, pacáistithe i Debian, comhleanúnach |
| Clóanna | Inter UI, JetBrains Mono, Noto mar chúltaca | Inléite agus pacáistithe i Debian |
| Fuaim | PipeWire + WirePlumber | Stac deisce Debian reatha |
| Líonra | NetworkManager | Tacaíocht Wi-Fi deisce, VPN agus aipín |
| Priontáil | CUPS + system-config-printer | Riachtanas laethúil |
| Nuashonruithe | unattended-upgrades (slándáil) | Cothabháil slándála uathoibríoch |

Tá dhá phróifíl painéil iomlána i
`config/includes.chroot/usr/share/myrddinos/layouts/`:

- `windows` — barra tasc ag an mbun, roghchlár Whisker, seoltóirí tapa, liosta
  tasc.
- `macos` — barra stádais ag an mbarr, págairí spáis oibre, doca bun lárnach
  atá le feiceáil i gcónaí.

Is é `windows` an réamhshocrú suiteáilte. Cóipeálann `myrddinos-layout` an
phróifíl roghnaithe isteach i gcumraíocht XFCE an úsáideora, socraíonn sé
leagan amach chnaipe na fuinneoige agus atosaíonn sé an painéal. Tá an
feidhmchlár fáilte Go/Fyne i stór ar leith agus tugann sé glaoch ar an CLI seo.

## Próifílí

Tá MyrddinOS eagraithe timpeall ar fhoshraith choiteann amháin le maindil ar
leithligh:

| Próifíl | Staid | Cuspóir |
| --- | --- | --- |
| Deasc | Gníomhach do 1.0 | Deasc XFCE d'úsáideoirí coitianta |
| Forbróir | Creatlach doiciméadaithe | IDE/slabhra uirlisí agus réamhshocruithe forbróra |
| Freastalaí | Creatlach doiciméadaithe | Próifíl seirbhíse gan cheann |

Is é íomhá an deisce an chéad sprioc scaoilte. Tá na próifílí forbróra agus
freastalaí sa chrann tógála ionas nach gá an fhoshraith a athailtireacht nuair a
thiocfaidh siad chun bheith gníomhach.

## Córas na bpáipéar balla

- 90 grianghraf, deich gcinn as gach ceann de Shasana, den Bhreatain Bheag,
  d'Albain, de Thuaisceart Éireann, de Phoblacht na hÉireann, den Chorn,
  d'Oileán Mhanann, den Bhriotáin agus den Tír Bhascach, chomh maith le
  grianghraif spriocdhírithe do laethanta náisiúnta.
- Stóráiltear i bhfillteáin réigiúin faoi
  `/usr/share/backgrounds/myrddinos/<region>/`.
- JPEG 3840×2160, bearraithe ón lár ó bhuníomhánna Wikimedia Commons, le
  creidiúint agus maindil inléite ag meaisín.
- Is le `localiser-highlights` an páipéar balla a thaispeántar. Roghnaíonn sé
  íomhá an lae ó sceideal 366 lá, cuireann i bhfeidhm í, ansin cuireann sé leis
  an tuairisc áite, na sleachta agus aon nóta nua-aimseartha faoi lá náisiúnta
  nó faoi laethanta saoire poiblí.
- Tá an roghnú cinntitheach: seinmliosta suaithe in aghaidh an mheaisín do gach
  réigiún, innéacsaithe de réir an dáta áitiúil. Tugann an lá céanna an íomhá
  chéanna tar éis atosaigh, agus ní dhíshioncronóidh lasc ama caillte an rothlú.

## Féiniúlacht scaoilte agus teorainn tacaíochta

Tá leagan an táirge neamhspleách ar leagan bhonn Debian. Clúdaíonn scaoiltí
pointe (`1.0.1`, `1.0.2`) meáin ath-thógtha nó deisiúcháin ar an suiteálaí.
Tagann bonn nua Debian chun bheith ina scaoileadh mion nó mór nua MyrddinOS le
cosán uasghrádaithe doiciméadaithe; ní aistrítear an bonn go ciúin faoi leagan
atá ann cheana.

Soláthraíonn Debian an t-éiceachóras pacáistí agus an próiseas slándála.
Soláthraíonn MyrddinOS dromchla an táirge agus bailíochtú an scaoilte. Fanann
doiciméadú Debian féin údarásach do phacáistí aonair.
