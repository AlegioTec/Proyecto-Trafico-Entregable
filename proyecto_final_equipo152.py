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

def filtrar_lows(mat): #para quitar los datos que tengan low
    matriz = [] #cree una nueva matriz para poner todos los datos que no son low
    for lista in mat:
        if lista[13] != "Low":
            matriz.append(lista)
    return matriz        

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

def repetir_menu(mat):
    op = menu()
    while True:
        match op:
            case 1:
                datos_generados(mat) #nombre de las funciones que vamos a utilizar, creo que como parametro deben de recibir una matriz para tenerlo en cuenta
                op = menu()
            case 2:
                velocidades_y_aceleraciones(mat)
                op = menu()
            case 3:
                incidencia_por_clima(mat)
                op = menu()
            case 4:
                visibilidad_por_accidente(mat)
                op = menu()
            case 5:
                print("Saliendo del programa...")
                break #para terminar la ejecucion
            case _:
                op = int(input("ERROR: Opcion invalida. Ingrese un numero valido del 1 al 5: "))
                
            
def datos_generados(mat):
    print("Descripcion 1")
def velocidades_y_aceleraciones(mat):
    print("Descripcion 2")
def incidencia_por_clima(mat):
    print("Descripcion 3")
def visibilidad_por_accidente(mat):
    print("Descripcion 4")

main()
