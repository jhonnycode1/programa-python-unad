# Nombre del estudiante: Jhonny Leonardo Sarmiento Tavera
# Grupo: 213022B_2204
# Programa: Ingeniería en Inteligencia Artificial y Ciencia de Datos
# Problema 1: Una matriz almacena datos de sesiones de clientes en una plataforma digital [ID del Cliente, Duración de la sesión (en segundos), Número de clics] para evaluar el nivel de compromiso de cada sesión.
# Código Fuente: autoría propia


# Defino la función que recibe la duración y los clics de una sesión y retorna su clasificación según los parámetros
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def main():
    # en la matriz establezco los parámetros que requiere la función y que me suministra el programa cada fila de la matriz es una sesión:
    # [ID del cliente, duración en segundos, número de clics]
    sesiones = [
        ["ID001", 300, 15],
        ["ID002", 100, 6],
        ["ID003", 240, 2],
        ["ID004", 60, 2],
        ["ID005", 240, 12],
    ]
    print("Informe de compromiso de sesiones")
    # El ciclo for recorre toda la infomación contenida en la matriz y se la pasa a la función clasificar_compromiso y le entrega los parámetros de duración y clics y luego procede a imprimir el resultado de cada cliente
    for id_cliente, duracion, clics in sesiones:
        nivel = clasificar_compromiso(duracion, clics)
        print(f"Cliente {id_cliente}: {nivel}")


if __name__ == "__main__":
    main()
