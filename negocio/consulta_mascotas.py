from datos.repositorio import mascotas


def buscar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")

    encontrada = False

    for mascota in mascotas:
        if mascota["nombre"].lower() == nombre.lower():
            print("\nMascota encontrada")
            print(f"Nombre: {mascota['nombre']}")
            print(f"Especie: {mascota['especie']}")
            print(f"Edad: {mascota['edad']} años")
            encontrada = True
            break

    if not encontrada:
        print("Mascota no encontrada.")