#!/usr/bin/env python3
"""Build warrant-<version>.zip, the release asset, from the mod folder and a built warrant.dll.

    python tools/build-release.py --dll <path to warrant.dll> [--out dist]

The zip holds exactly what goes into a LocalExile's Mods/Binaries/warrant/: warrant.dll beside mod.json,
settings.json and panel.html. No README, no sources, no .pdb. It prints the SHA-256 of the zip, which is what
the release notes and the asset's digest carry.
"""
import argparse
import hashlib
import io
import json
import os
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD = os.path.join(ROOT, "mod", "warrant")
PAYLOAD = ("mod.json", "settings.json", "panel.html")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the warrant release zip.")
    parser.add_argument("--dll", required=True, help="the warrant.dll built against a LocalExile checkout")
    parser.add_argument("--out", default=os.path.join(ROOT, "dist"), help="where to write the zip")
    args = parser.parse_args()

    manifest = json.load(io.open(os.path.join(MOD, "mod.json"), encoding="utf-8"))
    name = "%s-%s" % (manifest["id"], manifest["version"])
    os.makedirs(args.out, exist_ok=True)
    path = os.path.join(args.out, name + ".zip")

    entries = [(os.path.basename(args.dll), args.dll)]
    entries += [(f, os.path.join(MOD, f)) for f in PAYLOAD]

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for arcname, source in entries:
            archive.write(source, arcname)

    data = open(path, "rb").read()
    print("zip    ", path)
    print("bytes  ", len(data))
    print("sha256 ", hashlib.sha256(data).hexdigest())
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            print("  %-16s %7d" % (info.filename, info.file_size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
