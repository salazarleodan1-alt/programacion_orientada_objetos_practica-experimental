edad = int(input("Ingresa la edad de la persona: "))

if edad < 0:
    print("Edad no válida")
elif edad <= 12:
    print("Clasificación: Niño/a")
elif edad <= 17:
    print("Clasificación: Adolescente")
elif edad <= 64:
    print("Clasificación: Adulto")
else:
    print("Clasificación: Adulto mayor")