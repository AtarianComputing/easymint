# EasyMiNT 2

EasyMiNT 2 is a new installer and updater for
[FreeMiNT](https://github.com/freemint/freemint), written in C as a GEM
program. It is for **every FreeMiNT user**: it installs and updates FreeMiNT
itself, and optionally the [SpareMiNT 2](https://github.com/AtarianComputing/sparemint)
package distribution on top. A plain FreeMiNT setup without SpareMiNT is just
as supported.

> **Work in progress: there is no code yet.** This repository starts with the
> design ([docs/design.md](docs/design.md)). Packages and the test machine
> live in the [sparemint](https://github.com/AtarianComputing/sparemint)
> repository.

## What it will do

- **Install** FreeMiNT on a TOS machine: check the CPU and memory, install
  the right kernel, XaAES and the modules on the FAT boot drive, and write
  `mint.cnf`. Optionally add SpareMiNT: prepare an ext2 root partition and
  install the base packages and the rpm configuration.
- **Set up** the system: choose the AES and desktop, network and drivers, and
  a boot menu.
- **Update** online, in two separate parts:
  - the **FreeMiNT kernel snapshot**, for any FreeMiNT installation, installed
    side by side with the running version so a failed boot can fall back;
  - the **SpareMiNT packages**, when SpareMiNT is installed: fetch the SpareMiNT package index, show what is new,
    and install updates one package at a time.

## Why a rewrite

The original EasyMiNT by Marc-Antón Kehr (GFA Basic, last version 1.9)
installed SpareMiNT 1 with rpm 3. SpareMiNT 2 uses rpm 4, which needs a
different setup (see the design), and a C program can share code with the
updater and be built and maintained with the current FreeMiNT toolchain.
EasyMiNT 2 is new code; it follows the original's ideas, not its source.

## Feedback

Suggestions and bug reports are welcome as
[GitHub issues](https://github.com/AtarianComputing/easymint/issues) or in
the atari-forum thread.

## Credits

- **Marc-Antón Kehr**, author of the original EasyMiNT.
- **stormy**, who suggested the online updaters (kernel and packages) on
  atari-forum.

## Licence

GNU General Public License version 3; see [LICENSE](LICENSE).
