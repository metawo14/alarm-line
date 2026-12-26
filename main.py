import os

def main():
    os.makedirs("/output", exist_ok=True)
    line = "Nine minutes of snooze is three minutes of sleep and six minutes of calculating if HR will accept traffic as a family emergency."
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
