#!/usr/bin/env python3
"""Fetch the two pinned browser renderers and their licenses at build time."""

from io import BytesIO
from pathlib import Path
import tarfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1] / "docs" / "_static" / "vendor"
MERMAID_GLOBAL = b'globalThis["mermaid"] = globalThis.__esbuild_esm_mermaid_nm["mermaid"].default;'
MERMAID_EXPORT = b'export default __esbuild_esm_mermaid_nm["mermaid"].default;'


def unpack(package, version, files):
    url = f"https://registry.npmjs.org/{package}/-/{package}-{version}.tgz"
    with urlopen(url, timeout=45) as response:
        archive = response.read()
    with tarfile.open(fileobj=BytesIO(archive), mode="r:gz") as bundle:
        for source, destination in files.items():
            with bundle.extractfile(f"package/{source}") as file:
                data = file.read()
            if source == "dist/mermaid.min.js":
                if data.count(MERMAID_GLOBAL) != 1:
                    raise ValueError("Mermaid bundle export differs from the pinned release")
                data = data.replace(MERMAID_GLOBAL, MERMAID_EXPORT)
            target = ROOT / package / destination
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
    print(f"{package}@{version}")


unpack("mermaid", "11.12.2", {"dist/mermaid.min.js": "mermaid-module.js", "LICENSE": "LICENSE"})
unpack("mathjax", "3.2.2", {"es5/tex-svg.js": "tex-svg.js", "LICENSE": "LICENSE"})
