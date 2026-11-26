
import os

TEXT = "Out of office until Monday. My inbox is being watched by a houseplant. It has already asked for a raise."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("entry.txt does not match the intended text")

if __name__ == "__main__":
    main()
