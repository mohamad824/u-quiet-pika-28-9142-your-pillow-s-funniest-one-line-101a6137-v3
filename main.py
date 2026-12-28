import os

ENTRY = "After years of drool, 3 a.m. tears, and being punched into shape, I finally understand: I am not your pillow, I am your unpaid therapist with feathers."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
