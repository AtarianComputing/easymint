<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/logo/easymint2-on-dark.svg">
    <img src="docs/logo/easymint2-on-light.svg" alt="EasyMiNT 2: a mint leaf with a check mark" width="420">
  </picture>
</p>

EasyMiNT 2 will be the installer and updater for
[FreeMiNT](https://github.com/freemint/freemint) on Atari computers. Start one
program, answer a few questions, and you have a complete system with
[SpareMiNT 2](https://github.com/AtarianComputing/sparemint). Later, the same
program tells you that there are updates and installs them.

> **There is nothing to download yet.** The packages come first: they are ready
> to [test on a real Atari](https://github.com/AtarianComputing/sparemint/blob/main/docs/testing.md).
> The plan for EasyMiNT 2 is written, and the riskiest part is tried out
> ([below](#already-tried)). No part of the program itself exists yet.

## What it will do

- **Find out by itself** what it can: computer, processor, FPU, memory,
  partitions, and what is installed already.
- **Install** FreeMiNT on the boot drive C: and SpareMiNT 2 on an ext2
  partition. You choose bundles such as "network" or "development", not 240
  single packages.
- **Take over an old EasyMiNT** on the same partition, without formatting it.
  Your files, users and own programs stay.
- **Update** FreeMiNT and the packages over the network, each on its own.
- **Go back** to the state before, if you don't like the result or the new
  kernel doesn't start.
- **Work without a network**, from a folder with the files.

Before anything is changed, it shows a list of everything it is going to do.

**The first version** always installs both, FreeMiNT and SpareMiNT 2. FreeMiNT
alone, on a FAT partition and without the Unix part, is planned for a later one.

## What you will need

- An Atari or a compatible computer. The main packages need a 68020 or better
  with an FPU; for the 68000, or without an FPU, there is a smaller set
- 14 MB of memory is the goal. It hasn't been measured yet
- A partition for ext2 with at least 200 MB free, besides the boot drive C:, which stays FAT
- A hard disk driver that can handle such a partition

## Already tried

Replacing a system while it is running is the riskiest part. So it was tested
first, on 25 December 2026 in the emulator ARAnyM, by script and with an
EasyMiNT 1.9 system made from its original files:

| Step | Result |
| --- | --- |
| Move the old system aside while it is in use | less than a second |
| Install the new base in its place | 34 seconds |
| Restart | works; users, passwords, files and own programs are there |
| Go back to the old system | less than a second; every old file is unchanged |
| Power cut in the middle | the next start repairs the disk and finishes the job |
| Disk full in the middle | the old system is put back |

A real Atari is many times slower. Tests on one come later.

## Taking part

- **Try the packages** on your Atari: the
  [test](https://github.com/AtarianComputing/sparemint/blob/main/docs/testing.md)
  installs nothing.
- **Tell us what you think** of the plan in an
  [issue](https://github.com/AtarianComputing/easymint/issues) or on
  atari-forum. What gave you trouble with EasyMiNT 1.9? What would you miss?

More about how it will work inside: [docs/design.md](docs/design.md).

## Credits

- **Marc-Antón Kehr** wrote the original EasyMiNT (2001 to 2014), which brought
  MiNT to many Ataris. EasyMiNT 2 follows its ideas. It is a new program, written
  in C, and contains none of its source.
- **stormy** suggested the online updates for kernel and packages.

## Licence

GNU General Public License version 3, see [LICENSE](LICENSE).
