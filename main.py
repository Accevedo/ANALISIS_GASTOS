from core.analisis import cargar_datos, monto_por_categoria, gasto_por_dia, top5_gastos, promedio_por_dia, gastos_dias_completos
from core.visualizacion import visualizar_monto_categoria, visualiza_gasto_por_dia, visualizar_monto_descripcion,liena_de_tiempo

def mostrar_menu():
    print("Seleccione una opción:")
    print("1. Cargar datos")
    print("2. Monto por categoría")
    print("3. Gasto por día")
    print("4. Top 5 gastos")
    print("5. Promedio por día")
    print("6. Gastos días completos")  # Nueva opción
    print("7. Salir")

while True:
    mostrar_menu()
    opcion = input("Ingrese el número de la opción: ")
    if opcion == "1":
        print(cargar_datos())
    elif opcion == "2":
        print(monto_por_categoria())
        visualizar_monto_categoria()
    elif opcion == "3":
        print(gasto_por_dia())
        visualiza_gasto_por_dia()
    elif opcion == "4":
        print(top5_gastos())
        visualizar_monto_descripcion()
    elif opcion == "5":
        print(promedio_por_dia())
    elif opcion == "6":
        print(gastos_dias_completos())  # Llama a la nueva función
        liena_de_tiempo()

    elif opcion == "7":
        print("Saliendo...")
        break
    else:
        print("Opción no válida. Intente de nuevo.")