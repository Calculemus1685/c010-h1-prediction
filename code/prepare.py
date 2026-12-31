"""Rebuild the frozen input layout offline from ten downloaded arXiv PDFs."""
import argparse
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import analyse


def prepare(downloads: Path, destination: Path) -> None:
    here = Path(__file__).resolve().parent
    manifest = here / "DATA-MANIFEST.tsv"
    if analyse.sha(manifest.read_bytes()) != analyse.MANIFEST:
        raise ValueError("DATA-MANIFEST.tsv differs from the frozen manifest")
    with manifest.open(encoding="utf-8", newline="") as stream:
        entries = list(csv.DictReader(stream, delimiter="\t"))
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "sources").mkdir()
        for i, entry in enumerate(entries, 1):
            entry["bytes"] = int(entry["bytes"])
            entry["sealed_path"] = f"files/{i:04d}-{entry['sha256']}"
            name = Path(entry["path"])
            if name.suffix == ".pdf":
                data = (downloads / name.name).read_bytes()
                if len(data) != entry["bytes"] or analyse.sha(data) != entry["sha256"]:
                    raise ValueError(f"Download differs from manifest: {name.name}")
                (root / name).write_bytes(data)
        subprocess.run([sys.executable, "-B", str(here / "extract.py"),
                        str(root), str(root)], check=True)
        record = dict(schema_version=1, files=entries, manifest_sha256=analyse.MANIFEST)
        store = root / "store"
        (store / "files").mkdir(parents=True)
        for entry in entries:
            (store / entry["sealed_path"]).write_bytes((root / entry["path"]).read_bytes())
        (store / "SEALED-RECORD.json").write_text(json.dumps(record, indent=2) + "\n",
                                                encoding="utf-8")
        analyse.verify_store(store)
        shutil.copytree(store, destination)
        analyse.verify_store(destination)
    print(f"Verified ten PDFs and both extracted tables in {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("downloads", type=Path, help="directory with versioned PDF filenames")
    parser.add_argument("destination", type=Path, help="new directory for verified inputs")
    args = parser.parse_args()
    prepare(args.downloads, args.destination)
