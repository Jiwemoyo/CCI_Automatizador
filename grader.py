import re
import sympy as sp

def extract_answer(text):
    """
    Extrae la respuesta final de un texto.
    Busca primero en \boxed{...}, si no encuentra, intenta la última expresión matemática con $...$.
    """
    # Buscar en \boxed{...}
    boxed = re.findall(r'\\boxed\{([^}]*)\}', text)
    if boxed:
        return boxed[-1]  # última encontrada
    
    # Buscar entre $$...$$ o $...$
    math_exprs = re.findall(r'\${1,2}([^$]+)\${1,2}', text)
    if math_exprs:
        return math_exprs[-1]  # última
    
    # Si nada encontrado, devolver todo el texto (caso fallback)
    return text.strip()

def normalize(expr):
    """
    Convierte la expresión en un objeto sympy para comparar matemáticamente.
    """
    try:
        # Reemplazos básicos
        expr = expr.replace(" ", "")
        expr = expr.replace("·", "*")
        expr = expr.replace("^", "**")
        expr = expr.replace("kg", "")  # quitar unidades
        
        # Convertir a sympy
        return sp.sympify(expr)
    except Exception as e:
        print(f"⚠️ No se pudo normalizar: {expr} -> {e}")
        return None

def compare(model_answer, correct_answer):
    """
    Compara la respuesta del modelo con la respuesta correcta usando sympy.
    Retorna True si son equivalentes, False en caso contrario.
    """
    m = normalize(model_answer)
    c = normalize(correct_answer)
    
    if m is None or c is None:
        return "dudosa"
    
    return sp.simplify(m - c) == 0

# ---------------- Ejemplo ----------------
modelo = r"\boxed{55}"

correcta = "55"

# Extraer
m_ans = extract_answer(modelo)
print("Respuesta del modelo extraída:", m_ans)

# Comparar
resultado = compare(m_ans, correcta)
print("¿Coinciden?", resultado)
