from cliente import Cliente
from producto import Producto
from venta import Venta
from tienda import Tienda

# Crear cliente
print("\n--- Registro de Cliente ---")
nombre_cliente = input("Nombre del cliente: ")
correo_cliente = input("Correo del cliente: ")
saldo_cliente = float(input("Saldo disponible: "))

cliente1 = Cliente(nombre_cliente, correo_cliente, saldo_cliente)

# Crear venta
venta1 = Venta(cliente1)

# Agregar productos
print("\n--- Agregar Productos ---")

while True:
    nombre_producto = input("Nombre del producto: ")
    precio_producto = float(input("Precio del producto: "))
    
    producto = Producto(nombre_producto, precio_producto)
    venta1.agregar_producto(producto)

    continuar = input("¿Agregar otro producto? (s/n): ").lower()
    if continuar != "s":
        break

# Crear tienda y registrar venta
tienda = Tienda("TechStore")
tienda.registrar_venta(venta1)

# Mostrar resultados
print("\n--- Resumen de Venta ---")
print(cliente1.mostrar_info())
print(f"Total de la venta: ${venta1.total():.2f}")
print(f"Ventas registradas: {len(tienda.ventas)}")

if __name__ == "__main__":
    pass