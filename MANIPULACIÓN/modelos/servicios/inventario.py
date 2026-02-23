# servicios/inventario.py

import os
from modelos.producto import Producto


class Inventario:
    """
    Clase encargada de gestionar productos y almacenamiento en archivo.
    """

    def __init__(self, archivo="inventario.txt"):
        self.productos = []
        self.archivo = archivo
        self.cargar_desde_archivo()

    # ==============================
    # MÉTODOS DE ARCHIVO
    # ==============================

    def cargar_desde_archivo(self):
        """
        Carga los productos desde el archivo al iniciar el sistema.
        """
        try:
            if not os.path.exists(self.archivo):
                # Si no existe, lo crea vacío
                open(self.archivo, "w").close()
                return

            with open(self.archivo, "r", encoding="utf-8") as file:
                for linea in file:
                    try:
                        id_producto, nombre, cantidad, precio = linea.strip().split(",")
                        producto = Producto(
                            id_producto,
                            nombre,
                            int(cantidad),
                            float(precio)
                        )
                        self.productos.append(producto)
                    except ValueError:
                        print("⚠ Línea corrupta ignorada:", linea.strip())

        except PermissionError:
            print("❌ Error: No tienes permisos para leer el archivo.")

        except Exception as e:
            print("❌ Error inesperado al cargar archivo:", e)

    def guardar_en_archivo(self):
        """
        Guarda todos los productos actuales en el archivo.
        """
        try:
            with open(self.archivo, "w", encoding="utf-8") as file:
                for producto in self.productos:
                    file.write(producto.to_line())

            print("💾 Cambios guardados en el archivo correctamente.")

        except PermissionError:
            print("❌ Error: No tienes permisos para escribir en el archivo.")

        except Exception as e:
            print("❌ Error inesperado al guardar archivo:", e)

    # ==============================
    # MÉTODOS DE GESTIÓN
    # ==============================

    def añadir_producto(self, id_producto, nombre, cantidad, precio):
        for producto in self.productos:
            if producto.get_id() == id_producto:
                print("❌ Error: El ID ya está registrado.")
                return

        nuevo_producto = Producto(id_producto, nombre, cantidad, precio)
        self.productos.append(nuevo_producto)
        print("✅ Producto añadido correctamente.")
        self.guardar_en_archivo()

    def eliminar_producto(self, id_producto):
        for producto in self.productos:
            if producto.get_id() == id_producto:
                self.productos.remove(producto)
                print("✅ Producto eliminado correctamente.")
                self.guardar_en_archivo()
                return

        print("❌ Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for producto in self.productos:
            if producto.get_id() == id_producto:
                if nueva_cantidad is not None:
                    producto.set_cantidad(nueva_cantidad)
                if nuevo_precio is not None:
                    producto.set_precio(nuevo_precio)

                print("✅ Producto actualizado correctamente.")
                self.guardar_en_archivo()
                return

        print("❌ Producto no encontrado.")

    def buscar_por_nombre(self, nombre_busqueda):
        encontrados = [
            producto for producto in self.productos
            if nombre_busqueda.lower() in producto.get_nombre().lower()
        ]

        if encontrados:
            for producto in encontrados:
                print(producto)
        else:
            print("❌ No se encontraron productos.")

    def mostrar_inventario(self):
        if not self.productos:
            print("📦 El inventario está vacío.")
            return

        for producto in self.productos:
            print(producto)