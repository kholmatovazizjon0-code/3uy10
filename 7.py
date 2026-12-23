with open("baholar.txt", encoding="utf-8") as f, \
     open("otganlar.txt", "w", encoding="utf-8") as otgan, \
     open("qoldi.txt", "w", encoding="utf-8") as qolgan:
    for qator in f:
        qator = qator.strip()
        if not qator:
            continue
        ism, ball = qator.split(",")
        if int(ball) > 70:
            otgan.write(qator + "\n")
        else:
            qolgan.write(qator + "\n")
