with open("sonlar.txt", encoding="utf-8") as f:
    sonlar = [int(q) for q in f if q.strip()]

if sonlar:
    print("tig'indi: ", sum(sonlar))
    print("kattasi:", max(sonlar))
    print("o'rtacha:", sum(sonlar) / len(sonlar))
else:
    print("faylda son yo'q")