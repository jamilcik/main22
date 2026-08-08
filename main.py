lugat = {
    "integer": "Butun son",
    "float": "O'nlik son",
    "string": "Matn",
    "if": "Agar",
    "else": "Aks holda",
    "for": "Takrorlash operatori",

    "list": "Ro'yxat",
    "dictionary": "Lug'at",

}

soz = input("Kalit so'z kiriting:")

if soz in lugat:
    print(soz.capitalize(), "so'zi", lugat[soz], "deb tarjima qilinadi")
else:
    print("Bunday so'z mavjud emas")
