# EasyMiNT 2 design

Status: 25 December 2026, no code yet. This outline records the rules found while testing SpareMiNT 2 in
ARAnyM ([sparemint docs/findings.md](https://github.com/AtarianComputing/sparemint/blob/main/docs/findings.md))
and the features the installer and updater need.

## Scope

EasyMiNT is for FreeMiNT users, with SpareMiNT 2 as the Unix part. The first
version always installs both. FreeMiNT alone, on a FAT drive with no ext2
partition and no rpm, stays a goal for a later version; the parts that deal with
FreeMiNT itself (kernel, XaAES, modules, `mint.cnf`) are kept separate from the
packages, so that it can be added.

No changes to the kernel or the AES are needed or planned.

## Platform

- C, built with the `m68k-atari-mintelf` GCC 13 toolchain and gemlib.
- One GEM program for the installer and the updater; the package logic in a
  separate module so a command-line updater can share it.
- The installer runs under plain TOS (no MiNT yet); the updater runs under
  FreeMiNT with any AES (XaAES, N.AES, MyAES).
- Packages are built for 68020-60 first (and 68000); the installer checks the
  CPU and refuses packages the machine can't run.

## Disk layout (with SpareMiNT)

- **C: is always FAT.** TOS boots from it. It holds `\MINT\<version>\` with
  the kernel modules, `mint.cnf`, and `AUTO\MINT*.PRG`.
- **The root is an ext2 partition** on another drive. MiNT's root (`U:\`)
  holds only drives and `sln` links, so the installer creates the top-level
  folders on the ext2 drive (`bin sbin etc home mnt opt root tmp usr var`) and
  writes one `sln` per folder into `mint.cnf`. The `filesystem` package then
  owns them.
- Creating the ext2 filesystem: by `mke2fs`, run under MiNT.

## How a change is made

1. **Look:** computer, processor, FPU, memory, partitions, what is installed.
2. **Plan:** everything that is going to change, as a list to confirm. Until
   then nothing has been written.
3. **Act:** each finished step is noted in a file on C:. After a restart or a power
   cut the program reads it and goes on where it stopped. For that, `mint.cnf`
   starts EasyMiNT from C: before the first folder is touched.

The part that does the work knows nothing about windows. On top of it are a GEM
program and a text version for the console.

## Taking over an old installation

The old rpm 3 packages can't be updated one by one, so the new system is
installed fresh, on the same partition and without formatting it:

1. Check the partition with `e2fsck`, and the free space.
2. Write down the inode numbers of the old system folders (`bin`, `etc`, `usr`, `var`...),
   then move them into `/easymint1`. On the same partition that only renames them.
3. Unpack the new base in their place.
4. Bring over users, passwords, host name and DNS. `/home` and `/root` stay where
   they are, `/usr/local` moves over. Network card, default route, `fstab` and own
   lines in `rc.local` are shown to the user.
5. The old system stays in `/easymint1` until the user deletes it. Going back is the
   same step in reverse.

Tested in ARAnyM on 25 December 2026, with power cuts at eight places. If the
power fails during a move, `e2fsck` can find a folder without a name and put it
into `lost+found` as `#NUMBER`. The numbers from step 2 bring it back.

## Installing packages

1. Unpack a bootstrap set (rpm, bash, coreutils and their configuration)
   onto the root partition, like EasyMiNT 1's ROOTFS.TGZ.
2. Install `rpm-config` (platform m68020) before rpm runs: without it rpm 4
   refuses every m68020 package.
3. Reboot into MiNT, `rpm --initdb`, `rpm --import` the SpareMiNT key.
4. Install `filesystem` first, then the base set **one package per rpm run**
   in dependency order. One large transaction runs out of memory.

## Updating

One GEM program does both, with two separate update paths (suggested by
stormy on atari-forum): the **FreeMiNT kernel snapshot** and the **RPM
packages** update independently, so a package update never touches the boot
setup and a kernel update needs no package repository. In the program they
are two parts of the same window: check both, then update either or both.

### FreeMiNT

- FreeMiNT has had no numbered release since 1.18 (2017); there are builds after each
  change. EasyMiNT offers one that has been tested, not simply the newest.
- Two development versions can't be on a disk side by side: all of them look for
  their files in `\MINT\1-19-CUR`. So the old kernel, that folder and the AUTO folder are
  saved first. If the new kernel doesn't start, a rescue program puts them back.
  It is a plain TOS program, because it must work when MiNT doesn't.

### Packages

- The repository publishes an index: name, version, release, arch, size,
  checksum and dependencies of every package. The updater compares it with
  `rpm -qa`, downloads what is new and runs `rpm -U` for one package at a time.
- **HTTP with a signed index** (Ed25519) instead of HTTPS. The index contains a SHA-256
  checksum for every package, so neither can be changed on the way or on
  the server without being noticed. OpenSSL would add about 2.5 MB to the program, too
  much for a Falcon with 14 MB. What it doesn't do is hide what is downloaded.
- Packages can also be installed from a folder, without a network.

## Memory

- Packages use gzip payloads, so rpm unpacks them in little memory.
- Target: install and update on a 14 MB Falcon or a TT with a few MB of
  FastRAM. To be measured.

## Open questions

- Protection against an old index offered as new: a date and a counter in the
  signed file.
- Install the base from one finished archive (faster) or from the single packages
  (no extra file to build). Fallback or choice?
- Partitioning: only use existing partitions (HDDRIVER and others make them), or
  more?
- Which AES and desktop to offer, and where they come from.
- Modem and PPP, N.AES: does anyone still need them?
