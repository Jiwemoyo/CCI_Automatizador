puntos = [(1, 2), (3, 4), (5, 6)]


    
for x,y in puntos:
    print(f"puntox ={x}, puntoy={y}")


personas = [
    ("Ana", 25, "Quito"),
    ("Luis", 30, "Guayaquil"),
    ("Marta", 28, "Cuenca")
]

for nombre,edad,ciudad in personas:
    print(f"Hola soy {nombre} tengo {edad} y vivo en {ciudad}")
    

alumnos = [
    ("Ana", 9.5),
    ("Luis", 7.8),
    ("Marta", 8.9)
]

# Alumno 1: Ana tiene 9.5
# Alumno 2: Luis tiene 7.8
# Alumno 3: Marta tiene 8.9

for i,(nombre,nota) in enumerate(alumnos,1):
    print(f"Alumno {i}:{nombre} tiene {nota}")