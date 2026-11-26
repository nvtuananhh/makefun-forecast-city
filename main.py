import os

ENTRY = "Forecast for Drizzlewick: 14°C, light rain, and one cloud has followed Mrs. Abernathy home every day since 1987."

def main():
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
