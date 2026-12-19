# EasyMiNT 2 design

A first outline. It records the rules found while testing SpareMiNT 2 in
ARAnyM ([sparemint docs/findings.md](https://github.com/AtarianComputing/sparemint/blob/main/docs/findings.md))
and the features the installer and updater need.

## Scope

EasyMiNT is for all FreeMiNT users, not only SpareMiNT ones (the name is
EasyMiNT, not EasySpareMiNT). Everything to do with FreeMiNT itself (kernel,
XaAES, modules, `mint.cnf`, kernel snapshot updates) works on any FreeMiNT
installation, including a plain one on a FAT drive with no ext2 partition and
no rpm. SpareMiNT (ext2 root, rpm, packages) is an optional layer the
installer offers and the updater detects (`/usr/lib/sysimage/rpm` present).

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
- Creating the ext2 filesystem: by `mke2fs` from a small bootstrap set run
  under MiNT, or by writing a prepared image. To decide.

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

### Kernel snapshots

- Source: FreeMiNT's snapshot builds (kernel, XaAES, modules, sys-root).
- The updater picks the build for the machine's CPU (e.g. `mint060.prg` on a
  Raven or 68060, `mint030.prg` on a Falcon or TT), downloads it into
  `C:\MINT\<new version>\`, and switches `mint.cnf` and the AUTO folder
  program only when the files are complete. The previous version stays as a
  fallback; a boot menu lets the user pick it.

### Packages (only with SpareMiNT)

- The repository publishes an index: name, version, release, arch, size,
  checksum and dependencies of every package. The updater compares it with
  `rpm -qa`, works out the order on the host side of the index (so the Atari
  needs no dependency solver), downloads with curl or its own HTTP code, and
  runs `rpm -U` per package.
- HTTPS: GitHub Pages requires it. The updater needs TLS (curl with OpenSSL,
  or mbedTLS), or a plain HTTP mirror.

## Memory

- Packages use gzip payloads, so rpm unpacks them in little memory.
- Target: install and update on a 14 MB Falcon or a TT with a few MB of
  FastRAM. To be measured.

## Open questions

- Partitioning: create partitions, or only use existing ones (HDDRIVER, etc.)?
- Upgrading SpareMiNT 1 (rpm 3) installations: convert the rpm database, or
  reinstall the packages over the old files?
- Which AES and desktop choices to offer, and where their packages come from.
