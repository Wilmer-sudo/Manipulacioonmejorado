# main.py

from servicios.inventario import Inventario


def mostrar_menu():
    print("\n====== SISTEMA DE INVENTARIO ======")
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto")
    print("5. Listar inventario")
    print("6. Salir")
    print("===================================")


def main():
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                id_producto = input("Ingrese ID: ")
                nombre = input("Ingrese nombre: ")
                cantidad = int(input("Ingrese cantidad: "))
                precio = float(input("Ingrese precio: "))
                inventario.añadir_producto(id_producto, nombre, cantidad, precio)

            elif opcion == "2":
                id_producto = input("Ingrese ID del producto a eliminar: ")
                inventario.eliminar_producto(id_producto)

            elif opcion == "3":
                id_producto = input("Ingrese ID del producto a actualizar: ")

                nueva_cantidad = input("Nueva cantidad (Enter para omitir): ")
                nuevo_precio = input("Nuevo precio (Enter para omitir): ")

                nueva_cantidad = int(nueva_cantidad) if nueva_cantidad else None
                nuevo_precio = float(nuevo_precio) if nuevo_precio else None

                inventario.actualizar_producto(id_producto, nueva_cantidad, nuevo_precio)

            elif opcion == "4":
                nombre = input("Ingrese nombre a buscar: ")
                inventario.buscar_por_nombre(nombre)

            elif opcion == "5":
                inventario.mostrar_inventario()

            elif opcion == "6":
                print("👋 Saliendo del sistema...")
                break

            else:
                print("❌ Opción inválida.")

        except ValueError:
            print("❌ Error: Entrada inválida. Verifique los datos ingresados.")

        except Exception as e:
            print("❌ Error inesperado:", e)


if __name__ == "__main__":
    main()