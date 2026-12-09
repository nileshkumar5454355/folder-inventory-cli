import argparse
from collections import Counter
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Read-only folder file summary")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--recursive", action="store_true")
    args = parser.parse_args()
    root = args.folder.expanduser()
    if not root.is_dir():
        parser.error(f"not a folder: {root}")
    iterator = root.rglob("*") if args.recursive else root.iterdir()
    files = []
    for path in iterator:
        try:
            if path.is_file():
                files.append((path, path.stat().st_size))
        except OSError:
            pass
    counts = Counter(path.suffix.lower() or "[no extension]" for path, size in files)
    total = sum(size for path, size in files)
    print(f"Folder: {root.resolve()}")
    print(f"Files: {len(files)}")
    print(f"Total size: {total:,} bytes ({total / 1024:.2f} KiB)")
    print("By extension:")
    for ext, count in sorted(counts.items()):
        print(f"  {ext}: {count}")
    print("Largest files:")
    for path, size in sorted(files, key=lambda item: item[1], reverse=True)[:5]:
        print(f"  {size:>10,} bytes  {path.relative_to(root)}")

if __name__ == "__main__":
    main()
