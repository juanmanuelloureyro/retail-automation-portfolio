"""
Control de canales · fragmento ilustrativo y simplificado.
Muestra la idea: leer el dato que la propia página ya trae, aplicar reglas
y avisar. Los nombres, cifras y reglas son de ejemplo.
"""
import json, re

# 1 · Lector: muchas tiendas dejan el catálogo incrustado en una variable JS.
#     Leer eso es más estable que interpretar las tarjetas HTML.
def leer_catalogo_incrustado(html, variable="catalogo"):
    m = re.search(r"var\s+%s\s*=\s*(\[.*?\]);" % variable, html, re.S)
    return json.loads(m.group(1)) if m else []

# 2 · Reglas de precio: recargo por canal y tolerancia configurable.
RECARGO = {"banco_a": 0.10, "banco_b": 0.15}      # valores de ejemplo
def precio_esperado(precio_erp, canal):
    return round(precio_erp * (1 + RECARGO[canal]))

def tolerancia(precio):
    return max(precio * 0.01, 100)                 # 1 % o $100, lo que sea mayor

# 3 · Motor de alertas: cada canal se compara contra SU depósito.
def alertas(item, deposito, canal):
    out = []
    if item["comprable"] and deposito <= 0:
        out.append("RIESGO DE SOBREVENTA")
    elif not item["comprable"] and deposito > 0:
        out.append("VENTA PERDIDA")
    esperado = precio_esperado(item["precio_erp"], canal)
    dif = item["precio_publicado"] - esperado
    if abs(dif) > tolerancia(esperado):
        out.append("PRECIO %s (%+.1f %%)" % ("ALTO" if dif > 0 else "BAJO", 100 * dif / esperado))
    return out

# 4 · Plausibilidad: si una lectura no es creíble, se descarta y se avisa
#     en lugar de llenar el tablero de alertas falsas.
def lectura_creible(desvios, umbral_desvio=0.5, max_proporcion=0.2):
    if not desvios:
        return True
    raros = sum(1 for d in desvios if abs(d) > umbral_desvio)
    return raros / len(desvios) <= max_proporcion

if __name__ == "__main__":
    html = 'var catalogo = [{"sku":"SKU-1","comprable":true,"precio_erp":100000,"precio_publicado":125000}];'
    for it in leer_catalogo_incrustado(html):
        print(it["sku"], alertas(it, deposito=0, canal="banco_a"))
