# Getting started

<p class="mrd-kicker">From download to first boot</p>

This page walks through the expected MyrddinOS 1.0 installation path. The ISO is
still in final validation, so the download itself is not yet live; the steps
below describe what will happen when it is.

!!! warning "Pre-release"

    Do not install MyrddinOS 1.0 on a production machine yet. The default install
    path is UEFI-only and encrypts the disk. Back up your data first.

## Before you begin

- A 64-bit **amd64** computer with **UEFI** firmware. BIOS/legacy installation is
  not supported.
- A USB stick of at least **4 GB**; 8 GB or larger is recommended.
- A backup of everything on the target disk. Installation repartitions the disk.
- Internet access after installation for security updates and additional
  software.

## 1. Verify the image

Download the ISO and its `.sha256` file from the official locations listed on the
[Download page](../download.md). Verify the checksum before writing anything to
USB.

=== "Linux and macOS"

    ```sh
    sha256sum myrddinos-1.0-afallon-amd64.hybrid.iso
    ```

    On macOS you can use `shasum -a 256` instead.

=== "Windows PowerShell"

    ```powershell
    Get-FileHash .\myrddinos-1.0-afallon-amd64.hybrid.iso -Algorithm SHA256
    ```

Compare the output with the checksum published on the download page.

## 2. Write the image to USB

Use a tool that writes the ISO in raw/DD mode. On Windows, Rufus in DD mode or
Ventoy are suitable. On Linux or macOS, use `dd` and double-check the target
device first.

!!! danger "The wrong device will be erased"

    Confirm that the target is the USB stick, not an internal disk. Unplug other
    removable drives if you are unsure.

## 3. Boot the image

The ISO is a hybrid live image. The GRUB menu offers:

- **Install MyrddinOS** — the Debian Installer in live-installer mode. This is
  the default entry.
- **Try MyrddinOS** — the live XFCE desktop, useful for testing hardware and for
  recovery.

Secure Boot is supported through a signed systemd-boot + UKI chain with MOK
enrolment. The first Secure Boot setup may require one manual MOK Manager
reboot; the welcome app explains the flow after installation.

## 4. Install

The supported installer path is:

1. **UEFI-only GPT** disk layout with a 1 GiB EFI system partition.
2. A **LUKS2-encrypted LVM volume group** containing root and swap.
3. A disk passphrase chosen by you. No default password or bootstrap secret is
   embedded in the image.
4. A hostname generated in a safe `adjective-noun` form, prefilled and editable.
5. The first user account, with `sudo` available as is standard on a Debian
   desktop.

The full install/reboot/hardware matrix is still being validated for 1.0. If an
install fails, keep the installer logs and the exact image checksum.

## 5. First boot

The MyrddinOS Welcome application runs on first login. It asks for:

- primary and secondary language,
- home place,
- keyboard layout,
- desktop look and layout,
- localiser regions for wallpapers and cultural notes.

The desktop looks are, in order: **MyrddinOS** (green and copper, the default),
**Bilberry Developer**, **Windows 10 Blue** and **macOS (McOS)**. The Windows and
macOS options also switch the panel to the matching taskbar or dock layout.

The **Security and recovery** page is where you enrol the machine's security
features:

- TPM 2.0 sealing against the signed boot chain (PCR 0+7+11),
- a one-time recovery key that you must store safely,
- optional FIDO2 or TOTP login factors for LightDM and the XFCE screen locker.

If you enrol a FIDO2 key into LUKS2, it becomes required at every boot. Keep the
recovery key somewhere separate from the machine.

## 6. Find your way around

The panel layout can be changed at any time:

```sh
myrddinos-layout list
myrddinos-layout apply windows
myrddinos-layout apply macos
myrddinos-layout current
```

The wallpaper rotation follows your selected region by default. To change it:

```sh
myrddinos-wallpaper region wales
myrddinos-wallpaper regions wales,scotland
myrddinos-wallpaper all
```

The **MyrddinOS App Catalogue** is in the menu. It reads a curated package list,
shows licence filters and package details, queues installs, and keeps the summary
and recent apt/dpkg output inline. The **Security and Privacy** section includes
Proton VPN, Proton Pass and a ClamAV/rkhunter alternative to Malwarebytes.

## Everyday maintenance

- Debian security updates are applied by `unattended-upgrades`.
- Automatic reboots are disabled; you choose when to restart.
- `needrestart` reports services that need a restart after updates.
- Firefox telemetry, studies, sponsored content and AI enhancements are disabled
  by policy. Global Privacy Control and Do Not Track are enabled.
- There is no MyrddinOS telemetry agent, account requirement or cloud
  dependency.

## If something goes wrong

The live session is the recovery path: boot the USB, choose **Try MyrddinOS**,
and use the live desktop to inspect or repair the installed system. Keep the
installer logs and the image checksum with any bug report.

Security reports should follow the policy on the [Security and
privacy](security.md) page. Do not include credentials, customer data or
third-party personal data in a first report.
