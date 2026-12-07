# About MyrddinOS

<p class="mrd-kicker">Origins and motivation</p>

MyrddinOS is a Debian-compatible desktop operating system built for Britain and
Ireland. It takes Debian's stable, secure base and adds a considered product
surface: a familiar desktop, regional languages and landscapes, and defaults
that put privacy first.

The project is developed by **Bilberry Software Ltd**. Version 1.0 carries the
codename **Afallon**.

## Why another Linux desktop?

Most operating systems ask you to adapt to them. They assume a single language,
a single cultural frame and a cloud account at the centre of the experience.
MyrddinOS starts from the other direction.

We wanted a desktop that already feels familiar, that treats Welsh, Irish,
Gaelic, Breton and Basque as first-class choices, that changes its view with the
landscape outside, and that does not quietly collect data about the people using
it. We also wanted the engineering to stay legible: a small delta on Debian,
documented so that anyone can see what changed and why.

That is the motivation. Not a new kernel or a new package manager, but a better
first day for people in these islands who want a calm, capable Linux desktop.

## The name

> *Myrddin* is the Welsh name of Merlin. The epithet *Wyllt* means "the Wild";
> the OS name honours **Myrddin Wyllt — Merlin the Wild**.

The name comes from public-domain Welsh literary and mythological tradition. It
is a nod to the landscapes, languages and stories that shaped the project — not
a claim on any particular retelling of the legend.

## What MyrddinOS is — and is not

<div class="grid cards" markdown>

-   **A Debian-derived product**

    ---

    The kernel, package manager, ABI and security process come from Debian 13
    "trixie". MyrddinOS adds branding, defaults, installer profiles and desktop
    integration.

-   **A desktop with a point of view**

    ---

    XFCE 4.20 with complete Windows-like and macOS-like layouts, a curated
    wallpaper collection, regional language support and a first-boot welcome
    experience.

-   **Not a Debian fork**

    ---

    There is no forked libc, kernel or package manager. The delta is kept small
    and documented so that Debian's security work reaches users quickly.

-   **Not a locked-down appliance**

    ---

    You get the normal Debian package ecosystem, a terminal, `sudo` for the
    first user and the freedom to change the desktop. The defaults are opinionated;
    they are not a cage.

</div>

## What we believe

1. **Keep Debian as the foundation.** The kernel, package manager, ABI and
   security work stay upstream. MyrddinOS owns the product layer: branding,
   defaults, installer profiles and the desktop experience.
2. **One base, several products.** The same build tree is organised for desktop,
   developer and server use. The desktop is the active 1.0 target; the other
   profiles are documented stubs.
3. **Safe defaults, honest claims.** Use stable Debian, a focused package set,
   automatic security updates, encrypted installs and tested recovery. Do not
   claim certifications or approvals the project does not hold.
4. **No mandatory cloud or telemetry.** No account is required, no first-party
   telemetry is collected and no cloud service is needed to use the desktop.
   Privacy controls are on by default.
5. **Builds should be repeatable.** Builds run in a pinned Debian 13 container.
   Signed repositories, an SBOM and provenance are gates for a supported public
   release, not claims about today.
6. **The desktop is reversible.** Both layouts are complete profiles behind a
   command-line interface, so switching never requires a reinstall.

## Where the project is now

| Area | State |
| --- | --- |
| Debian 13 live-build configuration | Implemented |
| XFCE Windows-like and macOS-like layouts | Implemented and live-tested |
| Daily wallpaper rotation | Implemented and live-tested |
| 90-image, nine-region wallpaper pack | Implemented with attribution |
| First-boot welcome experience | Implemented and UI-tested |
| Branding, Plymouth, GRUB and ISO boot menus | Implemented and boot-tested |
| Installer | Starts; full install/reboot/hardware matrix pending |
| Signed repository, SBOM, reproducible CI | Planned |
| 1.0 (Afallon) public release | In final validation |

The project does not yet claim a production support commitment for 1.0. The
release process page describes the gates that must pass first.

## Who is behind it

MyrddinOS is a **Bilberry Software Ltd** project. The company owns the brand and
the build, and the website content is published under CC BY-SA 4.0 so that the
documentation can be reused and improved.

MyrddinOS is not endorsed by the Debian Project. Debian is a registered
trademark of Software in the Public Interest, Inc.

## Where to next

<div class="grid cards" markdown>

-   [:lucide-download: __Download and release status__](download.md)

    See the image details, current status and where the ISO will be published.

-   [:lucide-book-open: __Read the documentation__](documentation/index.md)

    Architecture, security, building, customisation and release process.

-   [:lucide-scale: __Licence and credits__](license.md)

    What is covered by CC BY-SA 4.0, what is not, and who contributed what.

-   [:lucide-camera: __Credits__](credits.md)

    Branding, photography, typography and the other assets used on this site.

</div>
