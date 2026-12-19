"""
Cruce tienda web ↔ sistema de gestión · fragmento ilustrativo y simplificado.
Detecta lo más caro: productos que siguen a la venta en la web pero ya no
existen en el sistema, y lo que no sincronizó.
"""
def cruzar(web, erp):
    """web y erp: dict sku -> {"stock": int, "precio": float}"""
    hallazgos = []
    for sku, w in web.items():
        e = erp.get(sku)
        if e is None:
            hallazgos.append((sku, "EN WEB PERO ELIMINADO DEL ERP"))
            continue
        if w["stock"] != e["stock"]:
            hallazgos.append((sku, "stock sin sincronizar (%s vs %s)" % (w["stock"], e["stock"])))
        if abs(w["precio"] - e["precio"]) > 1:
            hallazgos.append((sku, "precio sin sincronizar"))
    hallazgos += [(sku, "EN ERP PERO NO EN LA WEB") for sku in erp if sku not in web]
    return hallazgos

if __name__ == "__main__":
    web = {"A": {"stock": 2, "precio": 100}, "B": {"stock": 1, "precio": 50}}
    erp = {"A": {"stock": 2, "precio": 100}, "C": {"stock": 3, "precio": 80}}
    for h in cruzar(web, erp):
        print(h)
