from datos.repositorio import materiales, stock_minimo


def revisar_stock():
    print("\nMateriales con stock bajo:")

    hay_faltantes = False

    for material, cantidad in materiales.items():
        if cantidad < stock_minimo:
            print(f"{material}: {cantidad} unidades")
            hay_faltantes = True

    if not hay_faltantes:
        print("Todos los materiales tienen stock suficiente.")