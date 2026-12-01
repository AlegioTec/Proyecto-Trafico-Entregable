"""
Hecho por:
Darell Alejandro Gonzalez Castro
Juan Jose Chavez Gutierrez
Alejandro Jimenez Chavez
"""

import csv
import matplotlib.pyplot as plt

def main(): #Juanjo
    print("Este programa convierte la información de una base de datos en formato csv a matrices para analizar los datos de tráficos y poderlos procesar para ayudar a la prevención de accidentes.")
    matriz_strings = leer_archivo()
    if matriz_strings == None: #Si no se encontró la matriz, leer_archivo() va a devolver none, entonces si matriz_strings == None se termina el programa
        print("Saliendo del programa porque no se encontró el archivo...")
        return
    matriz_bien = convertir_matriz(matriz_strings)
    trafico_esp, trafico_dns, accidentes, fuego, descartados = clasificar_datos(matriz_bien)
    repetir_menu(trafico_esp, trafico_dns, accidentes, fuego, descartados)
    #imprime_matriz(matriz_bien)

def leer_archivo(): #Guardar los datos del archivo en una matriz
    #Alex
    try:
        with open("Traffic_AIGC_VehicleID_Dataset.csv", "r") as archivo:
            reader = csv.reader(archivo)
            matriz = []
            for fila in reader:
                matriz.append(fila)
            return matriz
    except FileNotFoundError: #si no se encontró el archivo decirle al usuario y regresar None a main()
        print("No se encontró el archivo Traffic_AIGC_VehicleID_Dataset.csv")
        return

def convertir_matriz(mat): #convertir los datos númericos a float
    #Alex
    for i in range(1, len(mat)):
        for j in range(len(mat[0])):
            if j in [1,2,3,4,5,6,7,8,9]:
                mat[i][j] = float(mat[i][j])
    return mat

def clasificar_datos(mat): #Separar la matriz con todos los datos en cuatro matrices, una por tipo de evento. Se descartan las lecturas de baja resolución
    #Darell
    sparse_traffic = []
    dense_traffic = []
    accident = []
    fire = []
    descartados = 0 #Creamos un contador para mostrar los lows en descartados

    for i in range(1, len(mat)):
        fila = mat[i]
        calidad = fila[13]
        evento = fila[12]

        if calidad == "Low":
            descartados += 1
        else:
            if evento == "sparse_traffic": #Añadimos los datos de la lista fila a su matriz correspondiente
                sparse_traffic.append(fila)
            elif evento == "dense_traffic":
                dense_traffic.append(fila)
            elif evento == "accident":
                accident.append(fila)
            elif evento == "fire":
                fire.append(fila)

    return sparse_traffic, dense_traffic, accident, fire, descartados       

"""
Para consultar las matrices, pero son muy largas para mostrarlas al usuario entonces no es una función que se pueda ejecutar
def imprime_matriz(mat):
    for lista in mat:
        for dato in lista:
            print(dato, end="\t")
        print()
"""

def menu(): #Desplegar el menú y pedirle al usuario que seleccione una opción
    #Alex
    op = int(input("""
MENÚ DE OPCIONES
—----------------------------------------------
1. Desplegar un resumen de los datos recabados
2. Calcular velocidades y aceleraciones (mínimo, máximo y promedio)
3. Gráfica del número de incidencias por cada clima del tipo de evento de tráfico
4. Promedio de visibilidad ambiental por accidente
5. Salir
Selecciones la opción (1-5): """)) 
    return op
    
def menu_evento(sparse, dense, accident, fire): #El usuario elige que tipo de evento quiere consultar
    #Darell
    op = int(input("""
MENÚ DE EVENTO
—-----------------------------------------
1. Tráfico esparcido
2. Tráfico pesado
3. Accidentes de choques
4. Accidentes de fuego
Selecciones la opción de la cual desea saber las métricas: """))
    
    while op < 1 or op > 4:
        op = int(input("ERROR: Opcion invalida. Ingrese un numero del 1 al 4: "))

    #Cada opción regresa la matriz del tipo de evento, su nombre en español y su nombre del archivo 
    if op == 1:
        return sparse, "tráfico esparcido", "sparse_traffic"
    elif op == 2:
        return dense, "tráfico pesado", "dense_traffic"
    elif op == 3:
        return accident, "accidentes de choques", "accident"
    elif op == 4:
        return fire, "accidentes de fuego", "fire"
        
def repetir_menu(sparse, dense, accident, fire, descartados): #Dependiendo de la opción que seleccione el usuario se ejecuta una función diferente, se repite hasta que el usuario escriba 5
    #Alex
    op = menu()
    while True:
        match op:
            case 1:
                datos_generados(sparse, dense, accident, fire, descartados)
            case 2:
                velocidades_y_aceleraciones(sparse, dense, accident, fire)
            case 3:
                incidencia_por_clima(sparse, dense, accident, fire)
            case 4:
                visibilidad_por_accidente(sparse, dense, accident, fire)
            case 5:
                print("Saliendo del programa…")
                break
            case _:
                print("ERROR: Opcion invalida. Ingrese un número válido del 1 al 5. ")
        op = menu()
            

def datos_generados(sparse, dense, accident, fire, descartados): #Imprime cuantos eventos pasaron por cada tipo y cuantas lecturas fueron descartadas
    #Darell
    print(f"""
RESUMEN
—-------------------------------------------------------
Tráfico esparcido: {len(sparse)} eventos
Tráfico pesado: {len(dense)} eventos
Accidentes de choques: {len(accident)} eventos
Accidentes de fuego: {len(fire)} eventos
Datos descartados: {descartados}""")

def velocidades_y_aceleraciones(sparse, dense, accident, fire): #Calcula velocidades y aceleraciones mínimas, máximas y promedio
    #Juanjo
    matriz_evento, nombre_esp, _ = menu_evento(sparse, dense, accident, fire)
    
    velocidades = []
    aceleraciones = []
    for fila in matriz_evento:
        #Se guardan todas las velocidades y todas las aceleraciones en sus respectivas listas para posteriormente utilizar las funciones min(), max(), sum() y len()
        velocidades.append(fila[1])
        aceleraciones.append(fila[4])

    print(f"""
Estadísticas para {nombre_esp}
—-------------------------------------------------------
Velocidad:
mínima: {min(velocidades):.2f}
máxima: {max(velocidades):.2f}
promedio: {sum(velocidades)/len(velocidades):.2f}
Aceleración:
mínima: {min(aceleraciones):.2f}
máxima: {max(aceleraciones):.2f}
promedio: {sum(aceleraciones)/len(aceleraciones):.2f}""")

def incidencia_por_clima(sparse, dense, accident, fire): #Calcula cuantos incidentes por tipo de evento ocurrieron en qué clima
    #Juanjo
    matriz_evento, nombre_esp, nombre_eng = menu_evento(sparse, dense, accident, fire)
    
    #Se crea un contador por cada tipo de clima, todos empiezan en 0
    clear = 0
    foggy = 0
    rainy = 0

    for fila in matriz_evento:
        clima = fila[10]
        if clima == "Clear":
            clear += 1
        elif clima == "Foggy":
            foggy += 1
        elif clima == "Rainy":
            rainy += 1

    print(f"""
INCIDENCIAS POR CLIMA de {nombre_esp.capitalize()}
—-------------------------------------------------------
Clear: {clear} eventos
Foggy: {foggy} eventos
Rainy: {rainy} eventos""")

    climas = ["Clear", "Foggy", "Rainy"]
    cantidades = [clear, foggy, rainy]
    plt.bar(climas, cantidades) #Dibuja una gráfica de barras por cada clima, la altura es el número de incidencias
    plt.title(f"Incidencia por clima ({nombre_eng})")
    plt.ylabel("Número de ocurrencias")
    plt.xlabel("Clima")
    plt.show()

def visibilidad_por_accidente(sparse, dense, accident, fire): #Calcula el promedio del indice de visibilidad de los 4 tipos de eventos
    #Alex
    categorias = [
        ("Tráfico esparcido", sparse),
        ("Tráfico pesado", dense),
        ("Accidentes de choques", accident),
        ("Accidentes de fuego", fire)
    ]

    resultados = [] #resultados va a guardar el nombre del evento y el promedio de visibilidad para imprimirlo posteriormente, es una lista porque guarda a todos los eventos
    for nombre, matriz in categorias:
        visibilidades = []
        for fila in matriz:
            visibilidades.append(fila[6])
        promedio = sum(visibilidades) / len(visibilidades)
        resultados.append(f"{nombre}: {promedio:.2f}")

    print(f"""
PROMEDIO DE VISIBILIDAD POR EVENTO
—-------------------------------------------------------
{resultados[0]}
{resultados[1]}
{resultados[2]}
{resultados[3]}""")

main()