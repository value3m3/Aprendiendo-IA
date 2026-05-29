# Un bucle que se repite mientras quieras seguir aprendiendo
seguir = "sí"

while seguir == "sí":
    nombre = input("Hola, ¿cómo te llamas? ")
    print("Encantado de conocerte, " + nombre + ".")

    interes = input("¿Qué área de la IA te gustaría explorar hoy? ")
    print("¡Genial! Aprender sobre " + interes + " es un excelente comienzo.")
    
    seguir = input("¿Quieres explorar otra área? (escribe 'sí' o 'no'): ")

print("¡Hasta la próxima!")