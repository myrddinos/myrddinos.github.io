---
description: Download information and release status for MyrddinOS 1.0 (Afallon).
hide:
  - toc
---

# Download MyrddinOS

<p class="mrd-kicker">Release status</p>

!!! warning "The 1.0 image is not publicly available yet"

    MyrddinOS 1.0 (Afallon) is in final validation. The table and instructions
    below show what will be published and how to verify it. No download links
    are live at this time.

    Do not download MyrddinOS from third-party mirror sites. When the release is
    ready, the only authoritative locations will be this page and the official
    MyrddinOS GitHub organisation.

## Current release

| Item | Detail |
| --- | --- |
| Release | MyrddinOS 1.0 (Afallon) |
| Base | Debian 13 "trixie" |
| Architecture | amd64 |
| Image | `myrddinos-1.0-afallon-amd64.hybrid.iso` |
| Approximate size | 3.2 GB |
| Checksum | `myrddinos-1.0-afallon-amd64.hybrid.iso.sha256` |
| Status | **In final validation — not yet available** |

## Where the ISO will be published

When the release gates pass, the image and its checksum will appear in these
places, in this order:

1. **This page** at `https://www.myrddinos.org/download/`.
2. **GitHub Releases** in the [MyrddinOS organisation](https://github.com/myrddinos).
3. **Announced mirrors**, with checksums published separately from the image so
   that a compromised mirror cannot silently replace both.

The release will include an SHA-256 checksum. Signed checksums, an SBOM and
provenance attestations are planned release gates before a supported public
release.

## Verify before you install

Always verify the downloaded image before writing it to a USB device. Compare the
output with the published `.sha256` file.

=== "Linux and macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    On macOS, `shasum -a 256` is also available:

    ```sh
    shasum -a 256 myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

    Compare the `Hash` value with the checksum published on this page. Do not
    rely on the file name alone.

## Write the image to USB

!!! danger "Check the target device twice"

    Writing to the wrong device destroys data. Confirm the target is the USB
    stick, not an internal disk, before running any command.

=== "Windows"

    Use [Rufus](https://rufus.ie/) in DD mode or [Ventoy](https://www.ventoy.net/)
    to write the hybrid ISO to a USB stick of at least 4 GB (8 GB recommended).

=== "Linux"

    ```sh
    lsblk
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/sdX bs=4M status=progress oflag=sync
    ```

    Replace `/dev/sdX` with the whole USB device, not a partition such as
    `/dev/sdX1`.

=== "macOS"

    ```sh
    diskutil list
    sudo dd if=myrddinos-1.0-afallon-amd64.hybrid.iso of=/dev/rdiskN bs=4m
    ```

    Replace `/dev/rdiskN` with the raw whole-disk device. Use `diskutil unmountDisk`
    first if macOS has mounted any volumes from the stick.

## What to expect

MyrddinOS ships as a live image with the Debian Installer as the default boot
entry. The live XFCE desktop remains one keypress away, so you can try the
desktop before installing or use it for recovery.

- The supported install path is **UEFI-only**, with a GPT layout and a 1 GiB
  EFI system partition. BIOS/legacy installation is deliberately not supported.
- The default layout creates a **LUKS2-encrypted LVM volume group** containing
  root and swap. The installer asks you for the disk passphrase; no default
  password is embedded in the image.
- On first boot, the welcome app asks for primary and secondary language, home
  place, keyboard, desktop look and localiser regions.
- The **Security and recovery** page can enrol TPM 2.0 against the signed
  systemd-boot + UKI chain, generate a one-time recovery key, and add an optional
  FIDO2 key or TOTP authenticator.
- Daily wallpaper rotation, language preferences and desktop layouts can all be
  changed later without reinstalling.

## System requirements

- A 64-bit **amd64** computer with **UEFI** firmware.
- A USB stick of at least **4 GB**; 8 GB or larger is recommended.
- A backup of any data on the target disk. Installation repartitions the disk.
- Internet access after installation for security updates and additional
  software.

## While you wait

<div class="grid cards" markdown>

-   [:lucide-book-open: __Read the documentation__](documentation/index.md)

    Architecture, security defaults, build process and customisation.

-   [:lucide-shield-check: __Security and privacy__](documentation/security.md)

    What the 1.0 defaults implement, and what the project does not claim.

-   [:lucide-git-branch: __Follow the project__](https://github.com/myrddinos)

    Release announcements and repository activity will appear in the MyrddinOS
    GitHub organisation.

</div>
