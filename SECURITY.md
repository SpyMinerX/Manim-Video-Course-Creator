# Security

## Supported versions
Only the [latest release](../../releases/latest) gets fixes. The app finds new versions by itself.

## Report a problem
Please report security problems privately: **[Report a vulnerability](../../security/advisories/new)** (GitHub account needed). Describe what an attacker could do and how to reproduce it. Do not open a public issue before there is a fix.

## Good to know
- A `.course` file can contain Python code for its own animations. Loading the file runs nothing, but previewing and rendering do. The app asks once per file: only agree for files you trust.
- The app runs a local server that only your own computer can reach.
- Updates are downloaded from the Releases page of this repository and their checksum is verified.
