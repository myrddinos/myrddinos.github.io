# Tús a chur

<p class="mrd-kicker">Ón íoslódáil go dtí an chéad tosú</p>

Tugann an leathanach seo léargas ar an gcosán suiteála ionchasach do MyrddinOS
1.0. Tá an ISO fós i mbailíochtú deiridh, mar sin níl an íoslódáil féin beo
fós; cuireann na céimeanna thíos síos ar cad a tharlóidh nuair a bheidh sí.

!!! warning "Réamhscaoileadh"

    Ná suiteáil MyrddinOS 1.0 ar mheaisín táirgthe fós. Is é UEFI amháin an
    cosán suiteála réamhshocraithe agus criptíonn sé an diosca. Déan cúltaca de
    do shonraí ar dtús.

## Sula dtosaíonn tú

- Ríomhaire **amd64** 64-giotán le firmware **UEFI**. Ní thacaítear le suiteáil
  BIOS/oidhreachta.
- Méaróg USB de **4 GB** ar a laghad; moltar 8 GB nó níos mó.
- Cúltaca de gach rud ar an diosca sprice. Athdheighleann an tsuiteáil an
  diosca.
- Rochtain idirlín tar éis suiteála le haghaidh nuashonruithe slándála agus
  bogearraí breise.

## 1. Fíoraigh an íomhá

Íoslódáil an ISO agus a chomhad `.sha256` ó na suíomhanna oifigiúla atá
liostaithe ar an [leathanach Íoslódála](../download.md). Fíoraigh an tsuim
sheiceála sula scríobhfaidh tú aon rud chuig USB.

=== "Linux agus macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    Ar macOS is féidir leat `shasum -a 256` a úsáid ina ionad.

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

Cuir an t-aschur i gcomparáid leis an tsuim sheiceála atá foilsithe ar an
leathanach íoslódála.

## 2. Scríobh an íomhá chuig USB

Úsáid uirlis a scríobhann an ISO i mód amh/DD. Ar Windows, tá Rufus i mód DD nó
Ventoy oiriúnach. Ar Linux nó macOS, úsáid `dd` agus seiceáil an gléas sprice
faoi dhó ar dtús.

!!! danger "Scriosfar an gléas mícheart"

    Deimhnigh gurb é an mhéaróg USB an sprioc, ní diosca inmheánach. Díphlugáil
    tiomántáin iniomchuanta eile mura bhfuil tú cinnte.

## 3. Tosaigh an íomhá

Is íomhá bheo hibrideach é an ISO. Cuireann roghchlár GRUB na roghanna seo:

- **Suiteáil MyrddinOS** — Suiteálaí Debian i mód live-installer. Seo an
  iontráil réamhshocraithe.
- **Triail MyrddinOS** — an deasc XFCE beo, úsáideach chun crua-earraí a
  thástáil agus le haghaidh aisghabhála.

Tacaítear le Secure Boot trí shlabhra sínithe systemd-boot + UKI le clárú MOK.
B'fhéidir go mbeadh gá le hatosú láimhe amháin chuig MOK Manager don chéad socrú
Secure Boot; míníonn an feidhmchlár fáilte an sreabhadh tar éis suiteála.

## 4. Suiteáil

Is é seo a leanas an cosán suiteála le tacaíocht:

1. Leagan amach diosca **GPT UEFI amháin** le deighleog chórais EFI 1 GiB.
2. **Grúpa toirte LVM criptithe le LUKS2** ina bhfuil root agus swap.
3. Pasfhrása diosca a roghnaíonn tú féin. Níl aon phasfhocal réamhshocraithe
   ná rún tosaithe leabaithe san íomhá.
4. Ainm óstaigh ginte i bhfoirm shábháilte `adjective-noun`, réamhlíonta
   agus in eagar.
5. An chéad chuntas úsáideora, le `sudo` ar fáil mar is gnáth ar dheasc Debian.

Tá an mhaitrís iomlán suiteála/atosaigh/crua-earraí fós á bailíochtú do 1.0. Má
theipeann ar shuiteáil, coinnigh logaí an tsuiteálaí agus suim sheiceála bheacht
na híomhá.

## 5. An chéad tosú

Ritheann feidhmchlár Fáilte MyrddinOS ar an gcéad logáil isteach. Iarrann sé:

- an phríomhtheanga agus an dara teanga,
- an áit bhaile,
- leagan amach an mhéarchláir,
- cuma agus leagan amach an deisce,
- réigiúin logánaithe le haghaidh páipéar balla agus nótaí cultúrtha.

Is iad cumaí an deisce, in ord: **MyrddinOS** (glas agus copar, an
réamhshocrú), **Bilberry Developer**, **Windows 10 Blue** agus **macOS
(McOS)**. Athraíonn roghanna Windows agus macOS freisin an painéal go dtí an
leagan amach barra tasc nó doca comhoiriúnach.

Is ar leathanach **Slándáil agus aisghabháil** a chláraíonn tú gnéithe slándála
an mheaisín:

- séalú TPM 2.0 i gcoinne an tslabhra tosaithe shínithe (PCR 0+7+11),
- eochair aisghabhála aonuaire nach mór duit a stóráil go sábháilte,
- fachtóirí logála isteach FIDO2 nó TOTP roghnacha do LightDM agus do ghlais
  scáileáin XFCE.

Má chláraíonn tú eochair FIDO2 i LUKS2, beidh sí ag teastáil ag gach tosú.
Coinnigh an eochair aisghabhála in áit ar leith ón meaisín.

## 6. Déan do bhealach timpeall

Is féidir leagan amach an phainéil a athrú am ar bith:

```sh
myrddinos-layout list
myrddinos-layout apply windows
myrddinos-layout apply macos
myrddinos-layout current
```

Leanann rothlú na bpáipéar balla do réigiún roghnaithe mar réamhshocrú. Chun é
a athrú:

```sh
myrddinos-wallpaper region wales
myrddinos-wallpaper regions wales,scotland
myrddinos-wallpaper all
```

Tá **Catalóg Aipeanna MyrddinOS** sa roghchlár. Léann sí liosta pacáistí
coimeádaithe, taispeánann sí scagairí ceadúnais agus sonraí pacáistí, cuireann
sí suiteálacha sa scuaine, agus coinníonn sí an achoimre agus aschur apt/dpkg le
déanaí inlíne. Cuimsíonn an chuid **Slándáil agus príobháideacht** Proton VPN,
Proton Pass agus malartach ClamAV/rkhunter do Malwarebytes.

## Cothabháil laethúil

- Cuireann `unattended-upgrades` nuashonruithe slándála Debian i bhfeidhm.
- Tá atosaigh uathoibríocha díchumasaithe; roghnaíonn tú cathain a atosóidh tú.
- Tuairiscíonn `needrestart` seirbhísí a dteastaíonn atosú uathu tar éis
  nuashonruithe.
- Tá teiliméadracht, staidéir, ábhar urraithe agus feabhsuithe AI Firefox
  díchumasaithe de réir polasaí. Tá Global Privacy Control agus Do Not Track
  cumasaithe.
- Níl aon ghníomhaire teiliméadrachta MyrddinOS, riachtanas cuntais ná
  spleáchas scamaill ann.

## Má théann rud éigin mícheart

Is é an seisiún beo an cosán aisghabhála: tosaigh an USB, roghnaigh **Triail
MyrddinOS**, agus úsáid an deasc beo chun an córas suiteáilte a iniúchadh nó a
dheisiú. Coinnigh logaí an tsuiteálaí agus suim sheiceála na híomhá le haon
tuairisc fabht.

Ba chóir do thuairiscí slándála an polasaí ar an leathanach [Slándáil agus
príobháideacht](security.md) a leanúint. Ná cuir dintiúirí, sonraí custaiméirí ná
sonraí pearsanta tríú páirtí san áireamh i gcéad tuairisc.
