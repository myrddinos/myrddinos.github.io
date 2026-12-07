# Diogeledh ha prenter

<p class="mrd-kicker">Settys, gwaransek ha finyow</p>

MyrddinOS a dhegemmer process diogeledh Debian 13 hag a geworr settys
produkt. An folen ma a dheberth an pyth yw kowlwrys dhyworth an pyth yw
towlys, ma na wul an provyans gormod a omglemm.

## Sylfa ha nowedhyansow

- Debian 13 "trixie" sad, gans `main`, `contrib`, `non-free` ha
  `non-free-firmware` konfigurys.
- Gwithva diogeledh Debian yw byw.
- `unattended-upgrades` yw konfigurys rag oryjynow diogeledh Debian.
- Hok APT MyrddinOS a wra mask dhe'n wastoneth `unattended-upgrade-shutdown`
  hag a with ugradys periodik byw, may na allo hwithrans shutdown ow kortos
  lettya Synaptic, an Katalog App po `apt-get` war an desktop.
- Daswelesow awtomatek yw diweythys. Devnydhyer ha menystroryon a dhewis
  prys dasweles.
- `needrestart` a dhiskwedh gastonethow a's teves edhom a dhasweles wosa
  nowedhyans.

## Hedhas ha gastonethow

- Nyns eus servyer OpenSSH y'n imach desktop.
- Nyns eus gastoneth kesrosweyth ow koslowes dre dhefowt dres an mDNS,
  NetworkManager ha bern pryntya normal an desktop.
- Akont gwester LightDM yw diweythys.
- Ynsela gwreydhenn nyns yw bywhes gans preseed an installyer.
- Nyns eus ger-tremen dre dhefowt kudhys y'n preseed. Installyansow heb
  attendyans a dal provi hash leel.
- `sudo` yw kavadow dhe'n kynsa devnydhyer, kepar dell yw standard rag
  desktop Debian.

## Settys pennaghen ha kesrosweyth

`/etc/sysctl.d/90-myrddinos-desktop.conf` a worr settys desktop konservatyf:

- `kernel.kptr_restrict=1`, `kernel.dmesg_restrict=1`
- `kernel.yama.ptrace_scope=1`
- hardlinks, symlinks, FIFOs ha restrennow normal gwithys
- filtra fordh-dhasweles ha cookies SYN
- heb degemeres po danvon dhaswelesow ICMP

Settys desktop yw an re ma, a-der profil servyer kales. Displegyer a's teves
edhom a `ptrace` a yll iselhe an scope dres termyn gans `sudo`.

## Prenter an desktop

- Telemetreg Firefox, studhyansow, Pocket, gwiasvaow penn skoedhys ha dalgh
  skoedhys yw diweythys dre bolisi.
- Gwelleansow AI Firefox yw lettyes dre bolisi `AIControls`; Global Privacy
  Control ha Do Not Track yw byw.
- Firefox ha Thunderbird a dheu dhe Sowsnek Bretennek dre dhefowt pan na vo
  yeth dhewisys pakkys, bythkweth Sowsnek SU.
- LibreOffice a dheu dhe leel, mona ha patron dydh an devnydhyer dre dhefowt
  gans fallback Sowsnek Bretennek.
- Nyns eus ajent telemetreg MyrddinOS, edhom a akont na dependens a cloud.
- Nyns eus kevro y'n `popularity-contest` Debian.

## Enkryptya disk, Secure Boot ha faktorow ynsela

An installyer dre dhefowt a wra desedhans UEFI hepken GPT gans rann system
EFI a 1 GiB ha bagas volum LVM enkryptys gans LUKS2 a syns gwreydhenn ha swap.

- An installyer a wovyn rag geryow-tremen an disk. Nyns eus ger-tremen
  bootstrap kudhys y'n preseed po'n ISO.
- Folen **Diogeledh ha quilheans** an app dynnargh a venystr an gadon sineys
  systemd-boot + UKI, rollyans MOK, sela TPM 2.0 PCR 0+7+11 ha'n alhwedh
  quilheans.
- Faktorow ynsela TOTP ha FIDO2 opcyonal yw gwersys kyns an bern PAM dhe vos
  bywhes rag LightDM ha `xfce4-screensaver`.
- Mar kwrello alhwedh FIDO2 bos rollys yn LUKS2, an slotys TPM2 ha
  geryow-tremen yw removys hag yma edhom a dava war an alhwedh orth pub bout.
  An alhwedh quilheans a drig an fallback rag goredhom.
- Alhwedhow sineys Secure Boot ha PCR yw RSA-4096. Ny yllir devnydhya ML-DSA
  rag UEFI Secure Boot, shim/MOK po TPM 2.0 war gedhwel a-lemmyn. ML-DSA-87
  yw devnydhys yn unnik rag an CA TLS leel.

## Settys certyfikat ha host-alhwedh SSH

MyrddinOS a genn alhwedhow servyer gwrys y'n le war an grommen NIST P-521
(`secp521r1`). RSA hag Ed25519 nyns yns i gennys dre dhefowt.

- Generator certyfikat Debian yw patchys dhe wruthyl alhwedhow P-521 gans
  SHA-512.
- An certyfikat snakeoil dre dhefowt yw gennys pub installyans. Pan vo
  OpenSSL 3.5+ ow tiskwedhes ML-DSA-87, an certyfikat a's teves alhwedh
  sugjekt P-521 sineys gans CA ML-DSA-87 leel. Versyonow OpenSSL kottha a
  dheu dhe certyfikat om-sineys P-521 ECDSA.
- Gastoneth an kynsa bout a dhasgenn an certyfikat snakeoil may keffo pub
  jynn alhwedh unnik a-der kevrenna alhwedh an imach drehevel.
- Pan vo OpenSSH present, ny wrir gwitha marnas host-alhwedh P-521 ECDSA;
  host-alhwedhow RSA, DSA hag Ed25519 yw removys po kemmerys le.

## Pyth na wul an provyans omglemm anodho

MyrddinOS ny wra omglemm a-lemmyn a:

- valsya FIPS, approvans NCSC po certyfygans CIS;
- drehevyansow a yll bos daswrys bit dhe bit;
- shims Secure Boot sineys gans Bilberry po kadon bout sineys yn kowal rag
  pub jynn;
- approvans Debian;
- omgemmeryans skoodhya produyans rag 1.0 (Afallon).

Bosva pakasow Debian, AppArmor, nftables po restren sysctl nyns yw prov a'n
omglemmow na. Repodorys sineys, SBOM ha provenyans yw yetys dylans towlys kyns
dylans poblek skoodhys.

## Derivas kudyn diogeledh

An kestav diogeledh poblek nyns yw byw hwath. Kyns dylans, an provyans a
wra dyllo chardh kestav gorwelys kepar ha `security@myrddinos.org` ha polisi
diskwedhes a gudh scope, medrasow gorthyp, derivadow enkryptys, kesordenans
ha kredys.

Kynsa derivas dhe les a syns an versyon dottyes, an komponent, kas prevyans a
yll bos daswrys ha'n effeyth. Na guntellewgh kredensyals, data kustomer po
data personel tredhynsi parti. Prov minimal a goncept ha'n identifier drehevel
poran yw moy dhe les es stagell vras.
