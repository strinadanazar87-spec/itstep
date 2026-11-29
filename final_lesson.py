import random
import string
import requests
import cv2
import numpy as np

print("1 - Калькулятор")
print("2 - Програма яка витягує картинки з сайту якого ви хочете")
print("3 - Генератор паролів")

vib = input("Вибір: ")

if vib == "1":
    print("1 - Калькулятор")
    try:
        a = float(input("Перше число: "))
        b = float(input("Друге число: "))
    except ValueError:
        print("Введи числа")
    else:
        op = input("Дія (+, -, *, /): ")
        if op == "+":
            print(a + b)
        elif op == "-":
            print(a - b)
        elif op == "*":
            print(a * b)
        elif op == "/":
            if b == 0:
                print("На нуль ділити не можна")
            else:
                print(a / b)
        else:
            print("Треба вводити дії які є в списку")

elif vib == "2":
    print("2 - Програма яка витягує картинки з сайту якого ви хочете")
    url = input("Сайт: ")
    res = requests.get(url)
    parts = res.text.split("src=")
    imgs = []

    for p in parts[1:]:
        q = p[0]
        if q in ['"', "'"]:
            s = p[1:].split(q)[0].strip()
            if ".jpg" in s.lower() or ".png" in s.lower() or ".webp" in s.lower():
                if s.startswith("//"):
                    s = "https:" + s
                elif s.startswith("/"):
                    s = "/".join(url.split("/")[:3]) + s
                if s.startswith("http") and s not in imgs:
                    imgs.append(s)

    print("Знайдено:", len(imgs))
    for i, u in enumerate(imgs, 1):
        print(i, u)

    if len(imgs) > 0:
        try:
            n = int(input("Номер картинки: "))
        except ValueError:
            print("Треба число")
        else:
            if 1 <= n <= len(imgs):
                r = requests.get(imgs[n - 1])
                arr = np.frombuffer(r.content, np.uint8)
                img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
                if img is not None:
                    cv2.imshow("img", img)
                    cv2.waitKey(0)
                    cv2.destroyAllWindows()
                else:
                    print("Не відкрилося")
            else:
                print("Нема такого номера")

elif vib == "3":
    print("3 - Генератор паролів")
    try:
        len_p = int(input("Довжина пароля: "))
    except ValueError:
        print("Треба число")
    else:
        if len_p <= 0:
            print("Число має бути більше 0")
        else:
            abc = string.ascii_letters + string.digits + "!@#$%"
            pas = ""
            for i in range(len_p):
                pas += random.choice(abc)
            print(pas)

else:
    print("Нема такого вибору")