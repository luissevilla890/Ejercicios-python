import math

# 1) Datos con los que debemos iniciar:
inventario = {
    "SSD-1TB": {"stock": 8, "costo": 1200.0},
    "RAM-16GB": {"stock": 15, "costo": 650.0},
    "MOUSE-GAMER": {"stock": 10, "costo": 280.0},
}

transacciones = [
    {"tipo": "compra", "sku": "SSD-1TB", "cantidad": 5, "precio_unitario": 1100.0},
    {"tipo": "venta", "sku": "RAM-16GB", "cantidad": 4, "precio_unitario": 950.0},
    {"tipo": "venta", "sku": "MOUSE-GAMER", "cantidad": 12, "precio_unitario": 399.0},
    {"tipo": "compra", "sku": "TECLADO-MEC", "cantidad": 6, "precio_unitario": 700.0},
    {"tipo": "venta", "sku": "TECLADO-MEC", "cantidad": 2, "precio_unitario": 999.0},
    {"tipo": "venta", "sku": "SSD-1TB", "cantidad": 3, "precio_unitario": 1500.0},
    {"tipo": "compra", "sku": "RAM-16GB", "cantidad": 10, "precio_unitario": 600.0},
    {"tipo": "venta", "sku": "RAM-16GB", "cantidad": 30, "precio_unitario": 900.0},
]

#  LAS FUNCIONES OBLIGATORIAS 

def validar_transaccion(transaccion, inventario):
    tipo = transaccion.get("tipo")
    sku = transaccion.get("sku")
    cantidad = transaccion.get("cantidad")
    precio = transaccion.get("precio_unitario")

    if tipo not in ["compra", "venta"]:
        return False, "Tipo de transacción inválido"
    if not sku or not isinstance(sku, str):
        return False, "SKU no válido"
    if not isinstance(cantidad, int) or cantidad <= 0:
        return False, "Cantidad debe ser entero > 0"
    if not (isinstance(precio, (int, float))) or precio <= 0:
        return False, "Precio debe ser > 0"

    if tipo == "venta":
        if sku not in inventario:
            return False, "SKU no existe en inventario"
        if inventario[sku]["stock"] < cantidad:
            return False, "Stock insuficiente para la venta"
    
    return True, ""

def aplicar_compra(inv, trans):
    sku = trans["sku"]
    cantidad_compra = trans["cantidad"]
    precio_unitario = trans["precio_unitario"]

    if sku not in inv:
        inv[sku] = {"stock": 0, "costo": 0.0}
    
    stock_actual = inv[sku]["stock"]
    costo_actual = inv[sku]["costo"]

    # Fórmula: costo_nuevo = ((s1*c1) + (s2*c2)) / (s1+s2)
    numerador = (stock_actual * costo_actual) + (cantidad_compra * precio_unitario)
    denominador = stock_actual + cantidad_compra
    nuevo_costo = numerador / denominador

    inv[sku]["stock"] += cantidad_compra
    inv[sku]["costo"] = nuevo_costo

def aplicar_venta(inv, trans):
    sku = trans["sku"]
    cantidad = trans["cantidad"]
    precio_vta = trans["precio_unitario"]

    ingreso = cantidad * precio_vta
    costo_venta = cantidad * inv[sku]["costo"]
    utilidad = ingreso - costo_venta

    inv[sku]["stock"] -= cantidad
    return ingreso, costo_venta, utilidad

def procesar_transacciones(inv_inicial, lista_trans):
    inv_final = inv_inicial.copy()
    errores = []
    resumen = {"ingresos": 0.0, "costo": 0.0, "utilidad": 0.0}

    for i, t in enumerate(lista_trans):
        es_valida, motivo = validar_transaccion(t, inv_final)
        if es_valida:
            if t["tipo"] == "compra":
                aplicar_compra(inv_final, t)
            else:
                ing, cost, util = aplicar_venta(inv_final, t)
                resumen["ingresos"] += ing
                resumen["costo"] += cost
                resumen["utilidad"] += util
        else:
            errores.append({"indice": i, "transaccion": t, "motivo": motivo})
    
    return inv_final, resumen, errores

# --- EJECUCIÓN Y SALIDA ---

inventario_final, finanzas, lista_errores = procesar_transacciones(inventario, transacciones)

# Generaramos el  archivo TXT en el inventario
with open("reporte_inventario.txt", "w") as f:
    f.write("1. INVENTARIO FINAL ORDENADO POR SKU\n")
    for sku in sorted(inventario_final.keys()):
        item = inventario_final[sku]
        f.write(f"{sku} | stock: {item['stock']} | costo_prom: {round(item['costo'], 2)}\n")

    f.write("\n2. RESUMEN FINANCIERO\n")
    f.write(f"Ingresos totales: {round(finanzas['ingresos'], 2)}\n")
    f.write(f"Costo total: {round(finanzas['costo'], 2)}\n")
    f.write(f"Utilidad total: {round(finanzas['utilidad'], 2)}\n")

    f.write("\n3. ERRORES\n")
    for e in lista_errores:
        f.write(f"Índice {e['indice']}: {e['motivo']} -> {e['transaccion']}\n")

print("Proceso completado. Reporte generado en 'reporte_inventario.txt'")