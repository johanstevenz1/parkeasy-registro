clientes = []  # Lista para guardar los clientes

def registrar_cliente():
    nombre = input("Ingresar nombre: ")
    placa = input("Ingresar la placa del vehículo: ")

    cliente = {"nombre": nombre, "placa": placa}
    clientes.append(cliente)
    print("Registro exitoso")

def mostrar_clientes():
    if len(clientes) == 0:
        print("No hay clientes registrados todavía.")
    else:
        print("\n Lista de clientes registrados:")
        for c in clientes:
            print(f"Nombre: {c['nombre']} | Placa: {c['placa']}")

# Programa principal
while True:
    print("\n--- Menú Registro ---")
    print("1. Registrar cliente")
    print("2. Ver clientes")
    print("3. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        registrar_cliente()
    elif opcion == "2":
        mostrar_clientes()
    elif opcion == "3":
        print("Cerrando el sistema de registro")
        break
    else:
        print("Opción inválida")
