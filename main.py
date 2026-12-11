import os

PARTS = [
    'At 1% my phone stops being a phone and becomes ',
    "a tiny hostage negotiator: 'One more ",
    "scroll and nobody sees the map home.'",
]
ENTRY = "".join(PARTS)


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
