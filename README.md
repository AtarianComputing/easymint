# EasyMiNT 2

EasyMiNT 2 is a new installer and updater for
[FreeMiNT](https://github.com/freemint/freemint) with the
[SpareMiNT 2](https://github.com/AtarianComputing/sparemint) distribution,
written in C as a GEM program.

> **Work in progress: there is no code yet.** This repository starts with the
> design ([docs/design.md](docs/design.md)). Packages and the test machine
> live in the [sparemint](https://github.com/AtarianComputing/sparemint)
> repository.

## What it will do

- **Install** FreeMiNT on a TOS machine: check the CPU and memory, prepare the
  FAT boot drive and an ext2 root partition, install the kernel, the base
  packages and the rpm configuration, and write `mint.cnf`.
- **Set up** the system: choose the AES and desktop, network and drivers, and
  a boot menu.
- **Update** online: fetch the SpareMiNT package index, show what is new, and
  install updates one package at a time. FreeMiNT kernel updates are installed
  side by side with the running version, so a failed boot can fall back.

## Why a rewrite

The original EasyMiNT by Marc-Antón Kehr (GFA Basic, last version 1.9)
installed SpareMiNT 1 with rpm 3. SpareMiNT 2 uses rpm 4, which needs a
different setup (see the design), and a C program can share code with the
updater and be built and maintained with the current FreeMiNT toolchain.
EasyMiNT 2 is new code; it follows the original's ideas, not its source.

## Credits

- **Marc-Antón Kehr**, author of the original EasyMiNT.
- **stormy**, who suggested the online updater on atari-forum.

## Licence

GNU General Public License version 3; see [LICENSE](LICENSE).
