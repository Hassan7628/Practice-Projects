def read_large_file(filepath, strip=True):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                yield line.strip() if strip else line
    except FileNotFoundError:
        print(f"\n{filepath} not found")
        return
