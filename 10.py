def nusxa(manba, nishon):
    try:
        with open(manba, encoding="utf-8") as f:
            qatorlar = f.read().splitlines()
    except FileNotFoundError:
        return False

    with open(nishon, "w", encoding="utf-8") as f:
        for qator in reversed(qatorlar):
            f.write(qator + "\n")
    return True


if __name__ == "__main__":
    print(nusxa("matn.txt", "teskari.txt"))