# Gnàthachadh

<p class="mrd-kicker">Càite an atharraich thu MyrddinOS</p>

'S e seo am mapa de càite an atharraich thu MyrddinOS agus dè a dh'ath-ghineadh
às dèidh sin. Tha an riaghailt treòrachaidh sìmplidh: cum an
t-eadar-dhealachadh beag, cum clàraichte e, agus cum toraidhean a thàinig
bhuaithe air an gineadh seach air an deasachadh le làimh.

## Pacaidean

Tha manifestan pacaidean gnìomhach a' fuireach ann an `config/package-lists/`:

| Faidhle | Susbaint |
| --- | --- |
| `myrddinos-base.list.chroot` | systemd, tèarainteachd, innealan CLI, seirbheisean ùrachaidh |
| `myrddinos-desktop.list.chroot` | XFCE, LightDM, lìonrachadh, fuaim, clò-bhualadh, cuspairean |
| `myrddinos-desktop-fuller.list.chroot` | Firefox, LibreOffice, Thunderbird, meadhan, cùl-taic, GUI firmware |
| `myrddinos-firmware.list.chroot` | firmware non-free Debian agus microcode CPU |
| `myrddinos-languages.list.chroot` | so-mhaoin Cuimris, Gaeilge, Gàidhlig, Albais, Manainnis agus Còrnais |

Cuir aon phacaid air gach loidhne. Tha beachdan a' tòiseachadh le `#`. 'S e
ainmean Debian 13 a th' ann an ainmean phacaidean; thoir sùil orra aig
`https://packages.debian.org/trixie/<name>` no le `apt-cache policy` ann an
soitheach an togail.

Na cuir ris dàrna ùraichear brabhsair, stòr treas-phàrtaidh no pacaid a nì
dùblachadh air slighe tèarainteachd Debian gun a bhith a' clàradh crìoch na
taice.

## Dealbhaidhean an deasg

Tha na dealbhaidhean a' fuireach ann an:

```text
config/includes.chroot/usr/share/myrddinos/layouts/windows/xfce4-panel.xml
config/includes.chroot/usr/share/myrddinos/layouts/macos/xfce4-panel.xml
```

'S e sianal `xfce4-panel` XFCE coileanta a th' anns an XML. Tha IDan plugain
coitcheann thar an dà phanal ann am pròifil. Cleachd `xfce4-panel` air siostam
deuchainn airson prototeip, agus an uairsin dèan lethbhreac den
`~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml` a thig às don
phasgan pròifil.

Tha a' phròifil bunaiteach stàlaichte air a lethbhreacadh bho `windows` le
`config/hooks/normal/0200-myrddinos-branding.hook.chroot`. Bidh an
neach-cleachdaidh ag atharrachadh aig àm ruith le:

```sh
myrddinos-layout list
myrddinos-layout apply macos
myrddinos-layout apply windows
myrddinos-layout current
```

Bidh an àithne cuideachd a' suidheachadh dealbhadh phutanan XFWM4 agus dealbhadh
sgeadachaidh GTK. Leis gu bheil `xfce4-panel` a' leughadh an deamhan `xfconf` a
tha a' ruith seach am faidhle XML gu dìreach, bidh an CLI ag ath-thòiseachadh
`xfconfd` a' chleachdaiche mus tèid am panal ath-thòiseachadh; thèid an dealbhadh
ùr an sàs gun a bhith a' clàradh a-mach. Ùraich luachan putanan is sgeadachaidh
gach pròifil ann an `config/includes.chroot/usr/bin/myrddinos-layout` ma chuireas
tu pròifil ris.

## Pàipearan-balla

Tha am paca a' fuireach ann an:

```text
config/includes.chroot/usr/share/backgrounds/myrddinos/
  england/  wales/  scotland/  northern-ireland/  ireland/
  cornwall/  isle-of-man/  brittany/  basque-country/  default/
```

Feumaidh dearbh dheich faidhlichean `.jpg` aig 3840×2160 a bhith anns gach roinn
airson sgaoileadh. Na cuir am pasgan `default` ann an cuairteachadh roinne; tha
an sgriobt ga leigeil seachad.

Gus dealbhan a chur ris no an cur an àite:

1. Cuir na roinnean Commons ri `wallpapers/sources.json`.
2. `python scripts/wallpapers.py harvest`
3. `python scripts/wallpapers.py select`
4. `python scripts/wallpapers.py sheets --selection`
5. Thoir sùil air `wallpapers/qa/<region>-selection.jpg` agus `.txt`. Cleachd
   cruthan-tìre, ailtireachd agus làraich chultarail a-mhàin; dìobair daoine a
   ghabhas aithneachadh.
6. Atharraich `wallpapers/selection.json` gus am bi dearbh dheich tiotal aig
   gach roinn.
7. `python scripts/wallpapers.py download`
8. `python scripts/wallpapers.py final-sheets`
9. `python scripts/wallpapers.py verify`

Bidh `download` ag ath-ghineadh `wallpapers/MANIFEST.json` agus
`wallpapers/ATTRIBUTION.md`. Na deasaich iad sin le làimh; tha iad a' tighinn
bhon taghadh agus bho mheata-dàta an stòir.

Bidh an cuairteachadh a' leughadh phasganan nan roinnean gu dìreach. Chan eil
ciall a bharrachd air a bhith gun samhail aig ainmean-fhaidhle. 'S e `all` an
roinn bhunaiteach; faodaidh an neach-cleachdaidh a cuingealachadh le
`myrddinos-wallpaper region wales`.

## Suaicheantas

Tha an ealain thùsail a' fuireach ann an:

```text
config/includes.chroot/usr/share/myrddinos/branding/
  myrddinos-logo.svg
  myrddinos-wordmark.svg
  myrddinos-logo-*.png
  myrddinos-installer-banner.png
```

'S e an SVG an comharra canonach. Tha eas-port PNG agus na toraidhean
GRUB/Plymouth air an gineadh bho thùsan SVG le `scripts/make-branding.py`. Na
deasaich na PNGan gu dìreach.

'S e dearbh-aithne ciad-dreach a chaidh a chruthachadh airson a' phròiseict a
th' anns a' bhrannd. Tha e fo chòir-sgrìobhaidh Bilberry Software Ltd agus chan
eil e air a chòmhdach le cead CC BY-SA na làraich-lìn. Faic [duilleag nan
Creideasan](../credits.md) airson buill-aithne na làraich.

Bidh an làrach-lìn a' dèanamh lethbhreac den t-suaicheantas agus den
chomharra-fhacail gu `docs/images/branding/`. Ma dh'atharraicheas an ealain
chanonaich, dèan lethbhreac den dà SVG agus ath-thog an làrach.

## Cuspairean

Tha an aplacaid fàilte a' tabhann ceithir coltais:

| Roghainn fàilte | Pasgan cuspair | Tùs |
| --- | --- | --- |
| MyrddinOS | `MyrddinOS` | GTK CSS uaine/copar tùsail agus dathan XFWM4 thairis air Arc-Dark |
| Bilberry Developer | `Bilberry-Developer` | GTK CSS leth-shoilleir uaine-dhorcha air dubh tùsail |
| Windows 10 Blue | `MyrddinOS-Windows10-Blue` | Air a thoirt bho chuspair Windows-10 B00merang (GPL-3.0-or-later) |
| macOS (McOS) | `McOS-XFCE-Edition` | McOS-XFCE-Edition suas an abhainn le PaulXFCE (GPL-2.0) |

Tha fiosan agus ceadan suas an abhainn a' dol leis na pasganan cuspair. Bidh an
taghaiche cuspair a' sgrìobhadh an dà chuid `xsettings/Net/ThemeName` agus
`xfwm4/general/theme`, agus an uairsin ag ath-thòiseachadh a' phanail tro
`myrddinos-layout`.

## Dearbhaich agus ath-thog

Às dèidh atharrachadh, ruith sgrùdaidhean an stòir agus ath-thog sa soitheach
phinnichte:

```sh
make verify
make test
make build
```

An uairsin tòisich an ìomhaigh ùr agus dèan deuchainn air an t-slighe air a
bheil buaidh air bathar-cruaidh fìor no air inneal brìgheil. Chan eil faidhle
rèiteachaidh a tha a' parsadh co-ionann ri deasg a tha ag obair.
