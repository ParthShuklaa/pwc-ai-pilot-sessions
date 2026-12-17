"""Rebuild Day3_Custom_Agents_Demo_Pack.zip from demo-pack/, notebooks/ and diagrams/.

    python build_demo_zip.py           # rebuild the zip
    python build_demo_zip.py --check   # CI: fail if the committed zip's files differ from the source

Run it after any change to the demo pack, then commit the zip with the source.
"""
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ZIP = HERE / "Day3_Custom_Agents_Demo_Pack.zip"
TOP = "Day3_Custom_Agents_Demo_Pack"
SKIP_DIRS = {".venv", "__pycache__", ".pytest_cache", "node_modules", "img"}
SKIP_FILES = {".env", "audit_log.jsonl", "runs.json", "day3_graph.md", "package-lock.json"}
SKIP_SUFFIXES = {".db", ".db-shm", ".db-wal", ".pyc"}

SOURCES = [("demo-pack", ""), ("notebooks", "notebooks"), ("diagrams", "diagrams")]  # (folder here, folder in zip)


def wanted(rel: Path) -> bool:
    return not (set(rel.parts) & SKIP_DIRS or rel.name in SKIP_FILES or rel.suffix in SKIP_SUFFIXES)


def expected() -> dict[str, bytes]:
    files = {}
    for folder, inside in SOURCES:
        base = HERE / folder
        for p in sorted(base.rglob("*")):
            rel = p.relative_to(base)
            if p.is_file() and wanted(rel):
                files[(Path(TOP) / inside / rel).as_posix()] = p.read_bytes()
    return files


def check() -> int:
    want = expected()
    with zipfile.ZipFile(ZIP) as z:
        have = {n: z.read(n) for n in z.namelist() if not n.endswith("/")}
    stale = sorted(set(want) ^ set(have) | {n for n in want.keys() & have.keys() if want[n] != have[n]})
    if stale:
        print("The zip is out of date. Run: python day-03-custom-agents/build_demo_zip.py")
        print("\n".join(f"  {n}" for n in stale))
        return 1
    print(f"{ZIP.name} matches the source ({len(want)} files)")
    return 0


def main():
    if "--check" in sys.argv:
        sys.exit(check())
    count = 0
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for folder, inside in SOURCES:
            base = HERE / folder
            for p in sorted(base.rglob("*")):
                rel = p.relative_to(base)
                if p.is_file() and wanted(rel):
                    arc = Path(TOP) / inside / rel
                    info = zipfile.ZipInfo(arc.as_posix(), date_time=(2026, 12, 17, 0, 0, 0))  # same bytes every build
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = (0o755 if p.suffix == ".sh" else 0o644) << 16
                    z.writestr(info, p.read_bytes())
                    count += 1
    print(f"{ZIP.name}: {count} files, {ZIP.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
