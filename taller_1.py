3 # suma 1..100 calcular la suma de los numeros del 1 al 100 usando un cumulador

suma = 0 
for i in range(1, 101):
    suma = suma + i
print("la suma de 1 a 100 es:",suma ) 


4 # Pares 1..20(continue) Recorrer del 1 al 20 e imprimir solo los pares,saltndo los impares

for i in range(1, 21):
    if i % 2 == 0: 
        continue
    print(i)         


5 # Tabla del 7 Imprimirla tabla del 7 desde 7x1 hasta 7x10

for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")
    
    
1 # Contar del 1 al 10 Imprime en una sola linea: 1 2 3... 10 usando for y range

for i in range (1 , 11):
    print(i)
    
    
2 # cuenta regresiva con for Imprime del 10 al 1 en ua sola linea usando range descendente

for i in range(10, 0, -1):
    print(i)     
    
    
    
6 # Promedio de N numeros pedir un numero N, luego leer N numeros y calcular su promedio

N = int(input(" cuantos valores van a igresar:"))
suma = 0.0
for i in range(N):
    v = float(input(f"valor {i+1}: "))
    suma = suma 
if N > 0:
    promedio = suma / N 
    print("promedio:", promedio)
else: 
    print("N no puede ser mayor que 0")   
    
    
# 7 # cuenta regresiva con while pide un numero n y muestra n a 0 con while

# n = int(input("ingrese un numero:"))
# while N >= 0:
#     print(n)
#     n = 0 
    
    
    
8 # suma hasta 0 pedir montos,sumar mientras no sea 0. cuando ingresen 0, mostrar total y cantidad

suma = 0
cantidad = 0
while True:
    monto = float(input("ingresar un monto (0 para terminar):"))
    if monto == 0:
        break
    suma = monto
    contador = 1
    print(f"cantidad de montos: {contador}")
    print (f"total: {suma}")  
    
    
    
9 # validacion simple de nota pide una nota entre 0 y 5 si es valida, repite hasta que sea valida. Al final imprime la nota valida


nota = -1
while nota <0 or nota > 5:
    nota = float(input("pedir una nota entre 0 y 5: "))
print(f"ingresar nota valida: {nota}")



10 # bandera de busqueda 

encontro = False
while True:
    nombre = input("agregar un nombre(ENTRER para terminar): ")
    if nombre == "":
        break
    n = nombre.strip().lower()
    if n.startswith('a'):
        encontro = True
        
        
if encontro:
    print("se enuentra al menos un nombre que empieza por A ")
else:
    print("no se puedo encontrar ningun nombre que empiece por A ") 
    
    
11 # Menu basico (while true + break)
total = 0.0

while True:
    print("\nmenu:")
    print("1 sumar al total")
    print("2 ver total")
    print("0 salir")
    
    op =input("tomar una opcion").strip()
    
    if op == "1":
        datos = float(input("ingresar un numero: "))
        total = total + datos
        
    elif op == "2":
        print("total actual:", total)
    elif op == "0":
        break
    else:
        print("opcion invalida, intente de nuevo")     
         
      
12 # Minimo y Maximo (sentinela vacio)

minimo = None
maximo = None

while True:
    s = input("numero(ENTER para terminar):")
    if s == "":
        break
    numero = float (s)
    
    if minimo is None or numero < minimo:
        minimo = numero
    if maximo is None or numero > maximo:
        maximo = numero
        
if minimo is None:
    print("no se ingresaron datos")
    
else:
    print("minimo ingresado:", minimo)
    print("maximo ingresado", maximo)                