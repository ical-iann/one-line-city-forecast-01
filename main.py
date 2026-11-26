import os

FORECAST = "Zorblat: hujan katak ringan 14°C, angin membawa payung tetangga, malam berawan dengan peluang hujan es krim 80%."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")

if __name__ == "__main__":
    main()
