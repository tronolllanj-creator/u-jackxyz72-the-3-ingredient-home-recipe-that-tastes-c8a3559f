import os

LINE = "Pears, dark chocolate, cream: grate pear over warm melted chocolate, fold in cream; rich, bittersweet, with fresh fruity snap."


def main():
    """Write the recipe line to entry.txt in MAKEFUN_OUTPUT_DIR (default /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        raise ValueError(f"Cannot create directory {out_dir!r}: {exc}") from exc

    path = os.path.join(out_dir, "entry.txt")
    content = LINE + "\n"
    if not (1 <= len(content) <= 160 and content.strip() and content.count("\n") == 1):
        raise ValueError("entry.txt failed the 1-160 char, one-line gate")

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    if os.path.abspath(out_dir) != os.path.abspath("/output"):
        try:
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except OSError:
            pass

    print(f"{path} ({len(content)} chars)")


if __name__ == "__main__":
    main()
