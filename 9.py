soni = 0

with open("kundalik.txt", "a", encoding="utf-8") as f:
    while True:
        gap = input("gap kiriting (tugatish: chiqish): ")
        if gap.strip().lower() == "chiqish":
            break
        f.write(gap + "\n")
        soni += 1

print("yozuvlar soni:", soni)