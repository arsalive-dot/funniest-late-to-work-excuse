import os

ENTRY = (
    "Sorry I'm late \u2014 my toddler hid my keys in the dog's bowl, "
    "then held them for ransom: two biscuits and a story about a brave potato."
)


def main():
    # The gate allows 1-140 characters; this line uses 132 of them.
    assert 1 <= len(ENTRY) <= 140
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    tmp_path = os.path.join(output_dir, ".entry.txt.tmp")
    final_path = os.path.join(output_dir, "entry.txt")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
