"""
Carga masiva · fragmento ilustrativo y simplificado.
Idea: la única entrada es una lista de SKU; el resto sale de reglas y de un
export del sistema de gestión. Salida: CSV listo para importar.
"""
import csv

def cargar_export(ruta):
    with open(ruta, newline="", encoding="utf-8") as f:
        return {fila["sku"]: fila for fila in csv.DictReader(f)}

def validar(fila):
    problemas = []
    if not fila["sku"].isdigit():
        problemas.append("el SKU tiene que ser numérico")
    if not fila.get("nombre"):
        problemas.append("falta el nombre")
    return problemas

def armar_csv(skus, export, salida, encoding="iso-8859-1"):
    columnas = ["sku", "nombre", "categoria", "iva", "peso_kg"]
    errores = []
    # encoding y separador son parte del problema: si se pasan mal, se rompen las tildes
    with open(salida, "w", newline="", encoding=encoding, errors="replace") as f:
        w = csv.DictWriter(f, fieldnames=columnas, delimiter=";", extrasaction="ignore")
        w.writeheader()
        for sku in skus:
            fila = export.get(sku)
            if fila is None:
                errores.append((sku, "no está en el export")); continue
            fila = dict(fila, iva="10.5" if fila.get("categoria") == "libros" else "21")
            if (p := validar(fila)):
                errores.append((sku, ", ".join(p))); continue
            w.writerow(fila)
    return errores            # se imprimen al final: nada falla en silencio

if __name__ == "__main__":
    export = {"1001": {"sku": "1001", "nombre": "Afinador", "categoria": "accesorios", "peso_kg": "0.1"}}
    print(armar_csv(["1001", "9999"], export, "alta.csv"))
