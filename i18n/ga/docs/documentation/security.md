# Slándáil agus príobháideacht

<p class="mrd-kicker">Réamhshocruithe, ráthaíochtaí agus teorainneacha</p>

Faigheann MyrddinOS próiseas slándála Debian 13 le hoidhreacht agus cuireann sé
réamhshocruithe táirge leis. Deighleann an leathanach seo an méid atá curtha i
bhfeidhm ón méid atá pleanáilte, ionas nach ndéanfaidh an tionscadal
ró-éileamh.

## Bonn agus nuashonruithe

- Debian 13 "trixie" cobhsaí, le `main`, `contrib`, `non-free` agus
  `non-free-firmware` cumraithe.
- Tá cartlann slándála Debian cumasaithe.
- Tá `unattended-upgrades` cumraithe d'fhoinsí slándála Debian.
- Mascálann hook APT MyrddinOS an tseirbhís `unattended-upgrade-shutdown`
  agus coinníonn sé uasghrádú tréimhsiúil cumasaithe, ionas nach féidir le
  seiceáil múchta atá ar feitheamh bac a chur ar Synaptic, ar an gCatalóg
  Aipeanna ná ar `apt-get` ar an deasc.
- Tá atosaigh uathoibríocha díchumasaithe. Rialaíonn úsáideoirí agus riarthóirí
  am an atosaigh.
- Taispeánann `needrestart` seirbhísí a dteastaíonn atosú uathu tar éis
  nuashonraithe.

## Rochtain agus seirbhísí

- Níl aon fhreastalaí OpenSSH in íomhá an deisce.
- Níl aon tseirbhís líonra réamhshocraithe ag éisteacht seachas gnáth-mDNS,
  NetworkManager agus stac priontála an deisce.
- Tá cuntas aoi LightDM díchumasaithe.
- Ní chumasaíonn preseed an tsuiteálaí logáil isteach mar root.
- Níl aon phasfhocal réamhshocraithe leabaithe sa preseed. Caithfidh suiteálacha
  neamhfhreastail hash áitiúil a sholáthar.
- Tá `sudo` ar fáil don chéad úsáideoir, mar is gnáth ar dheasc Debian.

## Réamhshocruithe eithne agus líonra

Socraíonn `/etc/sysctl.d/90-myrddinos-desktop.conf` réamhshocruithe deisce
coimeádacha:

- `kernel.kptr_restrict=1`, `kernel.dmesg_restrict=1`
- `kernel.yama.ptrace_scope=1`
- hardlinks, symlinks, FIFOanna agus gnáthchomhaid chosanta
- scagadh cúltreo agus fianáin SYN
- gan atreoruithe ICMP a ghlacadh ná a sheoladh

Is réamhshocruithe deisce iad seo, ní próifíl freastalaí cruaite. Is féidir le
forbróir a dteastaíonn `ptrace` uaidh an raon feidhme a ísliú go sealadach le
`sudo`.

## Príobháideacht an deisce

- Tá teiliméadracht, staidéir, Pocket, príomhshuíomhanna urraithe agus ábhar
  urraithe Firefox díchumasaithe de réir polasaí.
- Cuirtear bac ar fheabhsuithe AI Firefox trí pholasaí `AIControls`; tá Global
  Privacy Control agus Do Not Track cumasaithe.
- Úsáideann Firefox agus Thunderbird Béarla na Breataine mar réamhshocrú nuair
  nach bhfuil teanga roghnaithe pacáistithe, ní Béarla Mheiriceá riamh.
- Úsáideann LibreOffice logán, airgeadra agus patrún dáta an úsáideora mar
  réamhshocrú le Béarla na Breataine mar chúltaca.
- Níl aon ghníomhaire teiliméadrachta MyrddinOS, riachtanas cuntais ná
  spleáchas scamaill ann.
- Ní ghlactar páirt i `popularity-contest` Debian.

## Criptiú diosca, Secure Boot agus fachtóirí logála isteach

Cruthaíonn an suiteálaí réamhshocraithe leagan amach GPT UEFI amháin le
deighleog chórais EFI 1 GiB agus grúpa toirte LVM criptithe le LUKS2 ina bhfuil
root agus swap.

- Iarrann an suiteálaí an pasfhrása diosca. Níl aon phasfhocal tosaithe
  leabaithe sa preseed ná san ISO.
- Riarann leathanach **Slándáil agus aisghabháil** an fheidhmchláir fáilte an
  slabhra sínithe systemd-boot + UKI, clárú MOK, séalú TPM 2.0 PCR 0+7+11 agus
  an eochair aisghabhála.
- Fíoraítear fachtóirí logála isteach TOTP agus FIDO2 roghnacha sula
  ngníomhófar an stac PAM do LightDM agus do `xfce4-screensaver`.
- Má chláraítear eochair FIDO2 i LUKS2, baintear na sliotáin TPM2 agus
  phasfhrása agus teastaíonn teagmháil leis an eochair ag gach tosú. Fanann an
  eochair aisghabhála mar chúltaca éigeandála.
- Is RSA-4096 iad eochracha sínithe Secure Boot agus PCR. Níl ML-DSA inúsáidte
  do UEFI Secure Boot, do shim/MOK ná do TPM 2.0 ar chrua-earraí reatha. Ní
  úsáidtear ML-DSA-87 ach don CA TLS áitiúil.

## Réamhshocruithe deimhnithe agus eochracha óstaigh SSH

Gineann MyrddinOS eochracha freastalaí a chruthaítear go háitiúil ar an gcuar
NIST P-521 (`secp521r1`). Ní ghintear RSA ná Ed25519 mar réamhshocrú.

- Tá gineadóir deimhnithe Debian paisteáilte chun eochracha P-521 a chruthú le
  SHA-512.
- Gintear an deimhniú snakeoil réamhshocraithe in aghaidh na suiteála. Nuair a
  nochtann OpenSSL 3.5+ ML-DSA-87, tá eochair ábhair P-521 ag an deimhniú atá
  sínithe ag CA ML-DSA-87 áitiúil. Téann leaganacha níos sine de OpenSSL ar ais
  chuig deimhniú féin-shínithe P-521 ECDSA.
- Athghineann seirbhís ar an gcéad tosú an deimhniú snakeoil ionas go
  bhfaigheann gach meaisín eochair uathúil seachas eochair na híomhá tógála a
  roinnt.
- Nuair a bhíonn OpenSSH i láthair, ní choinnítear ach eochair óstaigh P-521
  ECDSA; baintear nó athsholáthraítear eochracha óstaigh RSA, DSA agus Ed25519.

## Cad nach n-éilíonn an tionscadal

Ní éilíonn MyrddinOS faoi láthair:

- bailíochtú FIPS, ceadú NCSC ná deimhniú CIS;
- tógálacha in-atáirgthe go giotán ar ghiotán;
- shims Secure Boot sínithe ag Bilberry ná slabhra tosaithe atá sínithe go
  hiomlán do gach meaisín;
- formhuiniú Debian;
- gealltanas tacaíochta táirgthe do 1.0 (Afallon).

Ní fianaise ar na héilimh sin iad láithreacht pacáistí Debian, AppArmor,
nftables nó comhad sysctl. Tá stóir shínithe, SBOM agus bunús pleanáilte mar
gheataí scaoilte roimh scaoileadh poiblí le tacaíocht.

## Tuairisciú saincheiste slándála

Níl an pointe teagmhála slándála poiblí beo fós. Roimh an scaoileadh, foilseoidh
an tionscadal seoladh faireacháin mar `security@myrddinos.org` agus polasaí
nochta a chlúdaíonn raon feidhme, spriocanna freagartha, tuairiscí criptithe,
comhordú agus creidiúint.

Sa chéad tuairisc, cuir an leagan atá buailte, an chomhpháirt, cás tástála
in-atáirgthe agus an tionchar san áireamh. Ná cuir dintiúirí, sonraí custaiméirí
ná sonraí pearsanta tríú páirtí san áireamh. Is fearr cruthúnas coincheapa íosta
agus an t-aitheantóir tógála beacht ná ceangaltán mór.
