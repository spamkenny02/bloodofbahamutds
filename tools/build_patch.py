"""Generate and round-trip verify a VCDIFF patch against the identified JP ROM."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import tempfile

import bahamut as b


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("jp", "rom_fr", "patch"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--xdelta", default="xdelta3", help="Path to the xdelta3 executable")
    args = parser.parse_args()
    base = b.Rom(args.jp)
    if b.sha(base.data) != b.JP:
        parser.exit(1, "La ROM source doit correspondre à la base JP identifiée.\n")
    target = b.Rom(args.rom_fr)
    try:
        if args.patch.exists():
            raise FileExistsError(args.patch)
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            source, edited, delta, decoded = [folder / x for x in ("jp.nds", "fr.nds", "out.xdelta", "verify.nds")]
            source.write_bytes(base.data)
            edited.write_bytes(target.data)
            # Some GUI decoders omit LZMA; use plain VCDIFF sections by default.
            subprocess.run([args.xdelta, "-e", "-S", "none", "-A", "-B", "67108864", "-s",
                            source, edited, delta], check=True)
            patch = delta.read_bytes()
            if len(patch) < 5 or patch[:4] != b"\xd6\xc3\xc4\x00" or patch[4] != 0:
                raise ValueError("Le patch doit utiliser VCDIFF sans compresseur secondaire ni en-tête applicatif")
            subprocess.run([args.xdelta, "-d", "-s", source, delta, decoded], check=True)
            if decoded.read_bytes() != target.data:
                raise ValueError("Le patch décodé diverge de l’image cible")
            with args.patch.open("xb") as file:
                file.write(patch)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"{exc}\n")
    print(f"{len(patch)} octets, SHA-256 {b.sha(patch)}")


if __name__ == "__main__":
    main()
