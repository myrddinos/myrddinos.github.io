---
title: Documentation
description: "Technical documentation for MyrddinOS 1.0 (Afallon): getting started, architecture, security, building, customisation and release process."
---

# Documentation

<p class="mrd-kicker">MyrddinOS 1.0 &middot; Afallon</p>

This section documents the technical design and operation of MyrddinOS: how the
image is built, what the desktop changes, which security defaults are active, and
how the project is customised and released.

!!! note "Pre-release documentation"

    These pages describe the 1.0 (Afallon) engineering baseline. The project is in
    final validation, and some capabilities are documented together with their
    current limits. Pages call out what is implemented, what is pending and what
    the project does not claim.

## Start here

<div class="grid cards" markdown>

-   [:lucide-rocket: __Getting started__](getting-started.md)

    ---

    Verify an image, write it to USB, install MyrddinOS and find your way around
    the first-boot experience.

-   [:lucide-layers: __Architecture__](architecture.md)

    ---

    The Debian base, build pipeline, desktop stack, profiles and wallpaper
    system.

-   [:lucide-shield-check: __Security and privacy__](security.md)

    ---

    Encryption, Secure Boot, login factors, privacy defaults and the claims the
    project does not make.

</div>

## Build and operate

<div class="grid cards" markdown>

-   [:lucide-hammer: __Building the image__](building.md)

    ---

    Prerequisites, the pinned Debian 13 container, Make targets and build
    artefacts.

-   [:lucide-paintbrush: __Customisation__](customisation.md)

    ---

    Where to change packages, layouts, wallpapers and branding, and what to
    regenerate afterwards.

-   [:lucide-git-commit: __Release process__](release.md)

    ---

    Versioning, artefact naming, release gates and the public support position.

</div>

## Documentation principles

The documentation follows three rules:

1. **Separate the implemented from the planned.** A file in the repository or a
   package in the image is not proof that a capability is release-ready.
2. **Name the support boundary.** Debian provides the substrate; MyrddinOS owns
   the product surface. Upstream documentation remains authoritative for Debian
   packages.
3. **Keep the delta auditable.** Every product change should be traceable to a
   file, hook, package manifest or decision record in the build tree.

If you find an error, an ambiguity or a claim that is not supported by the build,
treat it as a documentation bug. The documentation should be as honest as the
image.
