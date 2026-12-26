"""Restore the original MIDAS archive from its four adjacent parts."""
import hashlib
from pathlib import Path
root = Path(__file__).resolve().parent
archive = root / "INSIGHT_RESULTS.zip"
data = b"".join((root / f"INSIGHT_RESULTS.zip.part{i:02d}").read_bytes() for i in range(6))
if hashlib.sha256(data).hexdigest() != "a32d58eb14c9fe5ab7f1333ce0feb982d8b66923d9e060ec0dbb4ad21d48beff":
    raise SystemExit("Archive checksum failed")
with archive.open("xb") as output:
    output.write(data)
print(archive)
