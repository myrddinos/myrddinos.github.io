# Tèarainteachd is dìomhaireachd

<p class="mrd-kicker">Bunaitean, geallaidhean agus crìochan</p>

Gheibh MyrddinOS pròiseas tèarainteachd Debian 13 mar dhìleab agus cuiridh e
bunaitean toraidh ris. Tha an duilleag seo a' sgaradh na tha air a bhuileachadh
bhon a tha air a phlanadh, gus nach dèan am pròiseact cus thagradh.

## Bunait agus ùrachaidhean

- Debian 13 "trixie" seasmhach, le `main`, `contrib`, `non-free` agus
  `non-free-firmware` air an rèiteachadh.
- Tha tasglann tèarainteachd Debian an comas.
- Tha `unattended-upgrades` air a rèiteachadh airson tùsan tèarainteachd
  Debian.
- Tha cromag APT MyrddinOS a' falach na seirbheis `unattended-upgrade-shutdown`
  fhad 's a chumas e ùrachaidhean ùineail an comas, gus nach urrainn do
  sgrùdadh dùnaidh a tha ri thighinn bacadh a chur air Synaptic, an App
  Catalogue no `apt-get` air an deasg.
- Tha ath-thòiseachadh fèin-ghluasadach à comas. 'S e luchd-cleachdaidh is
  luchd-rianachd a tha a' smachdachadh cuin a thèid ath-thòiseachadh.
- Bidh `needrestart` a' nochdadh sheirbheisean a dh'fheumas ath-thòiseachadh às
  dèidh ùrachaidh.

## Cothrom agus seirbheisean

- Chan eil frithealaiche OpenSSH ann an ìomhaigh an deasg.
- Chan eil seirbheis lìonra èisteachd bhunaiteach ann a bharrachd air stac
  àbhaisteach mDNS, NetworkManager agus clò-bhualaidh an deasg.
- Tha cunntas aoigh LightDM à comas.
- Chan eil clàradh a-steach root air a chomasachadh le preseed an stàlaicheir.
- Chan eil facal-faire bunaiteach air a chur a-steach don preseed. Feumaidh
  stàlaidhean gun neach hash ionadail a thoirt seachad.
- Tha `sudo` ri fhaighinn don chiad neach-cleachdaidh, mar as àbhaist air deasg
  Debian.

## Bunaitean eitein is lìonra

Bidh `/etc/sysctl.d/90-myrddinos-desktop.conf` a' suidheachadh bhunaitean deasg
glèidhteach:

- `kernel.kptr_restrict=1`, `kernel.dmesg_restrict=1`
- `kernel.yama.ptrace_scope=1`
- ceanglaichean cruaidh, ceanglaichean samhlachail, FIFOnna agus faidhlichean
  àbhaisteach air an dìon
- sìoladh slighe cùil agus briosgaidean SYN
- gun ghabhail ri no gun chur a-mach ath-stiùiridhean ICMP

'S e bunaitean deasg a tha seo, chan e pròifil frithealaiche neartaichte.
Faodaidh leasaiche a dh'fheumas `ptrace` an raon a lùghdachadh gu sealach le
`sudo`.

## Dìomhaireachd an deasg

- Tha telemeatraidh, sgrùdaidhean, Pocket, prìomh làraich le taic-airgid agus
  susbaint le taic-airgid Firefox à comas le poileasaidh.
- Tha leasachaidhean AI Firefox air am bacadh tro phoileasaidh `AIControls`;
  tha Global Privacy Control agus Do Not Track an comas.
- Tha Firefox agus Thunderbird a' dol gu Beurla Bhreatainn mar bhun-roghainn
  nuair nach eil cànan a chaidh a thaghadh air a phacaigeadh, chan e Beurla
  Ameireagaidh gu bràth.
- Tha LibreOffice a' dol gu locale, airgead agus pàtran ceann-latha a'
  chleachdaiche le Beurla Bhreatainn mar chùl-taic.
- Chan eil àidseant telemeatraidh, feum air cunntas no eisimeileachd air an
  neul aig MyrddinOS.
- Chan eil com-pàirteachas ann an `popularity-contest` Debian.

## Crioptachadh diosga, Secure Boot agus factaran clàraidh a-steach

Bidh an stàlaichear bunaiteach a' cruthachadh dealbhadh GPT UEFI-a-mhàin le
earrann siostaim EFI de 1 GiB agus buidheann-leabhar LVM crioptaichte le LUKS2
anns a bheil root agus swap.

- Tha an stàlaichear ag iarraidh na habairt-fhaire diosga. Chan eil facal-faire
  bootstrap air a chur a-steach don preseed no don ISO.
- Bidh duilleag **Tèarainteachd is faighinn air ais** an aplacaid fàilte a'
  riaghladh an t-sèine shoidhnichte systemd-boot + UKI, clàradh MOK, sèaladh
  TPM 2.0 PCR 0+7+11 agus an iuchair faighinn air ais.
- Tha factaran clàraidh a-steach TOTP is FIDO2 roghnach air an dearbhadh mus
  tèid an stac PAM a chur an gnìomh airson LightDM agus `xfce4-screensaver`.
- Ma thèid iuchair FIDO2 a chlàradh ann an LUKS2, thèid na sliotanan TPM2 is
  abairt-fhaire a thoirt air falbh agus bidh feum air suathadh air an iuchair aig
  gach tòiseachadh. Bidh an iuchair faighinn air ais fhathast mar chùl-taic
  èiginn.
- Tha iuchraichean soidhnidh Secure Boot agus PCR nan RSA-4096. Chan eil
  ML-DSA comasach airson Secure Boot UEFI, shim/MOK no TPM 2.0 air
  bathar-cruaidh làithreach. Chan eil ML-DSA-87 air a chleachdadh ach airson an
  CA TLS ionadail.

## Bunaitean teisteanais agus iuchair òstair SSH

Bidh MyrddinOS a' gineadh iuchraichean frithealaiche a chaidh a chruthachadh gu
h-ionadail air cuar NIST P-521 (`secp521r1`). Chan eil RSA agus Ed25519 air an
gineadh mar bhun-roghainn.

- Tha gineadair theisteanasan Debian air a phasgadh gus iuchraichean P-521 le
  SHA-512 a chruthachadh.
- Tha an teisteanas snakeoil bunaiteach air a ghineadh gach stàladh. Nuair a
  nochdas OpenSSL 3.5+ ML-DSA-87, bidh iuchair chuspair P-521 aig an teisteanas
  air a soidhneadh le CA ML-DSA-87 ionadail. Bidh dreachan nas sine de OpenSSL
  a' dol gu teisteanas fèin-shoidhnichte P-521 ECDSA.
- Bidh seirbheis a' chiad tòiseachaidh ag ath-ghineadh an teisteanais snakeoil
  gus am faigh gach inneal iuchair air leth seach a bhith a' roinn iuchair
  ìomhaigh an togail.
- Nuair a tha OpenSSH ann, chan eil air a chumail ach iuchair òstair P-521
  ECDSA; thèid iuchraichean òstair RSA, DSA agus Ed25519 a thoirt air falbh no
  an cur an àite.

## Na nach eil am pròiseact a' tagradh

Chan eil MyrddinOS an-dràsta a' dèanamh tagradh air:

- dearbhadh FIPS, aonta NCSC no teisteanas CIS;
- togail a ghabhas ath-ghineadh bit air bit;
- shims Secure Boot air an soidhneadh le Bilberry no sèine tòiseachaidh
  làn-shoidhnichte airson gach inneal;
- aonta Debian;
- gealltanas taice cinneasachaidh airson 1.0 (Afallon).

Chan eil làthaireachd phacaidean Debian, AppArmor, nftables no faidhle sysctl
na dearbhadh air na tagraidhean sin. Tha stòran soidhnichte, SBOM agus tùsachd
nam geataichean sgaoileidh a tha air am planadh ro sgaoileadh poblach le taic.

## A' dèanamh aithisg mu chùis tèarainteachd

Chan eil an ceangal tèarainteachd poblach beò fhathast. Ron sgaoileadh,
foillsichidh am pròiseact seòladh air a sgrùdadh leithid
`security@myrddinos.org` agus poileasaidh foillseachaidh a' còmhdach
farsaingeachd, targaidean freagairt, aithisgean crioptaichte, co-òrdanachadh
agus creideas.

Tha ciad aithisg fheumail a' toirt a-steach an tionndadh air a bheil buaidh, am
pàirt, cùis deuchainn a ghabhas ath-ghineadh agus a' bhuaidh. Na cuir a-steach
teisteasan, dàta luchd-ceachdaidh no dàta pearsanta treas-phàrtaidh. Tha
dearbhadh bun-bheachd as lugha agus an dearbh aithnichear togail nas fheumaile
na ceanglachan mòra.
