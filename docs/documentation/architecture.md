# Architecture

<p class="mrd-kicker">Product and build architecture</p>

MyrddinOS is a **Debian-derived product platform**, not a Debian fork. The
architecture deliberately keeps the upstream package ecosystem, security process
and ABI while owning the brand, defaults, installer profile, desktop experience
and release pipeline.

## Product identity

| Item | Value |
| --- | --- |
| Name | MyrddinOS |
| Release | 1.0 |
| Codename | Afallon |
| Base | Debian 13 "trixie" |
| Desktop | XFCE 4.20 |
| Init | systemd |
| Primary architecture | amd64 |
| Planned architecture | arm64 |
| ISO name | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| ISO volume label | `MYRDDINOS_1_0_AFALLON` |

`Myrddin` is the Welsh name of Merlin. `Myrddin Wyllt` means "Merlin the Wild";
that is the figure the name honours. The product is a UK-focused,
Debian-compatible desktop with a strong default security posture and a
deliberately small delta.

## Design rules

1. **Keep the substrate upstream.** The kernel, glibc and package manager are
   Debian's. MyrddinOS changes the product layer: branding, defaults, installer
   profiles, firmware enablement, security policy and first-party products.
2. **One base, several products.** The same build tree is organised for desktop,
   developer and server use. The desktop is the active 1.0 target; the other
   profiles are documented stubs.
3. **Safe defaults, honest claims.** Use stable Debian, a focused package set,
   automatic security updates, encrypted installs and tested recovery. Do not
   claim FIPS, NCSC approval or CIS compliance.
4. **No mandatory cloud or telemetry.** No account is required, no first-party
   telemetry is collected and no cloud service is needed to use the desktop.
   Firefox telemetry and studies are disabled by policy.
5. **Builds should be repeatable.** Builds run in a pinned Debian 13 container.
   Signed repositories, an SBOM and provenance are gates for a supported public
   release, not claims about today.
6. **The desktop is reversible.** Both layouts are complete profiles behind a
   command-line interface, so switching never requires a reinstall.

## Build pipeline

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

The build host is not the product. `build/build.sh` and `build/build.ps1` wrap
the container; `auto/config`, `auto/build` and `auto/clean` are the live-build
entry points.

## Desktop stack

| Layer | Choice | Why |
| --- | --- | --- |
| Display manager | LightDM + GTK greeter | Standard Debian/XFCE, light, themeable |
| Session | XFCE 4.20 | Lightweight, familiar, report recommendation |
| Window manager | XFWM4 with Arc-Dark | Compositing, snap/tile, consistent theme |
| Panel | XFCE panel, two profiles | Windows-like and macOS-like, no forked shell |
| Launcher | Whisker Menu | Searchable, familiar, XFCE-native |
| Theme base | Arc-Dark + Papirus-Dark | Complete, packaged in Debian, coherent |
| Fonts | Inter UI, JetBrains Mono, Noto fallback | Readable and packaged in Debian |
| Audio | PipeWire + WirePlumber | Current Debian desktop stack |
| Network | NetworkManager | Desktop Wi-Fi, VPN and applet support |
| Printing | CUPS + system-config-printer | Daily-driver requirement |
| Updates | unattended-upgrades (security) | Automatic security maintenance |

Two complete panel profiles live in
`config/includes.chroot/usr/share/myrddinos/layouts/`:

- `windows` — bottom taskbar, Whisker menu, quick launchers, task list.
- `macos` — top status bar, workspace pager, centred always-visible bottom dock.

The installed default is `windows`. `myrddinos-layout` copies the selected
profile into the user's XFCE configuration, sets the window-button layout and
restarts the panel. The Go/Fyne welcome app is a separate repository and calls
this CLI.

## Profiles

MyrddinOS is structured around one common substrate with separate manifests:

| Profile | State | Purpose |
| --- | --- | --- |
| Desktop | Active for 1.0 | Normal-user XFCE desktop |
| Developer | Documented stub | IDE/toolchain and developer defaults |
| Server | Documented stub | Headless service profile |

The desktop image is the first release target. The developer and server profiles
are present in the build tree so that the substrate does not have to be
re-architected when they become active.

## Wallpaper system

- 90 photographs, ten from each of England, Wales, Scotland, Northern Ireland,
  the Republic of Ireland, Cornwall, the Isle of Man, Brittany and the Basque
  Country, plus targeted national-day photographs.
- Stored as region folders under
  `/usr/share/backgrounds/myrddinos/<region>/`.
- 3840×2160 JPEG, centre-cropped from Wikimedia Commons originals, with
  attribution and a machine-readable manifest.
- `localiser-highlights` owns the displayed wallpaper. It selects the day's
  image from a 366-day schedule, applies it, then adds the place description,
  quotes and any modern national-day or public-holiday note.
- Selection is deterministic: a per-machine shuffled playlist per region,
  indexed by the local date. The same day gives the same image after a reboot,
  and a missed timer does not desynchronise the rotation.

## Release identity and support boundary

The product version is independent of the Debian base version. Point releases
(`1.0.1`, `1.0.2`) cover rebuilt media or installer fixes. A new Debian base
becomes a new MyrddinOS minor or major release with a documented upgrade path;
the base is never silently moved under an existing version.

Debian provides the package ecosystem and security process. MyrddinOS provides
the product surface and release validation. Upstream Debian documentation
remains authoritative for individual packages.
