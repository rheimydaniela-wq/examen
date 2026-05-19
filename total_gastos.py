import json
import os


def calcular_total_gastos():
    
        if os.path.exists("gastos.json"):
    
            try:
                with open("gastos.json", "r") as file:
                    gastos = json.load(file)

                total = sum(gasto["monto"] for gasto in gastos)

                print(f"Total de gastos: ${total}")

            except json.JSONDecodeError:
                print("El archivo JSON está vacío o dañado.")

        else:
            print("No hay gastos registrados.")
            
def generar_reporte_gastos():
    
        if os.path.exists("gastos.json"):
    
            try:
                with open("gastos.json", "r") as file:
                    gastos = json.load(file)

                total = sum(gasto["monto"] for gasto in gastos)

                print("\n===== REPORTE DE GASTOS =====")

                for gasto in gastos:
                    print(f"{gasto['categoria']} -> ${gasto['monto']}")

                print(f"\nTOTAL GENERAL: ${total}")

            except json.JSONDecodeError:
                print("El archivo JSON está vacío o dañado.")

        else:
            print("No hay gastos registrados.")
            
