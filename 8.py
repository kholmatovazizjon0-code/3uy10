with open("matn.txt", encoding="utf-8") as f:
    matn = f.read()

qatorlar = len(matn.splitlines())
sozlar = len(matn.split())
belgilar = len(matn)

print(f"{qatorlar} qator, {sozlar} so'z, {belgilar} belgi")