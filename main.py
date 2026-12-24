import json


def greet(name, city):
    print("Salam,", name)
    print("Şəhər:", city)


def load_students():
    try:
        with open("student.json", "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []  # fayl hələ yoxdur

    # köhnə versiyada faylda tək bir tələbə vardı, onu siyahıya salırıq
    if isinstance(data, dict):
        return [data]
    return data


def save_student(name, age, city):
    students = load_students()
    students.append({"name": name, "age": age, "city": city})

    with open("student.json", "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


name = input("Adınızı daxil edin: ")
city = input("Yaşadığınız şəhəri daxil edin: ")

try:
    age = int(input("Yaşınızı daxil edin: "))
except ValueError:
    print("Zəhmət olmasa, yaşı tam ədəd kimi daxil edin.")
else:
    greet(name, city)
    print("Sizin yaşınız:", age)

    if age >= 18:
        print("Siz 18 və ya daha böyüksünüz.")
    else:
        print("Siz 18 yaşdan kiçiksiniz.")

    save_student(name, age, city)
    print("Məlumat student.json faylına əlavə olundu.")
    print("Python layihəmizə xoş gəlmisiniz!")

print("Salam")