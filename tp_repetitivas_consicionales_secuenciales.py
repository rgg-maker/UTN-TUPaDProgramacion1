nombre= ""
nombre= input("Ingresa tu nombre:").capitalize()
while not nombre.isalpha() or nombre=="":
    print("Error: Tu nombre no puede contener numerales o espacios.")
    nombre=input("Ingresa tu nombre nuevamente:").capitalize()
apellido= ""
apellido= input("Ingresa tu apellido:").capitalize()
while not apellido.isalpha() or apellido=="":
    print("Error:Tu apellido no puede contener numerales o espacios.")
    apellido=input("Ingresa tu apellido nuevamente:").capitalize()
nombre_completo= nombre + " " + apellido


cantidad=""
cantidad= (input("Introduce la cantidad de productos:"))
while not cantidad.isdigit() or cantidad=="0":
    print("Introduce un valor numerico por encima de cero:")
    cantidad= input("Introduce la cantidad de productos nuevamente:")

cantidad=int(cantidad)
total_sin_descuento=0
total_con_descuento=0
print("Introduce el nombre de cada producto:")
articulos_info=""
for i in range(cantidad):
    productos=input("Producto:")
    while not productos.isalpha() or productos=="":
        print("Error:Respuesta invalida, intentalo nuevamente.")
        productos= input("Producto:")
    precio=(input("Introduce el precio del producto:"))
    while not precio.isdigit() or precio=="0":
        print ("El precio del producto debe ser positivo y mayor a 0")
        precio=(input("Introduce el precio del producto:"))
    precio=int(precio)
    descuento= input("Tiene descuento?(S/N):").lower()
    while descuento!="s" and descuento!="n":
        print("Error:Respuesta invalida, intentalo nuevamente.")
        descuento= input("Tiene descuento?(S/N):").lower()
    if descuento=="s":
        diez_porciento=precio/10
        precio_final=precio-diez_porciento
        print("Con descuento quedo en:",precio_final)   
    elif descuento=="n":
        precio_final=precio
        print("Sin descuento")
    articulos_info+= f" productos{i+1}: {productos} - Precio: {precio_final} - Tiene descuento?(si/no):{descuento}\n"
    total_sin_descuento+=precio
    total_con_descuento+=precio_final
    ahorro_total=total_sin_descuento-total_con_descuento
    promedio=float(total_con_descuento/cantidad)
    
    
print(f'''..................
Cliente:{nombre_completo}
Cantidad de articulos:{cantidad}
{articulos_info}
Total sin descuentos:{total_sin_descuento}
Total con descuentos:{total_con_descuento}
Ahorro total:{ahorro_total}
promedio por producto:{promedio:.2f}
..................''')

#...Acceso al Campus y Menu Seguro...
intento_maximo=3
cont=0 
contraseña="python123"
while True:
    usuario= input("introduzca su tipo de usuario:")
    contraseña_intento=input("introduzca la contraseña:")
    if usuario.lower()=="alumno" and contraseña==contraseña_intento:
        print (f"Tipo de usuario {usuario}, contraseña {contraseña}")
        print("")
        print("-Acceso cedido-")
        pass
        print("")
        print("--Ingresaste al Menú--")
        
        while True:
            opciones=""  
            print("1.Ver estado de inscripción")
            print("2.Cambiar clave")
            print("3.Mostrar mensaje motivacional")
            print("4.Salir")
            opciones= input("Que quieres hacer?:")
            if opciones.isdigit():
                if opciones =="2":
                    while True:
                        print ("introduce una nueva contraseña, con minimo 6 caracteres:")
                        contraseña_nueva= (input(""))
                        if len(contraseña_nueva)<6:
                            print("La contraseña debe tener un minimo  de 6 caracteres:")
                        else:
                            print("Confirma la contraseña:")
                            contraseña_intentos=""
                            contraseña_intentos= (input(""))
                            while contraseña_intentos!=contraseña_nueva:
                                print("Contraseña incorrecta, intentalo nuevamente:")
                                contraseña_intentos= (input(""))
                            if contraseña_intentos==contraseña_nueva:
                                contraseña=contraseña_nueva
                                print("-------------")
                                print(f"contraseña actualizada! La nueva contraseña es {contraseña_intentos}")
                                print("-------------")
                                break
                elif opciones=="1":
                    print("-------------")
                    print("Inscripto.")
                    print("-------------")
                elif opciones=="3":
                    print("-------------")
                    print("--Cada logro comienza con la decision de intentarlo--")
                    print("-------------")
                elif opciones=="4":
                    print("Hasta luego!")
                    break
                else:
                    print("-------------")
                    print("Ingrese una opcion valida (1,2,3 o 4):")
                    print("-------------")
            else:
                    print("-------------")
                    print("Ingrese una opcion valida (1,2,3 o 4):")
                    print("-------------")
                
    else:
        cont += 1 
        resta_de_intentos= intento_maximo-cont 
        print(f"Incorrecto! te quedan {resta_de_intentos} intentos.")
        if cont == intento_maximo: 
            print("-Cuenta bloqueada-")
            break


#Agendar de Turnos con nombres

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""
Lunes=4
Martes=3
dia=""
nombre= ""
paciente=""
nombre= input("Ingresa tu nombre:")
while not nombre.isalpha() or nombre=="":
    print("Error: Tu nombre no puede contener numerales o espacios.")
    nombre=input("Intentalo nuevamente:")
print("Operador:",nombre)
print("---Ingresaste al Menú--")
while True:
    opciones=""
    print("-------------") 
    print("1.Reservar un turno.")
    print("2.Cancelar turno.")
    print("3.Ver agenda del dia.")
    print("4.Ver resumen general.")
    print("5.Cerrar sistema")
    print("-------------")
    opciones= input("Que quieres hacer?:")
    if opciones.isdigit():
        if opciones=="1":
            while True:
                print("Elegir día Lunes(1) Martes(2): ")
                dia=input("")
                if dia=="1":
                    paciente=input("ingresar nombre del paciente: ")
                    while not paciente.isalpha() or paciente=="":
                        print("--El nombre del paciente no puede tener numerales--")
                        paciente=input("ingresar nombre del paciente: ")
                    if paciente.lower()==lunes1.lower() or paciente.lower()==lunes2.lower() or paciente.lower()==lunes3.lower() or paciente.lower()==lunes4.lower():
                        print("-------------")
                        print(f"Error: El paciente {paciente} ya tiene un turno el Lunes")
                    else:
                        if lunes1=="":
                            lunes1=paciente
                            Lunes=Lunes-1
                            print("-------------")
                            print("Paciente agendado: ",paciente)
                            print("-------------")
                        elif lunes2=="":
                            lunes2=paciente
                            Lunes=Lunes-1
                            print("-------------")
                            print("Paciente agendado: ",paciente)
                            print("-------------")
                        elif lunes3=="":
                            lunes3=paciente
                            Lunes=Lunes-1
                            print("-------------")
                            print("Paciente agendado: ",paciente)
                            print("-------------")
                        elif lunes4=="":
                            lunes4=paciente
                            Lunes=Lunes-1
                            print("-------------")
                            print("Paciente agendado: ",paciente)
                            print("-------------")
                        else:
                            print("-No quedan turnos para el Lunes")
                    break
                elif dia=="2":
                    paciente=input("ingresar nombre del paciente: ")
                    while not paciente.isalpha() or paciente=="":
                        print("--El nombre del paciente no puede tener numerales--")
                        paciente=input("ingresar nombre del paciente: ")
                    if paciente.lower()==martes1.lower() or paciente.lower()==martes2.lower() or paciente.lower()==martes3.lower():
                        print("-------------")
                        print(f"Error: El paciente {paciente} ya tiene un turno el Martes")
                    else:
                        if martes1=="":
                            martes1=paciente
                            Martes=Martes-1
                            print("-------------")
                            print("Paciente agendado: ",paciente)
                            print("-------------")
                        elif martes2=="":
                            martes2=paciente
                            Martes=Martes-1
                            print("-------------")
                            print("Paciente agendado: ",paciente)
                            print("-------------")
                        elif martes3=="":
                            martes3=paciente
                            Martes=Martes-1
                            print("-------------")
                            print("Paciente agendado: ",paciente)
                            print("-------------")
                        else:
                            print("No quedan turnos para el Martes")
                    break
                else:
                    print("--Ingrese una opcion valida--")
        elif opciones=="2":
            print("Ingrese los siguientes datos para cancelar:")
            print("Para volver al menu utiliza: salir")
            while True:
                intento_dia=input("Dia reservado Lunes(1) Martes(2):")
                if intento_dia.lower()=="salir":
                    print("--Volviendo al menu--")
                    break
                intento_paciente=input("Nombre del paciente:")
                if intento_paciente.lower()=="salir":
                    print("--Volviendo al menu--")
                    break
                if intento_dia=="1":
                    if intento_paciente.lower()==lunes1.lower():
                        lunes1=""
                        Lunes=Lunes+1
                        print("-------------")
                        print("--Dia agendado cancelado--")
                        print("-------------")
                        break
                    elif intento_paciente.lower()==lunes2.lower():
                        lunes2=""
                        Lunes=Lunes+1
                        print("-------------")
                        print("--Dia agendado cancelado--")
                        print("-------------")
                        break
                    elif intento_paciente.lower()==lunes3.lower():
                        lunes3=""
                        Lunes=Lunes+1
                        print("-------------")
                        print("--Dia agendado cancelado--")
                        print("-------------")
                        break
                    elif intento_paciente.lower()==lunes4.lower():
                        lunes4=""
                        Lunes=Lunes+1
                        print("-------------")
                        print("--Dia agendado cancelado--")
                        print("-------------")
                        break
                    else:
                        print("-------------")
                        print("--Dia y/o pacientes no coexistentes--")
                        print("-------------")
                        break
                elif intento_dia=="2":
                    if intento_paciente.lower()==martes1.lower():
                        martes1=""
                        Martes=Martes+1
                        print("-------------")
                        print("--Dia agendado cancelado--")
                        print("-------------")
                        break
                    elif intento_paciente.lower()==martes2.lower():
                        martes2=""
                        Martes=Martes+1
                        print("-------------")
                        print("--Dia agendado cancelado--")
                        print("-------------")
                        break
                    elif intento_paciente.lower()==martes3.lower():
                        martes3=""
                        Martes=Martes+1
                        print("-------------")
                        print("--Dia agendado cancelado--")
                        print("-------------")
                        break
                    else:
                        print("-------------")
                        print("--Dia y/o pacientes no coexistentes--")
                        print("-------------")
                        break
                else:
                    print("--Dia no valido--")
        elif opciones=="3":
            print("-------------")
            print("Agenda del Lunes:")
            if lunes1=="":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:",lunes1)
            if lunes2=="":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:",lunes2)
            if lunes3=="":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:",lunes3)
            if lunes4=="":
                print("Turno 4: (libre)")
            else:
                print("Turno 4:",lunes4)
            print("Agenda del Martes:")
            if martes1=="":
                print("Turno 1: (libre)")
            else:
                print("Turno 1:",martes1)
            if martes2=="":
                print("Turno 2: (libre)")
            else:
                print("Turno 2:",martes2)
            if martes3=="":
                print("Turno 3: (libre)")
            else:
                print("Turno 3:",martes3)
            print("-------------")
        elif opciones=="4":
            lunes_ocupados = 4 - Lunes
            martes_ocupados = 3 - Martes
            print("-------------")
            print("--- Resumen general ---")
            print(f"Lunes- Ocupados: {lunes_ocupados} Disponibles: {Lunes}")
            print(f"Martes- Ocupados: {martes_ocupados} Disponibles: {Martes}")
            print("-------------")
            if lunes_ocupados > martes_ocupados:
                print("Día con más turnos asignados: Lunes")
            elif martes_ocupados > lunes_ocupados:
                print("Día con más turnos asignados: Martes")
            else:
                print("-------------")
                print("Empate: Ambos días tienen la misma cantidad de turnos ocupados.")
                print("-------------")
        elif opciones=="5":
            print("_Sistema cerrado--")
            break
            
#“Escape Room: La Bóveda”
print("Sos un agente que intenta abrir una bóveda con 3 cerraduras. Tenés energía y tiempo limitados.")
print("Si abrís las 3 cerraduras antes de quedarte sin energía o sin tiempo, ganás.")
forzar_max=0
juego_activo = True
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
nombre=""
nombre=input("Introduce tu nombre:")
while not nombre.isalpha() or nombre=="":
    print("--Tu nombre no puede contener caracteres numericos o espacios vacios--")
    nombre= input("vuelve a intentarlo:")
else:
    print("Agente:",nombre)
    

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not (alarma and tiempo <= 3):
    print("----MENU----")
    opcion=""
    print("1.Forzar cerradura.")
    print("2.Hackear panel.")
    print("3:Descansar.")
    print("------------")
    opcion=input("Qué quieres hacer?")
    if opcion.isdigit():
        if opcion=="1":
            print("-forzas la cerradura-")
            energia-=20
            tiempo-=2
            print("energia:",energia)
            print("tiempo:",tiempo)
            forzar_max += 1
            if forzar_max == 3:
                alarma = True
                print("-- ¡REGLA ANTI-SPAM! La cerradura se trabó y se encendió la alarma automaticamente --")
                forzar_max = 0
            else:
                if energia < 40:
                    print("--Riesgo de alarma--")
                    riesgo = input("Escoje un numero entre 1 y 3: ")
                    while (not riesgo.isdigit()) or (riesgo!= "1" and riesgo!= "2" and riesgo!= "3"):
                        print("ingresa una opcion valida (1, 2 o 3).")
                        riesgo = input("Escoje un numero entre 1 y 3: ")
                    if riesgo == "3":
                        alarma = True
                        print("--Has encendido la alarma--")
                    else:  
                        cerraduras_abiertas += 1
                        print("--Has abierto una cerradura--")
                
        elif opcion=="2":
            print("-hackeas el panel-")
            energia-=10
            tiempo-=3
            print("energia:",energia)
            print("tiempo:",tiempo)
            for i in range (4):
                codigo_parcial += "A" 
                print("Hackeando... progreso actual:", codigo_parcial)
                if len(codigo_parcial) >= 8:
                    cerraduras_abiertas+=1
                    print("--Has abierto una cerradura--")
                pass
        elif opcion=="3":
            print("-descansas-")
            forzar_max=0
            energia+=15
            tiempo-=1
            if energia>100:
                energia=100
            print("--Descansando--")
            print("energia:",energia)
            print("tiempo:",tiempo)
            if alarma==True:
                energia-=10
                print("--Alarma esta encendida--")
                print("energia:",energia)
                print("tiempo:",tiempo)
        else:
            print("---ingresa una opcion valida---")
        if cerraduras_abiertas == 3:
            print("---VICTORIA---")
            juego_activo = False
    else:
        print("---ingresa una opcion valida---")
if cerraduras_abiertas == 3:
    print("---VICTORIA---")
    juego_activo = False
elif alarma==True and tiempo <= 3 and cerraduras_abiertas < 3:
    print("---tiempo agotado, la alarma te delato---")
    print("---Boveda bloqueada---")
    print("---DERROTA---")
    juego_activo = False
else:
    print("---DERROTA---")
#“Escape Room:"La Arena del gladiador"
print("--- BIENVENIDO A LA ARENA ---")

nombre=""
nombre=input("Ingresa tu nombre: ")
while not nombre.isalpha() or nombre=="":
    print("Error: Solo se permiten letras.")
    nombre=input("Ingresa tu nombre: ")
juego_activo=True
HP=100
vida_enemigo=100
pociones=3
ataque=15
daño_enemigo=12
turno_gladiador=True

print("Gladiador:",nombre)
print("HP:", HP)
print("Pociones disponibles:",pociones)
print("Tu ataque es de:",ataque)
print("")
print("--Tu mision es derrotar al enemigo!--")
print("HP del enemigo:",vida_enemigo)
print(f"Ataque del enemigo: {daño_enemigo} de HP")
print("---Si el enemigo tiene menos de 20 HP, tu ataque será crítico---")
print("")

while juego_activo and HP>0 and vida_enemigo>0:
    print(".....Menu.....")
    print("---------")
    print("1.Ataque Pesado")
    print("2.Ráfaga Veloz")
    print("3.Curar")
    print("---------")
    opcion=input("Qué quieres hacer?: ")
    if opcion.isdigit():
        opcion=int(opcion)
        if opcion==1:
            print("---Atacas al enemigo---")
            if vida_enemigo<20:
                daño=ataque*1.5
                print(f"---GOLPE CRITICO! Le causaste {daño:.1f} de daño---")
                vida_enemigo-=daño
            else:
                vida_enemigo-=ataque
                print("Le causaste",ataque,"de daño")
            print("Vida del enemigo:",vida_enemigo)
            
            if vida_enemigo<=0:
                print("...---GANASTE EL JUEGO---...")
                juego_activo=False
                break
                
            print("---El enemigo te ataca---")
            HP-=daño_enemigo
            print("HP:",HP)
            if HP<=0:
                print("---DERROTA---")
                juego_activo=False
                break
                
        elif opcion==2:
            print("---Inicias una ráfaga de golpes---")
            for i in range(3):
                vida_enemigo-=5
                print("> Golpe conectado por 5 de daño")
            print("---Ráfaga completada---")
            print("Vida del enemigo:",vida_enemigo)
            
            if vida_enemigo<=0:
                print("...---GANASTE EL JUEGO---...")
                juego_activo=False
                break
                
            print("---El enemigo te ataca---")
            HP-=daño_enemigo
            print("HP:",HP)
            if HP<=0:
                print("---DERROTA---")
                juego_activo=False
                break
                
        elif opcion==3:
            if pociones>0:
                print("---Tomas una pocion---")
                HP+=30
                if HP>100:
                    HP=100
                pociones-=1
                print("Recuperas +30 de HP")
                print("HP actual:",HP)
                print("Pociones disponibles:",pociones)
            else:
                print("---No te quedan pociones disponibles---")
                print("---Pierdes el turno---")
                
            print("---El enemigo te ataca---")
            HP-=daño_enemigo
            print("HP:",HP)
            if HP<=0:
                print("---DERROTA---")
                juego_activo=False
                break
                
        else:
            print("----Elige una opcion valida (1,2 o 3)----")
    else:
        print("----Elige una opcion valida (1,2 o 3)----")

if HP<=0:
    print("---DERROTA. Has muerto en combate---")
elif vida_enemigo<=0:
    print("---VICTORIA! Has ganado la batalla---")

print("---FIN DEL JUEGO---")
