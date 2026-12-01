"""Check licensing in a freshly built Docs4Context wheel and source archive."""

from email import message_from_bytes
from pathlib import Path
import sys
import tarfile
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
NOTICE = (ROOT / "LICENSE").read_bytes()


def check_metadata(data, version):
    metadata = message_from_bytes(data)
    if metadata["Name"] != "docs4context" or metadata["Version"] != version:
        raise ValueError("Package metadata does not match the distribution filename")
    if metadata["License-Expression"] != "MIT":
        raise ValueError(f"Unexpected License-Expression: {metadata['License-Expression']}")
    if metadata.get_all("License-File", []) != ["LICENSE"]:
        raise ValueError(f"Unexpected License-File entries: {metadata.get_all('License-File')}")


def check_notice(data):
    if data != NOTICE:
        raise ValueError("Packaged notice differs from LICENSE")


def main(dist):
    wheel, = dist.glob("*.whl")
    with ZipFile(wheel) as archive:
        metadata, = (name for name in archive.namelist() if name.endswith(".dist-info/METADATA"))
        check_metadata(archive.read(metadata), wheel.name.split("-")[1])
        prefix = metadata.removesuffix("METADATA") + "licenses/"
        check_notice(archive.read(prefix + "LICENSE"))

    sdist, = dist.glob("*.tar.gz")
    with tarfile.open(sdist) as archive:
        prefix = sdist.name.removesuffix(".tar.gz") + "/"
        check_metadata(archive.extractfile(prefix + "PKG-INFO").read(), prefix[len("docs4context-"):-1])
        check_notice(archive.extractfile(prefix + "LICENSE").read())

    print(f"Verified MIT metadata and notice in {wheel.name} and {sdist.name}.")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
