"""Build a 1080p Apex profile from the installed game's video settings."""
import argparse
import re
from pathlib import Path
from tempfile import mkdtemp

SOURCE = Path.home() / "Saved Games/Respawn/Apex/local/videoconfig.txt"
PROFILE = {
    "defaultres": "1920",
    "defaultresheight": "1080",
    "fullscreen": "1",
    "nowindowborder": "0",
    "mat_vsync_mode": "0",
    "mat_antialias_mode": "0",
    "dvs_enable": "0",
    "dvs_supersample_enable": "0",
    "ssao_enabled": "0",
    "volumetric_lighting": "0",
}
ENTRY = re.compile(rb'(?m)^([ \t]*"setting\.(\w+)"[ \t]+")([^"\r\n]*)(")')


def build(data: bytes) -> bytes:
    if not re.match(rb'(?:\xef\xbb\xbf)?\s*"VideoConfig"\s*\{', data) or not data.rstrip().endswith(b"}"):
        raise ValueError("Expected a complete Apex VideoConfig block")
    seen = set()

    def update(match):
        key = match[2].decode("ascii")
        if key not in PROFILE:
            return match[0]
        if key in seen:
            raise ValueError(f"Duplicate setting.{key}")
        seen.add(key)
        return match[1] + PROFILE[key].encode("ascii") + match[4]

    output = ENTRY.sub(update, data)
    missing = PROFILE.keys() - seen
    if missing & {"defaultres", "defaultresheight", "fullscreen"}:
        raise ValueError("Missing resolution or fullscreen fields. Use the in-game menu.")
    for key in sorted(missing):
        print(f"Skipped setting.{key} (absent). Check the in-game menu.")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=SOURCE)
    args = parser.parse_args()
    try:
        data = args.source.read_bytes()
        output = build(data)
        folder = Path(mkdtemp(prefix="Apex-280-OBS-", dir=Path.cwd()))
        (folder / "original.txt").write_bytes(data)
        (folder / "videoconfig.txt").write_bytes(output)
    except (OSError, ValueError) as exc:
        parser.error(f"Cannot build profile from {args.source}: {exc}")
    print(f"Original and candidate saved in {folder}. Game files unchanged.")


if __name__ == "__main__":
    main()
