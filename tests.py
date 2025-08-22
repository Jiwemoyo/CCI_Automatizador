import re

# texto_ejemplo = """
# Para resolver la ecuación: 2x + 3 = 7
# Primero restamos 3: 2x = 4
# Luego dividimos entre 2: x = 2

# La respuesta es: \\boxed{2}
# ¡Muy bien!
# """

# cajas_encontradas = re.findall(r'\\boxed\{([^}]*)\}', texto_ejemplo)

# print("Encontre esto en esas cajas")

# for i , juguete in enumerate(cajas_encontradas,1):
#     print(f"Caja{i}:{juguete}")
    
    
# juguetes = ["auto","moto","oso"]

# contador =1

# for juguete in juguetes:
#     print(f"{contador}: {juguete}")
#     contador+=1

# for i, jugute in enumerate(juguetes,1):
#     print(f"{i}:{juguete}")

import sympy as sp

# 1️⃣ Convierte texto en fórmulas
formula = sp.sympify("x**2 + 2*x + 1")
print("Fórmula:", formula)  # x**2 + 2*x + 1