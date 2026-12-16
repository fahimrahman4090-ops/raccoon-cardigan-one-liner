"""Entry for make.fun bounty u-bigdih-one-liner-laughs-a-beginner-s-joke-bounty-4c104260."""
import os

ENTRY = "Adulting is telling yourself 'we have food at home,' then eating cereal over the sink like a raccoon in a cardigan."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
