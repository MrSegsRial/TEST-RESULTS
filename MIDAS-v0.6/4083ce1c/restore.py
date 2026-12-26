"""Restore the original MIDAS archive from its four adjacent parts."""
import hashlib
from pathlib import Path
root = Path(__file__).resolve().parent
archive = root / "INSIGHT_RESULTS.zip"
data = b"".join((root / f"INSIGHT_RESULTS.zip.part{i:02d}").read_bytes() for i in range(4))
if hashlib.sha256(data).hexdigest() != "4083ce1cc89dbd9c7adbab489c63ec39ac1d50e412a067312c07465fa081fa60":
    raise SystemExit("Archive checksum failed")
with archive.open("xb") as output:
    output.write(data)
print(archive)
