import csv

def main():
    print("Descripcion del programa")
    matriz_strings = leer_archivo()
    if matriz_strings == None: #Si no se encontró la matriz, leer_archivo() va a devolver none, entonces si matriz_stings == None se termina el programa
        print("Saliendo del programa porque no se encontró el archivo...")
        return
    matriz_bien = convertir_matriz(matriz_strings)
    matriz_filtrada = filtrar_lows(matriz_bien)
    repetir_menu(matriz_filtrada)
    imprime_matriz(matriz_filtrada) #nomas para checar si se hizo bien la matriz, despues la quitamos

def leer_archivo(): #aqui nomas faltaria lo de que si no encuentra el archivo imprima que no se encontró el archivo, pero no supe como se hace eso. Creo que es con try
    try:
        with open("Traffic_AIGC_VehicleID_Dataset.csv", "r") as archivo:
            reader = csv.reader(archivo)
            matriz = []
            for fila in reader:
                matriz.append(fila)
            return matriz
    except FileNotFoundError: #si no se encontró el archivo decirle al usuario y regresar None a main()
        print("No se encontró el archivo")
        return

def convertir_matriz(mat):
    for i in range(1, len(mat)):
        for j in range(len(mat[0])):
            if j in [1,2,3,4,5,6,7,8,9]:
                mat[i][j] = float(mat[i][j])
    return mat

def clasificar_datos(mat):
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
            if evento == "sparse_traffic": #Añadimos las variables a la matriz fila
                sparse_traffic.append(fila)
            elif evento == "dense_traffic":
                dense_traffic.append(fila)
            elif evento == "accident":
                accident.append(fila)
            elif evento == "fire":
                fire.append(fila)

    return sparse_traffic, dense_traffic, accident, fire, descartados       

def imprime_matriz(mat):
    for lista in mat:
        for dato in lista:
            print(dato, end="\t")
        print()

def menu():
    op = int(input("""
MENÚ DE OPCIONES
—----------------------------------------------
1. Desplegar un resumen de los datos generados
2. Calcular velocidades y aceleraciones (mínimo, máximo y promedio)
3. Gráfica del número de incidencias por cada clima del tipo de evento de tráfico
4. Promedio de visibilidad ambiental por accidente
5. Salir
Selecciones la opción (1-5): """)) #Para el menu desplegable
    return op
    
def menu_evento(sparse, dense, accident, fire):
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

    if op == 1:
        return sparse, "tráfico esparcido", "sparse_traffic"
    elif op == 2:
        return dense, "tráfico pesado", "dense_traffic"
    elif op == 3:
        return accident, "accidentes de choques", "accident"
    elif op == 4:
        return fire, "accidentes de fuego", "fire"
        
def repetir_menu(sparse, dense, accident, fire, descartados):
    op = menu()
    while True:
        match op:
            case 1:
                datos_generados(sparse, dense, accident, fire, descartados)
                op = menu()
            case 2:
                velocidades_y_aceleraciones(sparse, dense, accident, fire)
                op = menu()
            case 3:
                incidencia_por_clima(sparse, dense, accident, fire)
                op = menu()
            case 4:
                visibilidad_por_accidente(sparse, dense, accident, fire)
                op = menu()
            case 5:
                print("Saliendo del programa…")
                break
            case _:
                op = int(input("ERROR: Opcion invalida. Ingrese un numero valido del 1 al 5: ")) 

def datos_generados(sparse, dense, accident, fire, descartados):
    print(f"""
RESUMEN
—-------------------------------------------------------
Tráfico esparcido: {len(sparse)} eventos
Tráfico pesado: {len(dense)} eventos
Accidentes de choques: {len(accident)} eventos
Accidentes de fuego: {len(fire)} eventos
Datos descartados: {descartados}""")

def velocidades_y_aceleraciones(sparse, dense, accident, fire):
    matriz_evento, nombre_esp, _ = menu_evento(sparse, dense, accident, fire)
    
    velocidades = []
    aceleraciones = []
    for fila in matriz_evento:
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

def incidencia_por_clima(sparse, dense, accident, fire):
    matriz_evento, nombre_esp, nombre_eng = menu_evento(sparse, dense, accident, fire)
    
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
    plt.bar(climas, cantidades)
    plt.title(f"Incidencia por clima ({nombre_eng})")
    plt.ylabel("Número de eventos")
    plt.show()

def visibilidad_por_accidente(sparse, dense, accident, fire):
    categorias = [
        ("Tráfico esparcido", sparse),
        ("Tráfico pesado", dense),
        ("Accidentes de choques", accident),
        ("Accidentes de fuego", fire)
    ]

    resultados = []
    for nombre, matriz in categorias:
        visibilidades = []
        for fila in matriz:
            visibilidades.append(fila[6])
        promedio = sum(visibilidades) / len(visibilidades)
        resultados.append(f"{nombre}: {promedio:.2f}")

    print(f"""
PROMEDIO DE VISIBILIDAD POR ACCIDENTE
—-------------------------------------------------------
{resultados[0]}
{resultados[1]}
{resultados[2]}
{resultados[3]}""")

```

main()
