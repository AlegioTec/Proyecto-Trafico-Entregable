def main():
    print("Descripcion del programa")
    repetir_menu()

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

def repetir_menu():
    op = menu()
    while True:
        match op:
            case 1:
                datos_generados() #nombre de las funciones que vamos a utilizar, creo que como parametro deben de recibir una matriz para tenerlo en cuenta
                op = menu()
            case 2:
                velocidades_y_aceleraciones()
                op = menu()
            case 3:
                incidencia_por_clima()
                op = menu()
            case 4:
                visibilidad_por_accidente()
                op = menu()
            case 5:
                print("Saliendo del programa...")
                break #para terminar la ejecucion
            case _:
                op = int(input("ERROR: Opcion invalida. Ingrese un numero valido del 1 al 5: "))
                
            
def datos_generados():
    print("Descripcion 1")
def velocidades_y_aceleraciones():
    print("Descripcion 2")
def incidencia_por_clima():
    print("Descripcion 3")
def visibilidad_por_accidente():
    print("Descripcion 4")

main()