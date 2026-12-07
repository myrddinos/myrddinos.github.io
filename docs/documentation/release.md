# Release process

<p class="mrd-kicker">Versioning, gates and artefacts</p>

MyrddinOS uses a product version plus a codename, independent of the Debian base
version:

```text
MyrddinOS 1.0 (Afallon)
Base: Debian 13 "trixie"
```

## Versioning

`/etc/os-release` carries the product identity:

```text
NAME="MyrddinOS"
VERSION="1.0 (Afallon)"
VERSION_ID="1.0"
VERSION_CODENAME=afallon
ID=myrddinos
ID_LIKE=debian
DEBIAN_CODENAME=trixie
```

Point releases (`1.0.1`, `1.0.2`) cover rebuilt media or installer fixes that do
not change the product train. A new Debian base becomes a new MyrddinOS minor or
major release with a documented upgrade path. The base is never silently moved
under an existing version.

## Artefacts

| Artefact | Naming |
| --- | --- |
| Hybrid ISO | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Checksum | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Signature | Detached signature once signing keys exist |
| SBOM | CycloneDX or SPDX per release |
| Provenance | SLSA-style attestation per release |
| Release notes | Supported hardware, known issues, package delta |

The ISO volume label is `MYRDDINOS_1_0_AFALLON`.

## Release gates

A successful build is not a release. The following gates apply before a public
supported release.

### Before the build

- [ ] `make verify` passes.
- [ ] `python scripts/wallpapers.py verify` reports 90 images at 3840×2160.
- [ ] `wallpapers/ATTRIBUTION.md` and `MANIFEST.json` are current.
- [ ] `os-release`, `lsb-release`, `issue`, `motd`, `auto/config` and the
      documentation agree on the version and codename.
- [ ] Package lists resolve against Debian 13, with no silent removals.
- [ ] The preseed contains no default password or secret.
- [ ] The previous supported build's upgrade path is documented.

### Build and test

- [ ] Clean build in the pinned Debian 13 container.
- [ ] Boot the live session on UEFI.
- [ ] Install on UEFI, with and without a separate `/home`.
- [ ] Test the default UEFI-only LUKS2 install, first-boot passphrase, TPM
      enrolment, recovery-key backup and Secure Boot/MOK flow.
- [ ] Test TOTP and FIDO2 login on LightDM and the XFCE screen locker, and the
      mandatory FIDO2 boot-unlock mode.
- [ ] Test Wi-Fi, Ethernet, audio, suspend/resume, printing and Bluetooth on the
      release hardware matrix.
- [ ] Test both XFCE layouts and the wallpaper region filter.
- [ ] Test `apt update`, `unattended-upgrades --dry-run` and a security update.
- [ ] Test LightDM, Plymouth and GRUB rendering.
- [ ] Record hardware models, firmware versions and results.

### Publish

- [ ] Generate SHA-256 checksums.
- [ ] Generate SBOM and provenance.
- [ ] Sign the ISO, checksums and repository metadata.
- [ ] Publish release notes and the support matrix.
- [ ] Publish the source and build instructions.
- [ ] Announce the support window and end-of-life date.

## Current position

MyrddinOS 1.0 (Afallon) is **in final validation**. The customisation tree and
first ISO build are complete; the image boots to an XFCE live desktop with
MyrddinOS branding, both layouts switch live, and the wallpaper rotation works.

The full install/reboot/hardware matrix, signed repository, SBOM and provenance
pipeline are still outstanding. Until those gates pass, 1.0 is a pre-release and
no production support commitment is offered.

The [Download page](../download.md) is the authoritative place for release
availability and image details.
