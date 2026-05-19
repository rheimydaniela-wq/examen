import json
import os
from datetime import datetime


def cargar_configuracion():
    if os.path.exists("config_alertas.json"):
        with open("config_alertas.json", "r") as file:
            return json.load(file)
    else:
        return {
            "porcentaje_alerta_diaria": 50,
            "porcentaje_alerta_semanal": 70
        }


def registrar_gasto():

    categoria = input("Ingrese la categoría del gasto: ")

    while True:
        try:
            monto = float(input("Ingrese el monto del gasto: "))
            break
        except ValueError:
            print("Monto inválido. Por favor, ingrese un número.")

    descripcion = input("Ingrese una descripción del gasto: ")


    fecha_actual = datetime.now().strftime("%Y-%m-%d")
    semana_actual = datetime.now().isocalendar()[1]

    gasto = {
        "categoria": categoria,
        "monto": monto,
        "descripcion": descripcion,
        "fecha": fecha_actual,
        "semana": semana_actual
    }   

  
    if os.path.exists("gastos.json"):

        try:
            with open("gastos.json", "r") as file:
                gastos = json.load(file)

        except json.JSONDecodeError:
            gastos = []

    else:
        gastos = []

    gastos.append(gasto)

    with open("gastos.json", "w") as file:
        json.dump(gastos, file, indent=4)

    print("Gasto registrado exitosamente.")


    verificar_alertas(gastos, fecha_actual, semana_actual)


def verificar_alertas(gastos, fecha_actual, semana_actual):

    config = cargar_configuracion()

    porcentaje_diario = config["porcentaje_alerta_diaria"]
    porcentaje_semanal = config["porcentaje_alerta_semanal"]

    gastos_dia = [
        gasto["monto"]
        for gasto in gastos
        if gasto["fecha"] == fecha_actual
    ]

    total_dia = sum(gastos_dia)


    dias = {}

    for gasto in gastos:
        fecha = gasto["fecha"]

        if fecha not in dias:
            dias[fecha] = 0

        dias[fecha] += gasto["monto"]

    promedios_dias = list(dias.values())

    if len(promedios_dias) > 1:

        promedio_diario = (
            sum(promedios_dias[:-1]) / (len(promedios_dias) - 1)
        )

        limite_diario = promedio_diario + (
            promedio_diario * porcentaje_diario / 100
        )

        if total_dia > limite_diario:
            print("\n⚠ ALERTA DIARIA")
            print("Se superó el umbral diario permitido.")
            print(f"Total del día: ${total_dia}")

    else:
        print("\nAviso: No hay suficiente histórico diario.")

    semanas = {}

    for gasto in gastos:
        semana = gasto["semana"]

        if semana not in semanas:
            semanas[semana] = 0

        semanas[semana] += gasto["monto"]

    promedios_semanas = list(semanas.values())

    total_semana = semanas[semana_actual]

    if len(promedios_semanas) > 1:

        promedio_semanal = (
            sum(promedios_semanas[:-1]) / (len(promedios_semanas) - 1)
        )

        limite_semanal = promedio_semanal + (
            promedio_semanal * porcentaje_semanal / 100
        )

        if total_semana > limite_semanal:
            print("\n⚠ ALERTA SEMANAL")
            print("Se superó el umbral semanal permitido.")
            print(f"Total de la semana: ${total_semana}")

    else:
        print("Aviso: No hay suficiente histórico semanal.")



def listar_gastos():

    if os.path.exists("gastos.json"):

        try:
            with open("gastos.json", "r") as file:
                gastos = json.load(file)

            print("\n===== LISTA DE GASTOS =====")

            for gasto in gastos:
                print(f"Categoría: {gasto['categoria']}")
                print(f"Monto: ${gasto['monto']}")
                print(f"Descripción: {gasto['descripcion']}")
                print(f"Fecha: {gasto['fecha']}")
                print("----------------------------")

        except json.JSONDecodeError:
            print("El archivo JSON está vacío o dañado.")

    else:
        print("No hay gastos registrados.")