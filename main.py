from presentacion.menu import mostrar_menu
from negocio.consulta_mascotas import buscar_mascota
from negocio.analisis_climatico import analizar_temperaturas
from negocio.materiales import revisar_stock


def main():
    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            buscar_mascota()

        elif opcion == "2":
            analizar_temperaturas()

        elif opcion == "3":
            revisar_stock()

        elif opcion == "0":
            print("Aplicación finalizada.")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()