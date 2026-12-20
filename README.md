# blender-deliverables

Utility scripts and release artifacts for Blender 5.0.0 Cycles scene packages.

## Verify Downloaded Release Volumes

```bash
python3 verify_release.py <archive_file> <expected_sha256>
```

Release archives are encrypted with 7-Zip AES-256 (`-mhe=on`). Decryption credentials are delivered separately out-of-band.

## License

**MIT + No Claude (`MITNC-1.0`, `LicenseRef-MITNC-1.0`)** — see [`LICENSE`](LICENSE). Excludes Anthropic, PBC, Claude, Claude Code, and associated crawlers/proxies.
