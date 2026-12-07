# Building the image

<p class="mrd-kicker">Reproducible build workflow</p>

MyrddinOS is built with Debian `live-build` inside a pinned Debian 13 container.
Do not build the ISO directly on Windows; the container is the supported
toolchain and keeps the result independent of the host distribution.

## Prerequisites

- Docker Desktop (running) or Podman with a Linux container engine.
- Git.
- About **25 GB free disk space** for a clean build, plus the repository and
  wallpapers.
- 8 GB RAM and 4 CPUs recommended.
- Network access to `deb.debian.org` and `security.debian.org`.

On Windows, enable Docker Desktop's WSL 2 backend. The PowerShell wrapper exports
the **committed** tree (`git archive HEAD`) into a native Docker volume and
builds there. NTFS bind mounts do not provide the filesystem semantics
debootstrap needs and fail while extracting packages. Commit changes before
running a Windows build; uncommitted files are not included.

## Quick start

From the repository root:

```powershell
# Windows PowerShell
.\build\build.ps1 build
```

```sh
# Linux or WSL
make build
# or
./build/build.sh build
```

The first run builds the toolchain image, then bootstraps Debian and assembles
the ISO. Expect 20–60 minutes depending on network and disk speed.

Output:

```text
myrddinos-1.0-afallon-amd64.hybrid.iso
```

`live-build` writes the image to the repository root. The ISO contains:

- a live XFCE desktop session;
- the Debian Installer in live-installer mode;
- a **UEFI-only** boot path (BIOS/legacy installation is deliberately removed);
- the MyrddinOS packages, branding, wallpapers and first-boot defaults;
- the LUKS2/LVM/UKI/Secure Boot tooling used by the welcome security page.

## Targets

| Command | Action |
| --- | --- |
| `.\build\build.ps1 config` / `make config` | Generate live-build configuration only |
| `.\build\build.ps1 build` / `make build` | Configure and build the ISO |
| `.\build\build.ps1 shell` / `make shell` | Interactive Debian 13 build shell |
| `.\build\build.ps1 clean` / `make clean` | Remove live-build state and generated images |
| `make verify` | Repository, text-file, XML, JSON and wallpaper metadata checks |
| `make test` | Layout and wallpaper CLI tests |
| `make sheets` | Wallpaper QA contact sheets from harvested candidates |
| `make wallpapers` | Re-download the selected wallpaper pack and attribution |

`make` requires a POSIX shell. On Windows, either use the PowerShell wrapper or
run the Makefile in WSL. The PowerShell wrapper is the primary Windows path.

## What the wrapper does

1. Builds `build/Dockerfile` as `myrddinos/build:13` from `debian:13-slim`.
2. On Windows, cleans the `myrddinos-build-13` Docker volume and extracts
   `git archive HEAD` into it; on Linux it bind-mounts the working tree.
3. Adds `CAP_SYS_ADMIN` for live-build's chroot operations.
4. Executes `./auto/build` (or the requested action).
5. After a successful Windows build, copies the ISO and checksum back to the
   repository root.

If your engine cannot perform live-build's mounts with `SYS_ADMIN`, use:

```powershell
$env:MYRDDINOS_PRIVILEGED = "1"
.\build\build.ps1 build
```

```sh
MYRDDINOS_PRIVILEGED=1 ./build/build.sh build
```

`--privileged` is a fallback, not the default. Prefer fixing the container
engine's capability configuration.

## Build layout

```text
auto/config          live-build options (distribution, mirrors, ISO identity)
auto/build           `lb build noauto`
auto/clean           `lb clean noauto --purge`
config/package-lists active package manifests
config/includes.chroot files installed into the live root
config/hooks/normal  chroot hooks, run in filename order
config/preseed       Debian Installer preseed profile
build/Dockerfile     Debian 13 toolchain
```

Generated live-build state (`config/binary`, `config/chroot`,
`config/bootstrap`, `config/rootfs`) and ISO artefacts are git-ignored. Do not
commit install media to the repository; publish releases separately.

## Before you publish a build

A successful ISO build is not a release. Run the repository checks and the
desktop tests, then validate the image on real and virtual hardware. The release
process page lists the gates that must pass, including the install matrix,
signed artefacts, SBOM and provenance.
