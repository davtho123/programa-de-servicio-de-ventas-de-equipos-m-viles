#Inicio del programa
 
 
#Titulo del programa
print("TELECOMUNICACIONES MÓVILES S.A.")
print("=======================================")
print("Servicio de Ventas de Equipo Móviles")
print("")
#Definición de variables
tipoCliente=0
tipoCel=0
precio=0
costo=0
itbm=0
monto=0
#Captura de valores
print("Introduzca el Tipo de Celular que desea Comprar:")
print("----------------------------------------------")
print("1-Samsung")
print("2-Huawei")
print("3.iPhone")
print("---------------------------------------------")
tipoCel=input("Especifique Aquí: ")
print("")
print("Introduzca el Tipo de Cliente")
print("----------------------------------------------")
print("R-regular")
print("C-Corporativo")
print("-----------------------------------------------")
tipoCliente=input("Especifique Aquí: ")
precio=float(input("Introduzca el precio del Celular a comprar: "))
print("")
#Calculos y procesos
if tipoCliente=="R":
   descuento = 0
elif tipoCel=="1":
    descuento = 5
elif tipoCel=="2":
    descuento=15
elif tipoCel=="3":
    descuento=25
else:
    descuento=0

costo = (precio*(1-(descuento/100)))
itbm = (costo*0.07)
monto = (costo+itbm)
costo= round(costo,2)
itbm= round(itbm,2)
monto=round(itbm,2)

#Retorno de Resultados
print("ESTADO DE CUENTA")
print("-----------------------------------------------------------")
print("EL precio Original del Articulo al Comprar es de:",precio)
print("EL costo del Articulo al Comprar es de:",costo) 
print("El monto de ITBM es de",itbm)
print("EL a pagar es de", monto)
print("------------------------------------------------------------") 
#Fin del Programa
print("ESTE PROGRAMA HA FINALIZADO")