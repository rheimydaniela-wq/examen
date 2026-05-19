import json 
import os

from datetime import datetime
from entrada_gastos import cargar_configuracion 
from entrada_gastos import verificar_alertas    
from entrada_gastos import registrar_gasto
from entrada_gastos import listar_gastos
from total_gastos import calcular_total_gastos
from total_gastos import generar_reporte_gastos
from login import iniciar_sesion

acceso=False
while acceso==False:
    acceso = iniciar_sesion()
    if acceso==True:
        print("Bienvenido al Simulador de Gasto Diario")
        break
    else:
        print("Acceso denegado. Intente nuevamente.")
        


while True:

    print("""
=============================================
          Simulador de Gasto Diario
=============================================
1. Registrar nuevo gasto
2. Listar gastos
3. Calcular total de gastos
4. Generar reporte de gastos
5. Salir
=============================================
""")

    opcion = input("Ingrese una opción: ")

    if opcion == "1":
        registrar_gasto()

    elif opcion == "2":
        listar_gastos()

    elif opcion == "3":
        calcular_total_gastos()

    elif opcion == "4":
        generar_reporte_gastos()
        

    elif opcion == "5":
        print("¡Hasta luego!")
        break

    else:
        print("Opción no válida")  
        
 
  

    
