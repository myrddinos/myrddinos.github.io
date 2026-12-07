# Saincheapadh

<p class="mrd-kicker">Cá háit le MyrddinOS a athrú</p>

Seo léarscáil de na háiteanna a n-athraítear MyrddinOS iontu agus de cad a
athghintear ina dhiaidh. Tá an riail treorach simplí: coinnigh an deilt bheag,
coinnigh doiciméadaithe í, agus coinnigh déantáin díorthaithe ginte seachas curtha
in eagar de láimh.

## Pacáistí

Tá maindil pacáistí gníomhacha i `config/package-lists/`:

| Comhad | Ábhar |
| --- | --- |
| `myrddinos-base.list.chroot` | systemd, slándáil, uirlisí CLI, seirbhísí nuashonraithe |
| `myrddinos-desktop.list.chroot` | XFCE, LightDM, líonrú, fuaim, priontáil, téamaí |
| `myrddinos-desktop-fuller.list.chroot` | Firefox, LibreOffice, Thunderbird, meáin, cúltaca, GUI firmware |
| `myrddinos-firmware.list.chroot` | firmware neamhshaor Debian agus micreachód LAP |
| `myrddinos-languages.list.chroot` | sócmhainní Breatnaise, Gaeilge, Gàidhlig, Albainise, Manainnise agus Coirnise |

Cuir pacáiste amháin in aghaidh an líne. Tosaíonn tráchtanna le `#`. Is
ainmneacha Debian 13 iad ainmneacha pacáistí; seiceáil iad ag
`https://packages.debian.org/trixie/<name>` nó le `apt-cache policy` an
choimeádáin tógála.

Ná cuir dara uasdátálaí brabhsálaí, stór tríú páirtí ná pacáiste a dhéanann
dúbláil ar chosán slándála Debian gan teorainn na tacaíochta a dhoiciméadú.

## Leagan amach an deisce

Tá na leaganacha amach i:

```text
config/includes.chroot/usr/share/myrddinos/layouts/windows/xfce4-panel.xml
config/includes.chroot/usr/share/myrddinos/layouts/macos/xfce4-panel.xml
```

Is cainéal `xfce4-panel` XFCE iomlán é an XML. Tá IDanna breiseán comhchoiteanna
ar fud an dá phainéal i bpróifíl. Úsáid `xfce4-panel` ar chóras tástála chun
fréamhshamhla a dhéanamh, ansin cóipeáil an
`~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml` a thagann as an
bpróiseas isteach i bhfillteán na próifíle.

Cóipeáiltear an phróifíl réamhshocraithe suiteáilte ó `windows` le
`config/hooks/normal/0200-myrddinos-branding.hook.chroot`. Aistríonn an
t-úsáideoir ag am rite le:

```sh
myrddinos-layout list
myrddinos-layout apply macos
myrddinos-layout apply windows
myrddinos-layout current
```

Socraíonn an t-ordú freisin leagan amach cnaipe XFWM4 agus leagan amach
maisithe GTK. Toisc go léann `xfce4-panel` an daemon `xfconf` atá ag rith
seachas an comhad XML go díreach, atosaíonn an CLI an `xfconfd` in aghaidh an
úsáideora sula n-atosaíonn sé an painéal; cuirtear an leagan amach nua i
bhfeidhm gan logáil amach. Nuashonraigh luachanna cnaipe agus maisithe na
próifíle i `config/includes.chroot/usr/bin/myrddinos-layout` má chuireann tú
próifíl leis.

## Páipéir balla

Tá an pacáiste i:

```text
config/includes.chroot/usr/share/backgrounds/myrddinos/
  england/  wales/  scotland/  northern-ireland/  ireland/
  cornwall/  isle-of-man/  brittany/  basque-country/  default/
```

Caithfidh go mbeadh deich gcomhad `.jpg` go beacht ag 3840×2160 i ngach réigiún
le haghaidh scaoilte. Ná cuir an fillteán `default` i rothlú réigiúin; déanann
an script neamhaird de.

Chun íomhánna a chur leis nó a athsholáthar:

1. Cuir na catagóirí Commons le `wallpapers/sources.json`.
2. `python scripts/wallpapers.py harvest`
3. `python scripts/wallpapers.py select`
4. `python scripts/wallpapers.py sheets --selection`
5. Athbhreithnigh `wallpapers/qa/<region>-selection.jpg` agus `.txt`. Ná
   húsáid ach tírdhreacha, ailtireacht agus suíomhanna cultúrtha; fág amach
   daoine inaitheanta.
6. Coigeartaigh `wallpapers/selection.json` ionas go mbeidh deich teideal go
   beacht i ngach réigiún.
7. `python scripts/wallpapers.py download`
8. `python scripts/wallpapers.py final-sheets`
9. `python scripts/wallpapers.py verify`

Athghineann `download` `wallpapers/MANIFEST.json` agus
`wallpapers/ATTRIBUTION.md`. Ná cuir iad in eagar de láimh; díorthaítear iad ón
roghnú agus ó mheiteashonraí na bhfoinsí.

Léann an rothlú na fillteáin réigiúin go díreach. Níl aon tábhacht le
hainmneacha comhad seachas a bheith uathúil. Is é `all` an réigiún
réamhshocraithe; is féidir leis an úsáideoir é a shrianú le
`myrddinos-wallpaper region wales`.

## Brandáil

Tá an ealaín fhoinseach i:

```text
config/includes.chroot/usr/share/myrddinos/branding/
  myrddinos-logo.svg
  myrddinos-wordmark.svg
  myrddinos-logo-*.png
  myrddinos-installer-banner.png
```

Is é an SVG an marc canónach. Gintear comhaid onnmhairithe PNG agus díorthaigh
GRUB/Plymouth ó na foinsí SVG le `scripts/make-branding.py`. Ná cuir na PNGanna
in eagar go díreach.

Is féiniúlacht chéadghlactha a cruthaíodh don tionscadal é an branda. Tá sé
faoi chóipcheart Bilberry Software Ltd agus níl sé clúdaithe ag ceadúnas CC
BY-SA an láithreáin ghréasáin. Féach ar [leathanach na
gCreidiúintí](../credits.md) le haghaidh creidiúint an tsuímh.

Cóipeálann an láithreán an lógó agus an comhartha focal isteach i
`docs/images/branding/`. Má athraíonn an ealaín chanónach, cóipeáil an dá SVG
agus atóg an suíomh.

## Téamaí

Tairgeann an feidhmchlár fáilte ceithre chuma:

| Rogha fáilte | Fillteán téama | Bunús |
| --- | --- | --- |
| MyrddinOS | `MyrddinOS` | GTK CSS agus dathanna XFWM4 bunaidh i nglas/copar thar Arc-Dark |
| Bilberry Developer | `Bilberry-Developer` | GTK CSS tréshoilseach bunaidh i nglas dorcha ar dhubh |
| Windows 10 Blue | `MyrddinOS-Windows10-Blue` | Díorthaithe ó théama B00merang Windows-10 (GPL-3.0-or-later) |
| macOS (McOS) | `McOS-XFCE-Edition` | McOS-XFCE-Edition ó PaulXFCE (GPL-2.0) |

Tagann fógraí agus ceadúnais ó na foinsí le fillteáin na dtéamaí. Scríobhann an
roghnóir téamaí `xsettings/Net/ThemeName` agus `xfwm4/general/theme` araon,
ansin atosaíonn sé an painéal trí `myrddinos-layout`.

## Bailíochtaigh agus atóg

Tar éis athraithe, rith seiceálacha an stóir agus atóg sa choimeádán ceaptha:

```sh
make verify
make test
make build
```

Ansin tosaigh an íomhá nua agus tástáil an cosán atá buailte ar chrua-earraí
fíor nó ar mheaisín fíorúil. Ní hionann comhad cumraíochta a pharsálann agus
deasc a oibríonn.
