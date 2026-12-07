---
description: "Eolas íoslódála agus stádas scaoilte do MyrddinOS 1.0 (Afallon)."
hide:
  - toc
---

# Íoslódáil MyrddinOS

<p class="mrd-kicker">Stádas an scaoilte</p>

!!! warning "Níl an íomhá 1.0 ar fáil go poiblí fós"

    Tá MyrddinOS 1.0 (Afallon) i mbailíochtú deiridh. Taispeánann an tábla agus
    na treoracha thíos cad a fhoilseofar agus conas é a fhíorú. Níl aon naisc
    íoslódála beo faoi láthair.

    Ná híoslódáil MyrddinOS ó shuíomhanna scátháin tríú páirtí. Nuair a bheidh
    an scaoileadh réidh, ní bheidh ach an leathanach seo agus eagraíocht
    oifigiúil MyrddinOS ar GitHub ina n-áiteanna údarásacha.

## An scaoileadh reatha

| Mír | Sonra |
| --- | --- |
| Scaoileadh | MyrddinOS 1.0 (Afallon) |
| Bonn | Debian 13 "trixie" |
| Ailtireacht | amd64 |
| Íomhá | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Méid neasach | 3.2 GB |
| Suim sheiceála | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Stádas | **I mbailíochtú deiridh — gan a bheith ar fáil fós** |

## Cá bhfoilseofar an ISO

Nuair a bheidh geataí an scaoilte rite, beidh an íomhá agus a suim sheiceála le
feiceáil sna háiteanna seo, san ord seo:

1. **An leathanach seo** ag `https://www.myrddinos.org/download/`.
2. **GitHub Releases** in [eagraíocht MyrddinOS](https://github.com/myrddinos).
3. **Scátháin fhógartha**, agus na suimeanna seiceála foilsithe ar leithligh
   ón íomhá ionas nach féidir le scáthán atá i mbaol an dá rud a athsholáthar
   go ciúin.

Beidh suim sheiceála SHA-256 san áireamh sa scaoileadh. Tá suimeanna seiceála
sínithe, SBOM agus deimhnithe bunúis pleanáilte mar gheataí scaoilte roimh
scaoileadh poiblí le tacaíocht.

## Fíoraigh sula suiteálann tú

Fíoraigh an íomhá íoslódála i gcónaí sula scríobhann tú chuig gléas USB í.
Cuir an t-aschur i gcomparáid leis an gcomhad `.sha256` foilsithe.

=== "Linux agus macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    Ar macOS, tá `shasum -a 256` ar fáil freisin:

    ```sh
    shasum -a 256 myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

    Cuir an luach `Hash` i gcomparáid leis an tsuim sheiceála atá foilsithe ar
    an leathanach seo. Ná bí ag brath ar ainm an chomhaid amháin.

## Scríobh an íomhá chuig USB

!!! danger "Seiceáil an gléas sprice faoi dhó"

    Scriosfaidh scríobh chuig an ngléas mícheart sonraí. Deimhnigh gurb é an
    mhéaróg USB an sprioc, ní diosca inmheánach, sula rithfidh tú aon ordú.

=== "Windows"

    Úsáid [Rufus](https://rufus.ie/) i mód DD nó [Ventoy](https://www.ventoy.net/)
    chun an ISO hibrideach a scríobh chuig méaróg USB de 4 GB ar a laghad
    (moltar 8 GB).

=== "Linux"

    ```sh
    lsblk
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
    ```

    Cuir an gléas USB iomlán in ionad `/dev/sdX`, ní deighleog mar
    `/dev/sdX1`.

=== "macOS"

    ```sh
    diskutil list
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/rdiskN bs=4m
    ```

    Cuir an gléas diosca iomlán amh in ionad `/dev/rdiskN`. Úsáid
    `diskutil unmountDisk` ar dtús má tá aon toirt feistithe ag macOS ón
    méaróg.

## Cad a bhfuiltear ag súil leis

Seoltar MyrddinOS mar íomhá bheo le Suiteálaí Debian mar an iontráil
tosaithe réamhshocraithe. Níl an deasc XFCE beo ach brú eochair amháin uait,
ionas gur féidir leat an deasc a thriail roimh shuiteáil nó é a úsáid le
haghaidh aisghabhála.

- Is é an cosán suiteála le tacaíocht **UEFI amháin**, le leagan amach GPT
  agus deighleog chórais EFI 1 GiB. Ní thacaítear le suiteáil
  BIOS/oidhreachta d'aon ghnó.
- Cruthaíonn an leagan amach réamhshocraithe **grúpa toirte LVM criptithe le
  LUKS2** ina bhfuil root agus swap. Iarrann an suiteálaí an pasfhrása diosca
  ort; níl aon phasfhocal réamhshocraithe leabaithe san íomhá.
- Ar an gcéad tosú, iarrann an feidhmchlár fáilte an phríomhtheanga agus an
  dara teanga, an áit bhaile, an méarchlár, cuma an deisce agus réigiúin
  logánaithe.
- Is féidir le leathanach **Slándáil agus aisghabháil** TPM 2.0 a chlárú i
  gcoinne an tslabhra sínithe systemd-boot + UKI, eochair aisghabhála aonuaire
  a ghiniúint, agus eochair FIDO2 roghnach nó fíordheimhneoir TOTP a chur leis.
- Is féidir rothlú laethúil páipéar balla, roghanna teanga agus leagan amach an
  deisce a athrú níos déanaí gan athshuiteáil.

## Riachtanais chórais

- Ríomhaire **amd64** 64-giotán le firmware **UEFI**.
- Méaróg USB de **4 GB** ar a laghad; moltar 8 GB nó níos mó.
- Cúltaca d'aon sonraí ar an diosca sprice. Athdheighleann an tsuiteáil an
  diosca.
- Rochtain idirlín tar éis suiteála le haghaidh nuashonruithe slándála agus
  bogearraí breise.

## Agus tú ag fanacht

<div class="grid cards" markdown>

-   [:lucide-book-open: __Léigh an doiciméadú__](documentation/index.md)

    Ailtireacht, réamhshocruithe slándála, próiseas tógála agus saincheapadh.

-   [:lucide-shield-check: __Slándáil agus príobháideacht__](documentation/security.md)

    Cad a chuireann réamhshocruithe 1.0 i bhfeidhm, agus cad nach n-éilíonn an
    tionscadal.

-   [:lucide-git-branch: __Lean an tionscadal__](https://github.com/myrddinos)

    Beidh fógraí scaoilte agus gníomhaíocht an stóir le feiceáil in eagraíocht
    MyrddinOS ar GitHub.

</div>
