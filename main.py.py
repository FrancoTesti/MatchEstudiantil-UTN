#--> TP ALGORITMOS N3 <--#
#Integrantes:
#grupo[0] = Sacchetti Camila
    #grupo[1] = Salomón Emanuel
        #grupo[2] = Scollo Renzo
            #grupo[3] = Testi Franco

import random
from colorama import Fore, Back, Style, init
init(autoreset=True)
import os
import pickle
import os.path
from pwinput import pwinput
from datetime import datetime

class Moderador:
    def __init__(self):
        self.idmod = 0 #Entero
        self.emailmod = "" #32 caracteres
        self.contraseñamod = "" #32 caracteres
        self.estado = False #Booleano
        self.repi = 0 #Entero
        self.repa = 0 #Entero
        
class Estudiante:
    def __init__(self):
        self.id = 0 #entero
        self.email = "" #32 caracteres
        self.nombre = "" #32 caracteres
        self.sexo = "m" #char
        self.contraseña = "" #32 caracteres
        self.estado = False #Booleano
        self.hobbie = "" #255 caracteres
        self.materia_fav = "" #16 caracteres
        self.deporte = "" #16 caracteres
        self.materia_fuer = "" #16 caracteres
        self.materia_deb = "" #16 caracteres
        self.biografia = "" #256 caracteres
        self.pais = "" #32 caracteres
        self.ciudad = "" #32 caracteres
        self.fnacimiento = "" #10 caracteres
        self.edad = 0 #entero 
        self.superlike = True #boolean 
        self.revelar = True #boolean

class Reportes:
    def __init__(self):
        self.id_reportante = 0 #Entero
        self.id_reportado = 0 #Entero
        self.razon = "" #255 caracteres
        self.estado = 0 #Entero
        
class Administradores:    
    def __init__(self):
        self.idadmin = 0  #integer
        self.emailadmin = "" #str
        self.contraseñaadmin = "" #Str

class Likes:
    def __init__(self):
        self.remitente = 0 #integer
        self.destinatario = 0 #integer

#FUNCION DE VALIDA ENTERO
def validaRangoEntero(nro,desde,hasta):
    try:
        int(nro)
        if int(nro) >= desde and int(nro) <= hasta:
            return False
        else:
            return True
    except:
        return True

#BONUS TRACK 1
def puntuando_candidatos(cant_estudiantes): #Esto se debe mostrar en el mneú de moderadores!
    os.system("cls")
    ALL.seek(0)
    arreglo = [-1] * (cant_estudiantes * (cant_estudiantes-1))
    longitud = len(arreglo) #int
    for i in range(0,longitud): #i: int
        arreglo[i] = [-1] * 2 #Type = Array[0..(cant_estudiantes * (cant_estudiantes-1)), 0..1] of int -> Se fija un arreglo con longitud fija ni bien se llama a la función
    tam_arreglo = os.path.getsize(AFL) #int
    cont = 0 #int
    while ALL.tell() < tam_arreglo: # "Se recorre secuencialmente" el archivo de matcheos ( Pequeña trampa >:) )
        RL = pickle.load(ALL)
        arreglo[cont][0] = RL.remitente
        arreglo[cont][1] = RL.destinatario
        cont += 1
    racha = 0 #int
    puntaje = 0 #int
    arreglo_puntajes = [-100] * cant_estudiantes #Type = Array[0.. cant_estudiantes] of int
    for i in range(0,cant_estudiantes): #Itero sobre las igualdades de cada uno de los estudiantes
        for j in range(0,len(arreglo)): #j: int
            if arreglo[j][0] == i:
                objetivo = arreglo[j][1] #obj: int
                for k in range(0,len(arreglo)): #Itero sobre todo el arreglo para ver si es recíproco
                    if arreglo[k][0] == objetivo and arreglo[k][1] == i:
                        match = True #Bool
                    else:
                        match = False #Bool
                if match and racha >= 3:
                    puntaje += 2
                    racha += 1
                elif match and racha < 3:
                    puntaje += 1
                    racha += 1
                elif not match:
                    puntaje -= 1
                    racha = 0
        arreglo_puntajes[i] = puntaje
    for i in range(0,cant_estudiantes):
        print(f"El estudiante número {i} tuvo un puntaje de {arreglo_puntajes[i]}")
                
#FUNCION DE VALIDA REALES
def validaRangoReales(nro,desde,hasta): #Float, float, float, boolean
    try:
        float(nro) #float
        if float(nro) >= desde and float(nro) <= hasta:
            return False
        else:
            return True
    except:
        return True

def cuenta_estudiantes(): #retorno boolean
    ALE.seek(0,0)
    cont = 0 #int
    tam = os.path.getsize(AFE) #int
    while ALE.tell() < tam:
        registro = pickle.load(ALE) #Estudiante()
        if registro.estado == True:
            cont += 1
    return cont 

#Funcion validar tamaño 
def validar_tamaño(palabra,tmm): #string, int, def: bool
    if len(palabra) <= tmm:
        return True
    else:
        print("El texto ingresado excede los",tmm, "por",len(palabra)-tmm,"caracteres")
        return False
        
#funcion menues
def menu_estudiante():
    os.system("cls")
    print(f"{Fore.YELLOW}MENU ESTUDIANTES".center(32))
    print(f"{Fore.WHITE}{Style.BRIGHT}☆━━━━━━━━━━━━━━━━━━━━━━━☆")
    print(f"{Fore.WHITE}{Style.BRIGHT}1. Gestionar mi perfil".rjust(6))
    print(f"{Fore.WHITE}{Style.BRIGHT}2. Gestionar candidatos".rjust(6))
    print(f"{Fore.WHITE}{Style.BRIGHT}3. Matcheos".rjust(6))
    print(f"{Fore.WHITE}{Style.BRIGHT}4. Reportes estadísticos".rjust(6))
    print(f"{Fore.WHITE}{Style.BRIGHT}0. Salir".rjust(6))
    print(f"{Fore.WHITE}{Style.BRIGHT}☆━━━━━━━━━━━━━━━━━━━━━━━☆")

#Funcion menu moderador
def menu_moderador():
    os.system("cls")
    print(f"{Fore.MAGENTA}MENU MODERADORES")
    print(f"{Fore.WHITE}{Style.BRIGHT}☆━━━━━━━━━━━━━━━━━━━━━━━☆")
    print(f"{Fore.WHITE}{Style.BRIGHT}1. Gestionar usuarios")
    print(f"{Fore.WHITE}{Style.BRIGHT}2. Gestionar reportes")
    print(f"{Fore.WHITE}{Style.BRIGHT}0. Salir")
    print(f"{Fore.WHITE}{Style.BRIGHT}☆━━━━━━━━━━━━━━━━━━━━━━━☆")

#Funcion menu admin
def menu_admin():
    os.system("cls")
    print(f"{Fore.CYAN}MENU ADMIN")
    print(f"{Fore.WHITE}{Style.BRIGHT}☆━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━☆")
    print(f"{Fore.WHITE}{Style.BRIGHT}1. Gestionar usuarios")
    print(f"{Fore.WHITE}{Style.BRIGHT}2. Gestionar reportes")
    print(f"{Fore.WHITE}{Style.BRIGHT}3. Reportes estadísticos administrador")
    print(f"{Fore.WHITE}{Style.BRIGHT}4. Puntuando candidatos")
    print(f"{Fore.WHITE}{Style.BRIGHT}0. Salir")
    print(f"{Fore.WHITE}{Style.BRIGHT}☆━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━☆")

#Funcion validar char
def validarChar(opcion1, opcion2, opcion3, opcion4, opcion5, opcion6, opcion7, opcion8, opcion9, opcion10, opcion11, opcion12): #char, char, char, char, char, char, char, char, char, char, char, char, def char
    letra = input(f"{Fore.WHITE}{Style.BRIGHT}Ingrese dato a editar:\n a. Nombre \n b. Sexo \n c. Hobbie \n d. Materia favorita \n e. Materia débil \n f. Materia fuerte \n g. Deporte \n h. Biografía \n i. País \n j. Ciudad \n k. Fecha nacimiento\n l. Volver\n").lower()
    
    while (letra != opcion1 and letra != opcion2 and letra != opcion3 and
           letra != opcion4 and letra != opcion5 and letra != opcion6 and
           letra != opcion7 and letra != opcion8 and letra != opcion9 and
           letra != opcion10 and letra != opcion11 and letra != opcion12):
        print(f"{Fore.RED}Incorrecto, vuelve a intentar.")
        letra = input(f"{Fore.WHITE}{Style.BRIGHT}Ingrese dato a editar:\n a. Nombre \n b. Sexo \n c. Hobbie \n d. Materia favorita \n e. Materia débil \n f. Materia fuerte \n g. Deporte \n h. Biografía \n i. País \n j. Ciudad \n k. Fecha nacimiento\n l. Volver\n").lower()
    
    return letra    

#Funcion editar datos
def editar_datos(id_usuario):
    ALE.seek(0, 2)
    tam = ALE.tell() #int
    
    if tam == 0:
        print(f"{Fore.RED}No hay estudiantes registrados.")
        return
    
    ALE.seek(0)
    while ALE.tell() < tam:
        pos = ALE.tell() #int
        estudiante = pickle.load(ALE) #estudiante()
        
        if estudiante.id == id_usuario:
            mostrar_informacion(estudiante, True, 2) 
            
            editar = '' #char
            while editar != 'l':
                editar = validarChar('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l')

                if editar == 'a':
                    editar_nombre(estudiante)
                elif editar == 'b':
                    editar_sexo(estudiante)
                elif editar == 'c':
                    editar_hobbie(estudiante)
                elif editar == 'd':
                    editar_materia_favorita(estudiante)
                elif editar == 'e':
                    editar_materia_debil(estudiante)
                elif editar == 'f':
                    editar_materia_fuerte(estudiante)
                elif editar == 'g':
                    editar_deporte(estudiante)
                elif editar == 'h':
                    editar_biografia(estudiante)
                elif editar == 'i':
                    editar_pais(estudiante)
                elif editar == 'j':
                    editar_ciudad(estudiante)
                elif editar == 'k':
                    editar_fecha_nacimiento(estudiante)
                elif editar == 'l':
                    print(f"{Fore.WHITE}{Style.BRIGHT}Volviendo al menú...")
                    mostrar_informacion(estudiante, True, 2) 
                    return

                ALE.seek(pos)
                pickle.dump(estudiante, ALE)
                ALE.flush()

def valida_no_vacio(x): #x:string val ,def booleano
    return bool(x.strip())

#Funcion editar nombre
def editar_nombre(estudiante):
    print(f"{Fore.MAGENTA}Editar nombre (max 32 caracteres)")
    nombre = input("- ") #string
    if validar_tamaño(nombre, 32) and valida_no_vacio(nombre):
        estudiante.nombre = nombre.ljust(32, ' ')
    else:
        print(f"{Fore.RED}El nombre no puede estar vacío y debe tener un máximo de 32 caracteres.")

#Funcion editar sexo
def editar_sexo(estudiante): #estudiante: Estudiante() var
    print(f"{Fore.MAGENTA}Editar sexo (M/F)")
    sexo = input("- ") #char
    while sexo.lower() != "m" and sexo.lower() != "f":
        print(f"{Fore.RED}Ingresa M o F")
        sexo = input("-")
    estudiante.sexo = sexo

#Funcion editar hobbie 
def editar_hobbie(estudiante): #estudiante: Estudiante() var
    print(f"{Fore.MAGENTA}Editar hobbie (max 255 caracteres)")
    hobbie = input("- ") #string
    if validar_tamaño(hobbie, 255) and valida_no_vacio(hobbie):
        estudiante.hobbie = hobbie.ljust(255, ' ')
    else:
        print(f"{Fore.RED}El hobbie no puede estar vacío y debe tener un máximo de 255 caracteres.")

#Funcion editar materia favorita
def editar_materia_favorita(estudiante): #estudiante: Estudiante() var
    print(f"{Fore.MAGENTA}Editar materia favorita (max 16 caracteres)")
    flag = False #bool
    while flag == False:
        print(lista_de_materias_validas) #arr
        materia_fav = input("- ").lower() #string
        if materia_fav not in arreglo_materiasvalidas:
            print(f"{Fore.RED}¡Ingrese una materia existente!")
        else:
            print(f"{Fore.GREEN}Ingresó los datos correctamente")
            os.system("pause")
            flag = True
    if validar_tamaño(materia_fav, 16) and valida_no_vacio(materia_fav):
        estudiante.materia_fav = materia_fav.capitalize().ljust(16, ' ')
    else:
        print(f"{Fore.RED}La materia favorita no puede estar vacío y debe tener un máximo de 16 caracteres.")

#Funcion editar materia debil 
def editar_materia_debil(estudiante): #estudiante: Estudiante() var
    print(f"{Fore.MAGENTA}Editar materia débil (max 16 caracteres)")
    flag = False #bool
    while flag == False:
        print(lista_de_materias_validas)
        materia_deb = input("- ").lower() #string
        if materia_deb not in arreglo_materiasvalidas:
            print(f"{Fore.RED}¡Ingrese una materia existente!")
        elif estudiante.materia_fuer.strip().lower() == materia_deb.strip():
            print(f"{Fore.RED}{Style.DIM}¡Su materia débil no puede ser su materia fuerte!")
        else:
            print(f"{Fore.GREEN}Ingresó los datos correctamente")
            flag = True
    if validar_tamaño(materia_deb, 16) and valida_no_vacio(materia_deb):
        estudiante.materia_deb = materia_deb.capitalize().ljust(16, ' ')
    else:
        print(f"{Fore.RED}La materia debil no puede estar vacía y debe tener un máximo de 16 caracteres.")

#Funcion editar materia fuerte
def editar_materia_fuerte(estudiante): #estudiante: Estudiante() var
    print(f"{Fore.MAGENTA}Editar materia fuerte (max 16 caracteres)")
    flag = False #bool
    while flag == False:
        print(lista_de_materias_validas)
        materia_fuer= input("- ").lower() #string
        if materia_fuer not in arreglo_materiasvalidas:
            print(f"{Fore.RED}¡Ingrese una materia existente!")
        elif estudiante.materia_deb.strip().lower() == materia_fuer.strip():
            print(f"{Fore.RED}{Style.DIM}¡Su materia fuerte no puede ser su materia débil!")
        else:
            print(f"{Fore.GREEN}Ingresó los datos correctamente")
            flag = True
    if validar_tamaño(materia_fuer, 16) and valida_no_vacio(materia_fuer):
        estudiante.materia_fuer = materia_fuer.capitalize().ljust(16, ' ')
    else:
        print(f"{Fore.RED}La materia fuerte no puede estar vacía y debe tener un máximo de 16 caracteres.")

#Funcion editar deporte
def editar_deporte(estudiante): #estudiante: Estudiante()
    print(f"{Fore.MAGENTA}Editar deporte (max 16 caracteres)")
    deporte = input("- ") #string
    if validar_tamaño(deporte, 16) and valida_no_vacio(deporte):
        estudiante.deporte = deporte.ljust(16, ' ')
    else:
        print(f"{Fore.RED}El deporte no puede estar vacío y debe tener un máximo de 16 caracteres.")

#Funcion editar biografia
def editar_biografia(estudiante):  #estudiante: Estudiante()
    print(f"{Fore.MAGENTA}Editar biografía (max 255 caracteres)")
    biografia = input("- ") #string
    if validar_tamaño(biografia, 255) and valida_no_vacio(biografia):
        estudiante.biografia = biografia.ljust(255, ' ')
    else:
        print(f"{Fore.RED}La biografía no puede estar vacío y debe tener un máximo de 255 caracteres.")

#Funcion editar pais
def editar_pais(estudiante): #estudiante: Estudiante() var
    print(f"{Fore.MAGENTA}Editar país (max 32 caracteres)")
    pais = input("- ") #string
    if validar_tamaño(pais, 32) and valida_no_vacio(pais):
        estudiante.pais = pais.ljust(32, ' ')
    else:
        print(f"{Fore.RED}El país no puede estar vacío y debe tener un máximo de 32 caracteres.")

#Funcion editar ciudad
def editar_ciudad(estudiante): #estudiante: Estudiante() var
    print(f"{Fore.MAGENTA}Editar ciudad (max 32 caracteres)")
    ciudad = input("- ") #string
    if validar_tamaño(ciudad, 32) and valida_no_vacio(ciudad):
        estudiante.ciudad = ciudad.ljust(32, ' ')
    else:
        print(f"{Fore.RED}La ciudad no puede estar vacía y debe tener un máximo de 32 caracteres.")

#Funcion editar fecha nacimiento
def editar_fecha_nacimiento(estudiante): #estudiante: Estudiante() var
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ INGRESA TU FECHA DE NACIMIENTO ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.MAGENTA}• Los años límites son 1900 y 2024")
    print(f"{Fore.MAGENTA}• Formato: YYYY-MM-DD (Ejemplo: 2024-09-19)")

    fecha = verificar_edad() #date

    if fecha:
        estudiante.fnacimiento = fecha                                        
                                                                                                                                                                                      
#Funcion verificar edad
def verificar_edad(): #def int
    bananandera = False #bool 
    while bananandera == False:
        fecha_nac = input(f"{Style.BRIGHT}Ingresa tu fecha de nacimiento (formato AAAA-MM-DD): {Style.RESET_ALL}") #string
        try:
            año, mes, dia = fecha_nac.split('-') #int

            if len(mes) == 1:
                mes = '0' + mes
            if len(dia) == 1:
                dia = '0' + dia
            
            fecha_formateada = f"{año}-{mes}-{dia}" #string

            fecha_nacimiento = datetime.strptime(fecha_formateada, "%Y-%m-%d") #string
            if 1900 <= fecha_nacimiento.year <= 2024:
                bananandera = True
                return fecha_nacimiento
            else:
                print(f"{Fore.RED}El año debe estar entre 1900 y 2024.")
        except ValueError:
            print(f"{Fore.RED}Fecha inválida. Por favor, ingresa una fecha en el formato AAAA-MM-DD.")

#Jesus is here, Pray to Jesus
#Bless you
#DAR DE ALTA MODERADOR
def alta_moderador(): #def bool
    os.system("cls")
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━☆━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.MAGENTA}{Style.BRIGHT}Alta de moderador".center(45)) 
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━☆━━━━━━━━━━━━━━━━━━")

    registro_correcto = False #bool
    archivo_moderadoresl = ALM #moderador()
    archivo_moderadoresf = AFM #string
    while not registro_correcto:
        email = input(f"{Fore.WHITE}{Style.BRIGHT}Ingresar correo electrónico (max 32 caracteres): ") #string

        while not validar_tamaño(email, 32):
            email = input(f"{Fore.RED}Incorrecto, ingrese un correo electrónico válido (max 32 caracteres): ")
        tm = os.path.getsize(archivo_moderadoresf) #int
        if tm != 0:
            pos = busqueda_archivo_mod(email,"email") #int
            if pos != -1:
                print(f"{Fore.RED}Esa direccion de correo electronico ya se encuentra en uso. Intente otra vez. ")
            elif not verifica_email(email):
                print(f"{Fore.RED}Direccion de email invalida. ")
            else:
                registro_correcto = True
        else:
            if not verifica_email(email):
                print(f"{Fore.RED}Direccion de email invalida. ")
            else:
                registro_correcto = True
                
    moderador = Moderador()
    moderador.emailmod = email.ljust(32, ' ') #string
    moderador.contraseñamod = get_input(f"{Fore.WHITE}{Style.BRIGHT}Ingresar contraseña (max 32 caracteres): ", 32) #string
    while not valida_no_vacio(moderador.contraseñamod):
        print(f"{Fore.RED}La contraseña no puede estar vacía. Por favor, ingresala nuevamente.{Style.RESET_ALL}")
        moderador.contraseñamod = get_input(f"{Fore.WHITE}{Style.BRIGHT}Ingresar contraseña (max 32 caracteres): ", 32)
    moderador.estado = True #bool
    moderador.repi = 0 #int
    moderador.repa = 0 #int
    moderador.idmod = cantidadregistrosmod() #int
    ALM.seek(os.path.getsize(AFM), 0)
    pickle.dump(moderador, ALM)
    ALM.flush()
    print(f"{Fore.GREEN}Registro de moderador realizando con exito.")
    return True
    
#alta administrador
def alta_adm(): #def bool
    os.system("cls")
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━☆━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.MAGENTA}{Style.BRIGHT}Alta de administrador".center(45)) 
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━☆━━━━━━━━━━━━━━━━━━")

    registro_correcto = False #bool
    archivo_administradoresl = ALA #archivo lógico vinculado al arcchivo físico de registros administradores
    archivo_administradoresf = AFA #archivo físico de registros
    while not registro_correcto:
        email = input(f"{Fore.WHITE}{Style.BRIGHT}Ingresar correo electronico (max 32 caracteres): ") #string

        while not validar_tamaño(email, 32):
            email = input(f"{Fore.RED}Incorrecta, ingrese un correo electronico valido (max 32 caracteres): ")
        tm = os.path.getsize(archivo_administradoresf) #integer
        if tm != 0:
            pos = busqueda_archivo_admin(email,"email") #integer
            if pos != -1:
                print(f"{Fore.RED}Esa dirección de correo electronico ya se encuentra en uso. Intente otra vez. ")
            elif not verifica_email(email):
                print(f"{Fore.RED}Dirección de email inválida. ")
            else:
                registro_correcto = True
        else:
            if not verifica_email(email):
                print(f"{Fore.RED}Dirección de email inválida. ")
            else:
                registro_correcto = True
                
    admin = Administradores() #objeto de tipo administradores()
    admin.emailadmin = email.ljust(32, ' ') #
    admin.contraseñaadmin = get_input(f"{Fore.WHITE}{Style.BRIGHT}Ingresar contraseña (max 32 caracteres): ", 32)
    while not valida_no_vacio(admin.contraseñaadmin):
        print(f"{Fore.RED}La contraseña no puede estar vacía. Por favor, ingresala nuevamente.{Style.RESET_ALL}")
        admin.contraseñaadmin = get_input(f"{Style.BRIGHT}Ingresar contraseña (max 32 caracteres):{Style.RESET_ALL} ", 32)
    admin.idadmin = archivo_administradoresl.tell() // 997

    archivo_administradoresl.seek(0, 2)
    pickle.dump(admin, archivo_administradoresl)
    archivo_administradoresl.flush()

    print(f"{Fore.GREEN}Registro de administrador realizado con exito.")
    return True

def calcular_edad(fecha_nac): #def int
    hoy = datetime.today() #string
    fecha_nacimiento = str(fecha_nac) #str
    fecha_nacimiento = fecha_nacimiento.split(" ")[0]
    fecha_nac = datetime.strptime(fecha_nacimiento, "%Y-%m-%d") #str
    edad = hoy.year - fecha_nac.year
    if (hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day):
        edad -= 1
    return edad
#Funcion mostrar informacion estudiante
#HACER PARA MOD Y ESTUDIANTE
def mostrar_informacion(usuario, exclusivo, clase): #estudiante(), bool, int. 
    try:
        int(clase)
    except ValueError:
        print(f"{Fore.RED}No ingresó un número! Tenga cuidado con el ingreso de datos")
    if int(clase) == 1: #MODERADOR
        ALM.seek(0,0)
        tam_mod = os.path.getsize(AFM) #int
        if ALM.tell() < tam_mod:
            reg_logico = pickle.load(ALM) #moderador()
            print(f"{Fore.WHITE}{Style.BRIGHT}Información actual del moderador {reg_logico.id}:")
            print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            print(f"{Fore.MAGENTA}{Style.BRIGHT}‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵")
            print(f"{Fore.WHITE}{Style.BRIGHT}• ID: {reg_logico.id}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Estado: {reg_logico.estado}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Email: {reg_logico.emailmod}")
            print(f"{Fore.MAGENTA}{Style.BRIGHT}‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵")
    elif int(clase) == 2: #ESTUDIANTE
        if exclusivo == True:
            print(f"{Fore.WHITE}{Style.BRIGHT}Información actual:")
            print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
            print(f"{Fore.MAGENTA}{Style.BRIGHT}‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵")
            print(f"{Fore.WHITE}{Style.BRIGHT}• ID: {usuario.id}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Nombre: {usuario.nombre.strip()}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Hobbie: {usuario.hobbie.strip()}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Sexo: {'Masculino' if usuario.sexo.strip().lower() == 'm' else 'Femenino'}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Materia favorita: {usuario.materia_fav.strip().upper()}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Materia débil: {usuario.materia_deb.strip().upper()}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Materia fuerte: {usuario.materia_fuer.strip().upper()}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Deporte: {usuario.deporte.strip()}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Biografía: {usuario.biografia.strip()}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• País: {usuario.pais.strip().capitalize()}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Ciudad: {usuario.ciudad.strip().capitalize()}")
            fecha_nac = usuario.fnacimiento
            if len(str(fecha_nac)) == 10:
                fecha_nac = datetime.strptime(fecha_nac, "%Y-%m-%d")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Fecha de nacimiento: {fecha_nac.year}-{fecha_nac.month:02}-{fecha_nac.day:02}")
            print(f"{Fore.WHITE}{Style.BRIGHT}• Edad: {calcular_edad(fecha_nac)} años")
            print(f"{Fore.MAGENTA}{Style.BRIGHT}‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵‿︵")
        else:
            info_estudiante = ''
            info_estudiante += '{:32}'.format(usuario.nombre.strip()) + '|'
            info_estudiante += '{:20}'.format(usuario.hobbie.strip()) + '|'
            info_estudiante += '{:15}'.format(usuario.sexo.strip()) + '|'
            info_estudiante += '{:20}'.format(usuario.materia_fav.strip()) + '|'
            info_estudiante += '{:15}'.format(usuario.materia_deb.strip()) + '|'
            info_estudiante += '{:15}'.format(usuario.materia_fuer.strip()) + '|'
            info_estudiante += '{:20}'.format(usuario.deporte.strip()) + '|'
            info_estudiante += '{:60}'.format(usuario.biografia.strip()) + '|'
            info_estudiante += '{:15}'.format(usuario.pais.strip()) + '|'
            info_estudiante += '{:16}'.format(usuario.ciudad.strip()) + '|'
            info_estudiante += '{:21}'.format(usuario.fnacimiento) + '|'
            info_estudiante += '{:3}'.format(calcular_edad(usuario.fnacimiento)) + '|'
            print(info_estudiante)
    else:
        print(f"{Fore.RED}Ingrese una categoría válida")
    
#Funcion desactivar usuario
def desactivar_usuario(identificador, tipo_usuario):
    global AFE, AFM
    encontrado = False #bool
    id_usuario = None #int
    tipo_usuario_str = "usuario desconocido" #str

    # Definir el archivo según el tipo de usuario
    if tipo_usuario == 1:
        tipo_usuario_str = "moderador"
        archivo = ALM #moderador()
        archivo_fisico = AFM #string
    else:
        tipo_usuario_str = "estudiante"
        archivo = ALE
        archivo_fisico = AFE

    archivo.seek(0)
    tam_archivo = os.path.getsize(archivo_fisico) #int
    
    while archivo.tell() < tam_archivo and not encontrado:  # busque hasta el final del archivo
        posicion_anterior = archivo.tell()
        usuario = pickle.load(archivo) 
        # compara por ID o email
        if (tipo_usuario == 1 and (str(usuario.idmod) == str(identificador.strip()) and usuario.estado == True or usuario.emailmod.strip() == identificador.strip())) or \
           (tipo_usuario == 2 and (str(usuario.id) == str(identificador.strip()) and usuario.estado == True or usuario.email.strip() == identificador.strip())):
            id_usuario = usuario.idmod if tipo_usuario == 1 else usuario.id
            encontrado = True

    if encontrado:
        print(f"{Fore.GREEN}Comparando {tipo_usuario_str} con ID {id_usuario}")
        if tipo_usuario == 2:
            print(f"{Fore.WHITE}{Style.BRIGHT}Nombre del usuario:", usuario.nombre)
            print(f"{Fore.WHITE}{Style.BRIGHT}Biografía:", usuario.biografia)
        else:
            print(f"{Fore.WHITE}{Style.BRIGHT}ID del moderador: {usuario.idmod}")

        # confirmacion para eliminar
        confirmacion = "" #str
        if confirmacion != "s" and confirmacion != "n":
            confirmacion = input(f"{Fore.RED}¿Desea desactivar al {tipo_usuario_str} con ID {id_usuario}? S- sí, N- no: ").lower()
            if confirmacion != "s" and confirmacion != "n":
                print(f"{Fore.RED}Ingrese una opción válida!")
                os.system("cls")
        if confirmacion == 's':
            if tipo_usuario == 2:
                usuario.estado = False
                ALL.seek(0, 0)
                tamlikes = os.path.getsize(AFL) #int
                while ALL.tell() < tamlikes:
                    puntero = ALL.tell() #int
                    rlikes = pickle.load(ALL) #Likes()
                    if rlikes.destinatario == id_usuario or rlikes.remitente == id_usuario:
                        rlikes.destinatario = "X"
                        rlikes.remitente = "X"
                        ALL.seek(puntero)
                        pickle.dump(rlikes, ALL)
                        ALL.flush()
                archivo.seek(posicion_anterior, 0)
                pickle.dump(usuario, archivo)
                archivo.flush()
                print(f"{Fore.GREEN}El {tipo_usuario_str} con ID {id_usuario} ha sido desactivado.")
            else:
                usuario.estado = False
                archivo.seek(posicion_anterior, 0)
                pickle.dump(usuario, archivo)
                archivo.flush()
                print(f"{Fore.GREEN}El {tipo_usuario_str} con ID {id_usuario} ha sido desactivado.")
        else:
            print(f"{Fore.RED}No se ha desactivado al {tipo_usuario_str} con ID {id_usuario}.")
    else:
        print(f"{Fore.RED}No se encontró ningún {tipo_usuario_str} con el identificador proporcionado.")
    print(f"{Fore.WHITE}{Style.BRIGHT}Volviendo al menú principal...")
                
#DESACTIVAR USUARIO MENU ADMIN
def opcion_admin():
    os.system("cls")
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.MAGENTA}{Style.BRIGHT}☆ Menu desactivación".center(45))
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━\n")
    print(f"{Fore.WHITE}{Style.BRIGHT}1 - Desactivar Estudiante")
    print(f"{Fore.WHITE}{Style.BRIGHT}2 - Desactivar Moderador")
    print(f"{Fore.WHITE}{Style.BRIGHT}0 - Volver")
    os.system("cls")
    opcion = input(f"{Fore.WHITE}{Style.BRIGHT}Seleccione el tipo de usuario que desea desactivar[1- Estudiante 2- Moderador]: ") #str

    while opcion != '1' and opcion != '2' and opcion != '0':
        os.system("cls")
        opcion = input(f"{Fore.WHITE}{Style.BRIGHT}Opción incorrecta. Ingrese 1 para Estudiante,, 2 para Moderador, o 0 para volver...")
    
    if opcion == '1':
        identificador = input(f"{Fore.WHITE}{Style.BRIGHT}Ingrese el ID o email del estudiante a desactivar: ")
        desactivar_usuario(identificador, 2) #2 para estudiantes
    elif opcion == '2':
        identificador = input(f"{Fore.WHITE}{Style.BRIGHT}Ingrese el ID o email del moderador a desactivar: ")
        desactivar_usuario(identificador, 1) #1 para moderadores
    elif opcion == '0':
        print(f"{Fore.WHITE}{Style.BRIGHT}Volviendo al menu principal...")

def mostrar_estudiante(estudiante):
    print(f"{'ID':<10}{'Nombre':<20}{'Email':<30}{'Estado':<10}")
    print(f"{estudiante.id:<10}{estudiante.nombre:<20}{estudiante.email:<30}{estudiante.estado:<10}")
    
#ELIMINAR USUARIO ADMIN
def eliminar_usuario_menu():
    os.system("cls")
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.MAGENTA}{Style.BRIGHT}☆ Eliminar usuario".center(45))
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━\n")

    opcion = input(f"{Fore.WHITE}{Style.BRIGHT}Desea eliminar 1 - Moderador, 2 - Estudiante, 0 - Volver: ") #str

    while opcion != '1' and opcion != '2' and opcion != '0':
        opcion = input(f"{Fore.RED}Opción incorrecta. Ingrese 1 para Moderador, 2 para Estudiante o 0 para Volver: ")

    if opcion == '1':
        identificador = input(f"{Fore.WHITE}{Style.BRIGHT}Ingrese el ID o email del moderador a eliminar: ")
        eliminar_usuario(identificador, 1)  #1 para moderador
    elif opcion == '2':
        identificador = input(f"{Fore.WHITE}{Style.BRIGHT}Ingrese el ID o email del estudiante a eliminar: ")
        eliminar_usuario(identificador, 2)  #2 para estudiante
    elif opcion == '0':
        print(f"{Fore.WHITE}{Style.BRIGHT}Volviendo al menú principal...")

#Eliminar usuario MODI
def eliminar_usuario(identificador, tipo_usuario):
    global AFE, AFM
    encontrado = False #bool
    id_usuario = None #int
    tipo_usuario_str = "usuario desconocido" #str

    # Definir el archivo según el tipo de usuario
    if tipo_usuario == 1:
        tipo_usuario_str = "moderador"
        archivo = ALM
        archivo_fisico = AFM
    else:
        tipo_usuario_str = "estudiante"
        archivo = ALE
        archivo_fisico = AFE

    archivo.seek(0)
    tam_archivo = os.path.getsize(archivo_fisico) #int
    
    while archivo.tell() < tam_archivo and not encontrado:  # busque hasta el final del archivo
        posicion_anterior = archivo.tell() #int
        usuario = pickle.load(archivo)
        # compara por ID o email        
        if (tipo_usuario == 1 and (str(usuario.idmod) == str(identificador) and usuario.estado == True or usuario.emailmod.strip() == identificador.strip())) or \
           (tipo_usuario == 2 and (str(usuario.id) == str(identificador) and usuario.estado == True or usuario.email.strip() == identificador.strip())):
            id_usuario = usuario.idmod if tipo_usuario == 1 else usuario.id
            encontrado = True

    if encontrado:
        print(f"{Fore.GREEN}Comparando {tipo_usuario_str} con ID {id_usuario}")
        if tipo_usuario == 2:
            print(f"{Fore.WHITE}{Style.BRIGHT}Nombre del usuario:", usuario.nombre)
            print(f"{Fore.WHITE}{Style.BRIGHT}Biografía:", usuario.biografia)
        else:
            print(f"{Fore.GREEN}ID del moderador: {id_usuario}")

        # confirmacion para eliminar
        confirmacion = "" #str
        if confirmacion != "s" and confirmacion != "n":
            confirmacion = input(f"{Fore.WHITE}{Style.BRIGHT}¿Desea eliminar al {tipo_usuario_str} con ID {id_usuario} y email {usuario.emailmod.strip() if tipo_usuario == 1 else usuario.email.strip()}? S- sí, N- no: ").lower()
            if confirmacion != "s" and confirmacion != "n":
                print(f"{Fore.RED}Ingrese una opción válida!")
        if confirmacion == 's':
            if tipo_usuario == 2:
                usuario.email = "^".ljust(32, " ")
                usuario.estado = False
                ALL.seek(0,0)
                tamlikes = os.path.getsize(AFL) #int
                while ALL.tell() < tamlikes:
                    puntero = ALL.tell() #int
                    rlikes = pickle.load(ALL)
                    if rlikes.destinatario == id_usuario or rlikes.remitente == id_usuario:
                        rlikes.destinatario = "X"
                        rlikes.remitente = "X"
                        ALL.seek(puntero)
                        pickle.dump(rlikes, ALL)
                        ALL.flush()
                archivo.seek(posicion_anterior, 0)
                pickle.dump(usuario, archivo)
                archivo.flush()
                print(f"{Fore.GREEN}El {tipo_usuario_str} con ID {id_usuario} ha sido eliminado.")
            else:
                usuario.emailmod= "^".ljust(32, " ")
                usuario.estado = False
                archivo.seek(posicion_anterior, 0)
                pickle.dump(usuario, archivo)
                archivo.flush()
                print(f"{Fore.GREEN}El {tipo_usuario_str} con ID {id_usuario} ha sido eliminado.")
        else:
            print(f"{Fore.RED}No se ha eliminado al {tipo_usuario_str} con ID {id_usuario}.")
    else:
        print(f"{Fore.RED}No se encontró ningún {tipo_usuario_str} con el identificador proporcionado.")
    print(f"{Fore.WHITE}{Style.BRIGHT}Volviendo al menú principal...")
                    
def cambiar_estado_sesion(id_usuario): #int
    ALE.seek(0)
    encontrado = False #bool
    tamaño_archivo = os.path.getsize(AFE) #int

    while ALE.tell() < tamaño_archivo:
        posicion = ALE.tell() #int

        try:
            estudiante = pickle.load(ALE) #Estudiante()

            if estudiante.id == id_usuario:
                encontrado = True
                if estudiante.estado:
                    ALL.seek(0, 0)
                    tamlikes = os.path.getsize(AFL) #int
                    while ALL.tell() < tamlikes:
                        puntero = ALL.tell() #int
                        rlikes = pickle.load(ALL)
                        if rlikes.destinatario == id_usuario or rlikes.remitente == id_usuario:
                            rlikes.destinatario = "X"
                            rlikes.remitente = "X"
                            ALL.seek(puntero)
                            pickle.dump(rlikes,ALL)
                            ALL.flush()
                    estudiante.estado = False
                    ALE.seek(posicion)
                    pickle.dump(estudiante, ALE)
                    ALE.flush()
                    print(f"{Fore.GREEN}\nID: {id_usuario} ha sido cambiado a INACTIVO.")
                else:
                    print(f"{Fore.GREEN}\nID: {id_usuario} ya está INACTIVO.")
                return
        except ValueError:
            print("Error")
            return

    if not encontrado:
        print(f"{Fore.RED}\nEl perfil no se encontró.")

#Funcion verifica email
 
def verifica_email(email): #email: array[0..32] of str
    cont_arrobas = 0 #int
    for i in range(0,len(email)):
        if email[i] == "@":
            cont_arrobas +=1
    if email.endswith("@gmail.com") or email.endswith("@yahoo.com") or email.endswith("@outlook.com") or email.endswith("@ayed.com") or email.endswith("@hotmail.com"):
        if email in ["@gmail.com", "@yahoo.com", "@outlook.com", "@ayed.com", "@hotmail.com"]:
            print(f"{Style.BRIGHT}{Fore.RED}¡Casi rompes el programa! Más cuidado la próxima...")
            return False
        if cont_arrobas == 1:
            if email.endswith("@yahoo.com"):
                print(f"{Style.BRIGHT}OK BOOMER")
            return True
        elif cont_arrobas == 0:
            print(f"{Style.BRIGHT}{Fore.YELLOW}Usted ni usó arrobas!")
        else:
            print(f"{Style.BRIGHT}{Fore.YELLOW}Usted usó más de una arroba en una dirección de correo.")
    else:
        if cont_arrobas > 1 and cont_arrobas != 0:
            print(f"{Style.BRIGHT}{Fore.YELLOW}Usted usó más de una arroba en una dirección de correo.")
        elif cont_arrobas == 0:
            print("Usted ni siquiera usó arrobas!")
    if not (email.endswith("@gmail.com") == True or email.endswith("@yahoo.com") == True or email.endswith("@outlook.com") == True or email.endswith("@ayed.com") == True or email.endswith("@hotmail.com") == True):
        print(f"{Style.BRIGHT}El sufijo del email debe ser @gmail.com, @ayed.com, @hotmail.com, @yahoo.com o @outlook.com")
    return False

#Funcion eliminar perfil
def eliminar_perfil(id_usuario): #int val
    eliminar = input(f"\n{Fore.CYAN}¿Desea borrar su perfil? S - si, N - no: ").lower()#str

    while eliminar != 's' and eliminar != 'n':
        print(f"\n{Style.BRIGHT}{Fore.YELLOW}Opción incorrecta, intente de nuevo.")
        eliminar = input(f"\n{Fore.CYAN}¿Desea borrar su perfil? S - si, N - no: ").lower()

    if eliminar == 's':
        continuar = input("\nRecuerde que si confirma, su perfil entrará en estado INACTIVO y volverá a la pantalla inicial. \nPresione C - para continuar y borrar su perfil, V - para volver: ").lower() #st

        while continuar != 'c' and continuar != 'v':
            print(f"\n{Style.BRIGHT}{Fore.YELLOW}Opción incorrecta, intente de nuevo.")
            continuar = input(f"\n{Fore.WHITE}Recuerde que si confirma, su perfil entrará en estado INACTIVO y volverá a la pantalla inicial. \nPresione C - para continuar y borrar su perfil, V - para volver: ").lower()

        if continuar == 'c':
            cambiar_estado_sesion(id_usuario)
            print(f"\n{Style.BRIGHT}{Fore.GREEN}Perfil borrado. Volviendo a la pantalla inicial...")
            login()

        elif continuar == 'v':
            print(f"\n{Style.BRIGHT}{Fore.GREEN}Operación cancelada. Volviendo al menú principal...")

    elif eliminar == 'n':
        print(f"\n{Style.BRIGHT}{Fore.GREEN}Operación cancelada. Volviendo al menú principal...")

#Funcion get_input
def get_input(texto,max): #str val, int val, def: str
    res = input(texto)
    while not validar_tamaño(res,max):
        res = input(texto)
    return res.ljust(max,' ')

#Funcion login
def login(): #def bool
    global tipo #str
    global byte_usuario #int
    global id_usuario_actual #int
    print(f"{Style.BRIGHT}1. Loguearse\n2. Registrarse\n0. Salir")
    opcion = input("-") #str
    while validaRangoEntero(opcion,0,2):
        os.system("cls")
        print("DIGITE NUMERO ENTRE 0-2")
        opcion = input("-")
    match opcion:
        case '1':
            tipo = "*"
            intentos_max = 3 #int
            intentos = 0 #int
            while intentos < intentos_max:
                print(Style.BRIGHT + "Ingresar GMAIL de usuario: ")
                usuario = input("- ") #str
                usuario = usuario.ljust(32,' ')
                print(f"{Style.BRIGHT}Ingresar contraseña: ")
                print(f"{Fore.MAGENTA}¿Quiere que la contraseña sea tapada por asteriscos al ser ingresada?")
                opcion_vista = 2 #int
                while opcion_vista not in ["0", "1"]:
                    print(f"{Fore.WHITE}{Style.BRIGHT}0. Tapar contraseña")
                    print(f"{Fore.WHITE}{Style.BRIGHT}1. No tapar contraseña")
                    opcion_vista = input("Ingrese su opción: ")
                    if opcion_vista not in ["0", "1"]:
                        print(Style.BRIGHT + Fore.YELLOW + "¡Ingrese una opción válida!")
                if opcion_vista == "0":
                    print(f"{Fore.WHITE}{Style.BRIGHT}¿Con qué caracter quiere que se tape la contraseña?")
                    print(f"{Fore.WHITE}{Style.BRIGHT}Elija uno de los siguientes:\n*\n-\n·\n☺\n?")
                    opcion_contra = "¿"
                    while opcion_contra not in ['*', '-', '·', '☺', '?']:
                        opcion_contra = input("Ingrese el símbolo que quiere usar!")
                        if opcion_contra not in ['*', '-', '·', '☺', '?']:
                            print(Style.BRIGHT + Fore.YELLOW + "Ingrese uno válido!")
                    print(f"{Fore.GREEN}Emoticón elegido correctamente, {opcion_contra}")
                    print(f"{Fore.WHITE}{Style.BRIGHT}Ingrese su contraseña")
                    contraseña = pwinput('Contraseña: ',opcion_contra) #str
                else:
                    contraseña = input('Contraseña: ')
                contraseña = contraseña.ljust(32,' ') #str
                s = validar_usuario_contraseña(usuario,contraseña) #int
                if s == -1:
                    s = validar_usuario_contraseña_mod(usuario,contraseña) #Será mod?
                    if s == -1: #Es administrador?
                        s = validar_usuario_contraseña_admin(usuario,contraseña)
                        if s != -1: #Sí, es adminsitrador
                            tipo = "A" #str
                            ALA.seek(s)
                            pp = pickle.load(ALA) #administrador()
                    else: #Sí, es mod
                        tipo = "M"
                        ALM.seek(s)
                        pp = pickle.load(ALM) #Moderador()
                else: #Sí, es estudiante
                    tipo = "E"
                    ALE.seek(s)
                    byte_usuario = s #int
                    pp = pickle.load(ALE)
                os.system("pause")
                if s!= -1:
                    if tipo == "E":
                        print(Fore.GREEN + "Acceso habilitado")
                        id_usuario_actual = round(s / tamañoregistro(ALE,AFE)) #int
                        return True
                    elif tipo == "M":
                        print(Fore.GREEN + "Acceso habilitado")
                        id_usuario_actual = s // tamañoregistro(ALM,AFM)
                        return True
                    else:
                        print(Fore.GREEN + "Acceso habilitado")
                        return True
                else:
                    intentos += 1
                    if intentos < intentos_max:  
                        print(Style.DIM + "Ingrese nuevamente los datos.")
                        print(f"{Style.BRIGHT}{Fore.CYAN}Quedan {intentos_max - intentos} intentos.")
                    else:
                        print(f"{Style.BRIGHT}Se han agotado la cantidad de intentos.")
                        print(f"{Style.DIM}{Fore.RED}Programa cerrado.")
                        os._exit(0)
        case '2':
            registro_correcto = False #str
            salir = False #str
            while not salir:
                print(Style.BRIGHT + "Ingresar correo electrónico (max 32 caracteres)")
                res = get_input("- ", 32) #str

                while not validar_tamaño(res, 32):
                    res = get_input("- ", 32)

                campo = "email" #str

                if os.path.getsize(AFE) != 0:
                    pos = busqueda_archivo(res, campo) #int
                    if pos != -1:
                        print(Style.DIM + Fore.YELLOW + "Esa dirección de correo electrónico ya se encuentra en uso. Intente otra vez")
                    else:
                        if verifica_email(res.strip()):
                            registro_correcto = True #bool
                        else:
                            print(Style.DIM + Fore.WHITE + "Dirección de email inválida")
                else:
                    if verifica_email(res.strip()):
                        registro_correcto = True
                    else:
                        print(Style.DIM + Fore.WHITE + "Dirección de email inválida")
                if registro_correcto:
                    ALE.seek(0,2)
                    p = Estudiante()
                    p.email = res.ljust(32, ' ')
                    p.contraseña = get_input(f"{Style.BRIGHT}Ingresar contraseña (max 32 caracteres):{Style.RESET_ALL} ", 32)
                    while not valida_no_vacio(p.contraseña):
                        print(f"{Fore.RED}La contraseña no puede estar vacía. Por favor, ingresala nuevamente.{Style.RESET_ALL}")
                        p.contraseña = get_input(f"{Style.BRIGHT}Ingresar contraseña (max 32 caracteres):{Style.RESET_ALL} ", 32)
                    p.nombre = get_input(f"{Style.BRIGHT}Ingresar nombre y apellido (menos de 32 caracteres):{Style.RESET_ALL} ", 32)
                    while not valida_no_vacio(p.nombre):
                        print(f"{Fore.RED}El nombre no puede estar vacío. Por favor, ingrésalo nuevamente.{Style.RESET_ALL}")
                        p.nombre = get_input(f"{Style.BRIGHT}Ingresar nombre y apellido (menos de 32 caracteres):{Style.RESET_ALL} ", 32)

                    if p.nombre.strip().lower() == "ariel aldo solovey":
                        print(Style.BRIGHT + "Usted es un tipazo.")
                    elif p.nombre.strip().lower() == "maría inés seguenzia":
                        print(Style.BRIGHT + "Usted es una tipaza.")
                    else:                        
                        variable_aleatoria = random.randint(0,3) #int
                        if variable_aleatoria == 2:
                            print(Style.DIM + Fore.MAGENTA + "Acá hay un easter egg esperándolo. Línea 985.") #cambiar la linea
                    print (Style.BRIGHT + f"Ingresar sexo ({Fore.MAGENTA}M{Fore.RESET}/{Fore.BLUE}F{Fore.RESET})")
                    res = str(input("- "))
                    while res.lower() != "m" and res.lower() != "f":
                         print (Style.BRIGHT + f"Ingresar sexo ({Fore.MAGENTA}M{Fore.RESET}/{Fore.BLUE}F{Fore.RESET})")
                         res = str(input("- "))
                    p.sexo = res
                    p.estado = True

                    p.biografia = get_input(f"{Style.BRIGHT}Ingresar biografía (max 256 caracteres):{Style.RESET_ALL}", 255)
                    while not valida_no_vacio(p.biografia):
                        print(f"{Fore.RED}La biografía no puede estar vacía. Por favor, ingresala nuevamente.{Style.RESET_ALL}")
                        p.biografia = get_input(f"{Style.BRIGHT}Ingresar biografía (max 256 caracteres):{Style.RESET_ALL}", 255)

                    p.hobbie = get_input(f"{Style.BRIGHT}Ingresar hobbies (max 256 caracteres):{Style.RESET_ALL} ", 255)
                    while not valida_no_vacio(p.hobbie):
                        print(f"{Fore.RED}Los hobbies no pueden estar vacíos. Por favor, ingresalos nuevamente.{Style.RESET_ALL}")
                        p.hobbie = get_input(f"{Style.BRIGHT}Ingresar hobbies (max 256 caracteres):{Style.RESET_ALL} ", 255)

                    booleanos = [False, False, False] #array [0..2] of bool
                    while booleanos[0] == False:
                        print(lista_de_materias_validas)
                        print("")
                        os.system("pause")
                        p.materia_fav = get_input(f"{Style.BRIGHT}Ingresar materia favorita (max 16 caracteres):{Style.RESET_ALL} ", 16)
                        p.materia_fav = p.materia_fav.lower()
                        if p.materia_fuer.strip() == "ayed":
                            print(f"{Fore.GREEN}Usted es muy cool.")
                        if p.materia_fav.strip() not in arreglo_materiasvalidas:
                            print(f"{Fore.YELLOW}Ingrese una materia válida!!")
                        else:
                            booleanos[0] = True
                    while booleanos[1] == False:
                        print(lista_de_materias_validas)
                        print("")
                        os.system("pause")
                        p.materia_fuer = get_input(f"{Style.BRIGHT}Ingresar materia fuerte (max 16 caracteres):{Style.RESET_ALL} ", 16)
                        p.materia_fuer = p.materia_fuer.lower()
                        if p.materia_fuer.strip() == "ayga":
                            print(f"{Style.DIM}{Fore.RED}¡Usted está loco!")
                        if p.materia_fuer.strip() not in arreglo_materiasvalidas:
                            print(f"{Fore.YELLOW}Ingrese una materia válida!!")
                        else:
                            booleanos[1] = True
                    while booleanos[2] == False:
                        print(lista_de_materias_validas)
                        print("")
                        os.system("pause")
                        p.materia_deb = get_input(f"{Style.BRIGHT}Ingresar materia débil (max 16 caracteres):{Style.RESET_ALL} ", 16)
                        p.materia_deb = p.materia_deb.lower()
                        if p.materia_deb.strip() not in arreglo_materiasvalidas:
                            print(f"{Fore.YELLOW}Ingrese una materia válida!!")
                        elif p.materia_deb.strip() == p.materia_fuer.strip():
                            print(f"{Fore.RED}Usted dijo que su materia fuerte era {p.materia_fuer.strip()}. Es contradictorio pensar que también es la materia débil. Póngase de acuerdo y tome las decisiones correctamente.")
                        else:
                            booleanos[2] = True
                    p.deporte = get_input(f"{Style.BRIGHT}Ingresar deporte preferido (max 16 caracteres):{Style.RESET_ALL} ", 16)
                    while not valida_no_vacio(p.deporte):
                        print(f"{Fore.RED}El deporte no puede estar vacío. Por favor, ingresalo nuevamente.{Style.RESET_ALL}")
                        p.deporte = get_input(f"{Style.BRIGHT}Ingresar deporte preferido (max 16 caracteres):{Style.RESET_ALL} ", 16)

                    p.fnacimiento = verificar_edad()
                    p.pais = get_input(f"{Style.BRIGHT}Ingresar país (max 32 caracteres): {Style.RESET_ALL}", 32)
                    while not valida_no_vacio(p.pais):
                        print(f"{Fore.RED}El país no puede estar vacío. Por favor, ingresalo nuevamente.{Style.RESET_ALL}")
                        p.pais = get_input(f"{Style.BRIGHT}Ingresar país (max 32 caracteres): {Style.RESET_ALL}", 32)
                    p.ciudad = get_input(f"{Style.BRIGHT}Ingresar ciudad (max 32 caracteres):{Style.RESET_ALL} ", 32)
                    while not valida_no_vacio(p.ciudad):
                        print(f"{Fore.RED}La ciudad no puede estar vacía. Por favor, ingresalo nuevamente.{Style.RESET_ALL}")
                        p.ciudad = get_input(f"{Style.BRIGHT}Ingresar ciudad (max 32 caracteres):{Style.RESET_ALL} ", 32)
                    if os.path.getsize(AFE) != 0:
                        p.id = round(ALE.tell() / tamañoregistro(ALE, AFE))
                    else:
                        p.id = 0
                    p.estado = True
                    p.superlike = True
                    p.revelar = True
                    ALE.seek(0,2)
                    pickle.dump(p,ALE)
                    ALE.flush()    
                    id_usuario_actual = p.id
                    print(f"{Style.BRIGHT}{Fore.GREEN}Registro realizado con éxito.")
                    tipo = "E" #str
                    os.system("pause")
                    salir = True
                    return True
                    
        case '0':
            print(f"{Style.BRIGHT}{Fore.MAGENTA}Gracias por usar el programa.")
            ALA.close()
            ALE.close()
            ALL.close()
            ALM.close()
            ALR.close()
            os._exit(0)

#Funcion formateo
def formateo(r,campo,tm): #int val, string val, int val
    va = getattr(r,campo) #str
    if va is not None:
        vf = va.ljust(tm, ' ')
        setattr(r, campo, vf)

#Funcion busqueda archivo
def busqueda_archivo(dato,cualidad): #int val, str val
    ALE.seek(0)
    pos = -1 #int
    tm = os.path.getsize(AFE) #int
    encontrado = False #bool
    while ALE.tell() < tm and not encontrado:
        pos = ALE.tell()
        r = pickle.load(ALE) #Estudiante()
        if getattr(r,cualidad, None) == dato:
            encontrado = True
    if encontrado:
        return pos
    else:
        return -1

def busqueda_archivo_mod(dato,cualidad): #int val, str val, def int
    ALM.seek(0)
    pos = -1 #int
    tm = os.path.getsize(AFM) #int
    encontrado = False #bool
    while ALM.tell() < tm and not encontrado:
        pos = ALM.tell()
        r = pickle.load(ALM) #moderador()
        if getattr(r,cualidad, None) == dato:
            encontrado = True
    if encontrado:
        return pos
    else:
        return -1

def busqueda_archivo_admin(dato,cualidad): #int val, str val, def int
    ALA.seek(0)
    pos = -1 #int
    tm = os.path.getsize(AFA) #int
    encontrado = False #bool
    while ALA.tell() < tm and not encontrado:
        pos = ALA.tell()
        r = pickle.load(ALA) #Administrador()
        if getattr(r,cualidad, None) == dato:
            encontrado = True
    if encontrado:
        return pos
    else:
        return -1


#Funcion VALIDAR USUARIO CONTRASEÑA
def validar_usuario_contraseña(usuario,contraseña): #int val, str val,def int
    encontrado = False #bool
    ALE.seek(0)
    tme = os.path.getsize(AFE) #int
    while ALE.tell() < tme and not encontrado:
        pos = ALE.tell() #int
        vr = pickle.load(ALE) #Estudiante()
        if usuario == vr.email and vr.estado == True:
            if contraseña == vr.contraseña:
                encontrado = True
    if encontrado:
        return pos
    else:
        return -1

def validar_usuario_contraseña_mod(usuario,contraseña): #int val, str val, def bool
    encontrado = False #bool
    ALM.seek(0)
    tme = os.path.getsize(AFM) #Moderador()
    while ALM.tell() < tme and not encontrado:
        pos = ALM.tell() #int
        vr = pickle.load(ALM) #Moderador()
        if usuario == vr.emailmod and vr.estado == True:
            if contraseña == vr.contraseñamod:
                encontrado = True
    if encontrado:
        return pos
    else:
        return -1
    
def validar_usuario_contraseña_admin(usuario,contraseña): #int val, str val, def bool
    encontrado = False #bool
    ALA.seek(0)
    tme = os.path.getsize(AFA) #int
    while ALA.tell() < tme and not encontrado:
        pos = ALA.tell() #int
        vr = pickle.load(ALA) #Administrador
        if usuario == vr.emailadmin:
            if contraseña == vr.contraseñaadmin:
                encontrado = True
    if encontrado:
        return pos
    else:
        return -1

#Te devuelve cantidad de registros
def cantidadregistrosmod():
    if os.path.getsize(AFM) == 0:
        return 0
    else:
        ALM.seek(0)
        aux = pickle.load(ALM)
        tam_registro = ALM.tell()
        tam = os.path.getsize(AFM)
        return round(tam/tam_registro)


def cantidadregistros(): #Registros
    ALR.seek(0)
    tme = os.path.getsize(AFR)

    if tme == 0:
        return 0 
    else: 
        aux = pickle.load(ALR)         #FUNCIÓN PARA LA BÚSQUEDA DE CANTIDAD DE REGISTROS
        tamañoregistro = ALR.tell()
        cant_registros = int(tme//tamañoregistro)
        return cant_registros

#Te devuelve el tamaño de registro 
def tamañoregistro(archivologico, archivofisico):
    archivologico.seek(0)
    if os.path.getsize(archivofisico) != 0:
        aux = pickle.load(archivologico) 
        tamañoregistro = archivologico.tell()
        return tamañoregistro

#Funcion matcheos 
def matcheos(idremitente): #idremitente:int, retorno: boolean
    os.system("cls")
    flag1 = False #bool
    flag2 = False #bool
    anterior = False #bool
    tam_e = os.path.getsize(AFE) #int
    iddestinatario = input(f"{Style.BRIGHT}Ingrese la ID del estudiante con el que quiere matchear:\n") #string
    ALE.seek(0,0)
    tam = os.path.getsize(AFE) #int
    flagpropia = False #bool
    while ALE.tell() < tam and not flagpropia:
        puntero_provisorio = ALE.tell() #int
        registro = pickle.load(ALE) #de tipo Estudiante()
        if registro.id == idremitente:
            usuario = registro #Estudiante()
            flagpropia = True
            puntero = puntero_provisorio #int
    try:
        int(iddestinatario) #int
    except ValueError:
        encontrado = False #bool
        ALE.seek(0,0)
        while ALE.tell() < tam_e and not encontrado:
            registro_alumno = pickle.load(ALE) #Estudiante()
            if registro_alumno.nombre.strip() == iddestinatario:
                iddestinatario = registro_alumno.id #atributo id de un registro Estudiante()
                encontrado = True
        if encontrado == False:
            print(f"{Style.DIM}{Fore.YELLOW}Nombre inválido") 
            return False
    if idremitente == int(iddestinatario):
        print(f"{Style.DIM}{Fore.RED}Ya estamos cansados del autoestima y amor propio... ¡No intente darse me gusta a sí mismo en este trabajo práctico también!")
        return False
    if tam_e > tamañoregistro(ALE, AFE):
            iddestinatario = int(iddestinatario)
            ALE.seek(0,0)
            while ALE.tell() < tam_e and (flag1 == False or flag2 == False):
                registro_alumno = pickle.load(ALE) #Estudiante()
                if idremitente == registro_alumno.id and registro_alumno.estado == True:
                    nombre_remitente = registro_alumno.nombre #Atributo .nombre de la clase Estudainte()
                    nombre_remitente = nombre_remitente.strip()
                    flag1 = True
                if iddestinatario == registro_alumno.id and registro_alumno.estado == True:
                    nombre_destinatario = registro_alumno.nombre #Atributo .nombre de la clase Estudiante()
                    nombre_destinatario = nombre_destinatario.strip()
                    flag2 = True
    else:
        print(f"{Fore.RED}No hay estudiantes cargados en el sistema. Bueno. Sí, usted solo.")
        anterior = True
    if flag2 == False and anterior ==  False:
        print(f"{Fore.RED}Usuario no encontrado")
    if flag1 == True and flag2 == True:
        if usuario.superlike == True:
            print(f"{Fore.WHITE}{Style.BRIGHT}Usted tiene un superlike disponible ¿Le gustaría usarlo? (si/no)")
            res = input("-")
            while res.lower() != "si" and res.lower() != "no":
                res = input("-")
                if res.lower() != "si" and res.lower() != "no":
                    print(f"{Fore.RED}Ingrese una respuesta válida por favor")
            if res.lower() == "si":
                ALL.seek(0)
                tamlikes = os.path.getsize(AFL) #int
                dio = False #boolean
                di = False #boolean
                while ALL.tell() < tamlikes:
                    registro = pickle.load(ALL)
                    if registro.remitente == idremitente and registro.destinatario == iddestinatario:
                        di = True
                    if registro.remitente == iddestinatario and registro.destinatario == idremitente:
                        dio = True
                if di and not dio:
                    usuario.superlike = False
                    ALE.seek(puntero,0)
                    pickle.dump(usuario, ALE)
                    ALE.flush()
                    nuev2 = Likes() #Objeto de clase Likes()
                    nuev2.remitente = idremitente #Entero
                    nuev2.destinatario = iddestinatario #Entero
                    ALL.seek(0,2)
                    pickle.dump(nuev2,ALL)
                    ALL.flush()
                    print(f"{Style.DIM}{Fore.YELLOW}⚠".center(60))
                    print(f"{Style.BRIGHT}Usted le ha dado like al usuario, por eso tan sólo matcheó con ella")
                    pantalla_superlike(nombre_remitente,nombre_destinatario, dio, di)
                elif not di and dio:
                    usuario.superlike = False
                    ALE.seek(puntero,0)
                    pickle.dump(usuario, ALE)
                    ALE.flush()
                    nuev = Likes() #Objeto de clase Likes()
                    nuev.remitente = iddestinatario #Entero
                    nuev.destinatario = idremitente #Entero
                    ALL.seek(0,2)
                    pickle.dump(nuev, ALL)
                    ALL.flush()
                    print(f"{Style.DIM}{Fore.YELLOW}⚠".center(80))
                    print(f"{Style.BRIGHT}El usuario le dió like, pero usted no... Me temo decirle a que debería haber ido a revelar candidatos antes de esto.")
                    pantalla_superlike(nombre_remitente,nombre_destinatario, dio, di)
                elif not dio and not di:
                    usuario.superlike = False #EN CASO DE QUE ME DEJE!
                    ALE.seek(puntero,0)
                    pickle.dump(usuario, ALE)
                    ALE.flush()
                    nuev = Likes() #Objeto de clase Likes()
                    nuev2 = Likes() #Objeto de clase Likes()
                    nuev.remitente = iddestinatario #Entero
                    nuev.destinatario = idremitente #Entero
                    nuev2.remitente = idremitente #Entero
                    nuev2.destinatario = iddestinatario #Entero
                    ALL.seek(0,2)
                    pickle.dump(nuev,ALL)
                    pickle.dump(nuev2,ALL)
                    ALL.flush()
                    pantalla_superlike(nombre_remitente, nombre_destinatario, dio, di)
                else:
                    print(f"{Fore.CYAN}No es posible hacer el superlike. No somos aburridos, simplemente preservamos el programa </3")
            else:
                busqueda_likes(idremitente, iddestinatario, nombre_destinatario, nombre_remitente)
        else:
            busqueda_likes(idremitente, iddestinatario, nombre_destinatario, nombre_remitente)

def pantalla_superlike(nombre_remitente,nombre_destinatario, dio, di): #nombre_remitente:string, nombre_destinatario:string, dio:bool, di:bool
    print("Matcheo realizado con éxito, se le descontará 1 credíto de super like")
    if di == False:
        print(f"{Style.BRIGHT}{Fore.MAGENTA}Usted, {nombre_remitente}, le ha dado un super-like a {nombre_destinatario}")
    if dio == False:
        print(f"{Style.BRIGHT}{Fore.MAGENTA}¡Usted, {nombre_remitente}, recibió un like de {nombre_destinatario} como consecuencia!")
    print(f"{Fore.RED}        ⣠⣶⣶⣶⣦".rjust(10))
    print(f"{Fore.RED}⠀⠀⣠⣤⣤⣄⣀⣾⣿⠟⠛⠻⢿⣷".rjust(10))
    print(f"{Fore.RED}⢰⣿⡿⠛⠙⠻⣿⣿⠁⠀⠀⠀⣶⢿⡇".rjust(10))
    print(f"{Fore.RED}⢿⣿⣇⠀⠀⠀⠈⠏⠀ Sean felices <3".rjust(10))
    print(f"{Fore.RED}⠀⠻⣿⣷⣦⣤⣀⠀⠀⠀⠀⣾⡿⠃⠀".rjust(10))
    print(f"{Fore.RED}⠀⠀⠀⠀⠉⠉⠻⣿⣄⣴⣿⠟⠀⠀⠀".rjust(10))
    print(f"{Fore.RED}⠀⠀⠀⠀⠀⠀⠀⣿⡿⠟⠁⠀⠀⠀⠀".rjust(10))


def desmatcheos(idremitente): #integer
    os.system("cls")
    ALL.seek(0)
    encontrado = False #bool
    estencontrado = False #bool
    tam = os.path.getsize(AFL) #int
    if tam == 0:
        print(f"{Fore.WHITE}{Style.BRIGHT}No hay likes disponibles, por ende, no podría desmatchear en ningún universo existente.")
    else:
        iddestinatario = (input(f"{Fore.WHITE}{Style.BRIGHT}¿Con quién quiere desmatchearse? Ingrese la ID o nombre, por favor."))
        try:
            int(iddestinatario)
            iddestinatario = int(iddestinatario) #int
            ALE.seek(0)
            tamestudiantes = os.path.getsize(AFE) #int
            while ALE.tell() < tamestudiantes and not estencontrado:
                registro = pickle.load(ALE) #registro Estudinate()
                if registro.id == int(iddestinatario):
                    estencontrado = True
            if estencontrado == False:
                print(f"{Fore.RED}No se ha encontrado al estudiante en nuestra base de datos!")
                os.system("pause") #Se murio mi discord
            while ALL.tell() < tam and not encontrado:
                registro_anterior = ALL.tell() #int
                registro = pickle.load(ALL) #Likes()
                if registro.remitente == idremitente and registro.destinatario == iddestinatario:
                    encontrado = True
                    puntero = registro_anterior #int
            if encontrado == True:
                ALL.seek(puntero, 0)
                registrodumpeado = Likes() #Likes()
                registrodumpeado.remitente = "X" #string
                registrodumpeado.destinatario = "X" #string
                pickle.dump(registrodumpeado, ALL) 
                ALL.flush()
                print(f"{Fore.GREEN}¡Desmatcheo realizado con éxito!")
            else:
                print(f"{Fore.RED}No hubo un matcheo previamente entre ustedes dos...")
        except ValueError:
            supuestaid = -1 #int
            ALE.seek(0)
            tamestudiantes = os.path.getsize(AFE)
            while ALE.tell() < tamestudiantes and not estencontrado:
                registro = pickle.load(ALE)
                if registro.nombre == iddestinatario:
                    estencontrado = True
                    supuestaid = registro.id #int
            if estencontrado == False:
                print(f"{Fore.RED}No se ha encontrado al estudiante en nuestra base de datos!")
                os.system("pause")
                return False
            while ALL.tell() < tam and not encontrado:
                registro_anterior = ALL.tell()
                registro = pickle.load(ALL)
                if registro.remitente == idremitente and registro.destinatario == supuestaid:
                    encontrado = True
                    puntero = registro_anterior
            if encontrado == True:
                ALL.seek(puntero, 0)
                registrodumpeado = Likes() #objeto de tipo Likes()
                registrodumpeado.remitente = "X" #string
                registrodumpeado.destinatario = "X" #string
                pickle.dump(registrodumpeado, ALL)
                ALL.flush()
                print(f"{Fore.GREEN}¡Desmatcheo realizado con éxito!")
            else:
                print(f"{Fore.RED}No hubo un matcheo previamente entre ustedes dos...")

#Funcion busqueda likes
def busqueda_likes(iddado, idrecibido, nombre_destinatario, nombre_remitente):  
    dio_like = False
    tam_likes = os.path.getsize(AFL)
    ALL.seek(0)
    if tam_likes != 0:
        while ALL.tell() < tam_likes:
            RL = pickle.load(ALL)
            if RL.remitente == iddado and RL.destinatario == idrecibido:
                dio_like = True
        if dio_like == True:
            print(f"{Fore.MAGENTA}¡Ya se dieron like! ¡Están muy enamorados, {nombre_remitente} y {nombre_destinatario} {Fore.RED}{Style.BRIGHT}♥!")
        else:
            aux = Likes()
            aux.remitente = iddado
            aux.destinatario = idrecibido
            pickle.dump(aux,ALL)
            print(f"{Style.BRIGHT}{Fore.MAGENTA}Usted, {nombre_remitente}, le ha dado like a {nombre_destinatario}")
            ALL.flush()
    else:
            aux = Likes()
            aux.remitente = iddado
            aux.destinatario = idrecibido
            pickle.dump(aux,ALL)
            print(f"{Style.BRIGHT}{Fore.MAGENTA}Usted, {nombre_remitente}, le ha dado like a {nombre_destinatario}")
            ALL.flush()

def testeo_likes():
    ALL.seek(0,0)
    tam = os.path.getsize(AFL)
    i = 1
    while ALL.tell() < tam:
        reg = pickle.load(ALL)
        print(f"{Fore.WHITE}{Style.BRIGHT}Registro número ",i)
        i += 1
        print(f"{Fore.WHITE}{Style.BRIGHT}Remitente:", reg.remitente)
        print(f"{Fore.WHITE}{Style.BRIGHT}Destinatario:", reg.destinatario)
        

#ARRAY para obligar al usuario a digitar una materia válida
arreglo_materiasvalidas = ["AM", "Física", "Lógica", "AyED", "SyPN", "Inglés", "AyGA", "Arquitectura"]
for i in range(0,len(arreglo_materiasvalidas)):
    arreglo_materiasvalidas[i] = arreglo_materiasvalidas[i].lower()
lista_de_materias_validas = f"{Style.BRIGHT}Materias válidas: \n⸙ AM \n⸙ Física \n⸙ Lógica \n⸙ AyED \n⸙ SyPN \n⸙ Inglés \n⸙ AyGA\n⸙ Arquitectura"

#BUSCAR CANDIDATOS
def ver_candidatos():
    os.system('cls')
    t = os.path.getsize(AFE) #obtenemos los bytes
    if t == 0:
        print(f"{Fore.RED}No hay estudiantes registrados")
    else:
        emp = Estudiante()
        ALE.seek(0)
        cont = 1
        while ALE.tell() < t:
            print("Estudiante número: ",cont)
            emp = pickle.load(ALE)
            if emp.estado == True:
                mostrar_informacion(emp, True, 2)
            print()
            cont += 1

AFE = "c:\\ayed\\estudiantes.dat" #ARCHIVO FÍSICO
AFM = "c:\\ayed\\moderadores.dat" #ARCHIVO FÍSICO
AFA = "c:\\ayed\\administradores.dat" #ARCHIVO FÍSICO
AFL = "c:\\ayed\\likes.dat" #ARCHIVO FÍSICO
AFR = "c:\\ayed\\reportes.dat" #ARCHIVO FÍSICO

#Funcion creacion
def creacion(archivof):
    if not os.path.exists(archivof):
        archivol = open(archivof,"w+b")
    else:
        archivol = open(archivof,"r+b")
    return archivol

ALE = creacion(AFE)
ALM = creacion(AFM)
ALA = creacion(AFA)
ALL = creacion(AFL)
ALR = creacion(AFR)
RA = Administradores()
    
#Funcion gestionar candidatos
def gestionar_perfil():
    os.system("cls")
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.MAGENTA}{Style.BRIGHT}☆ Gestionando perfil".center(45))
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.WHITE}{Style.BRIGHT}a. Editar mis datos personales.")
    print(f"{Fore.WHITE}{Style.BRIGHT}b. Eliminar mi perfil.")
    print(f"{Fore.WHITE}{Style.BRIGHT}c. Volver.")
    eleccion = input(f"{Fore.MAGENTA}Ingrese su elección: ").lower()  
    if eleccion == "a":
        editar_datos(id_usuario_actual)
        input("")
    elif eleccion == "b":
        eliminar_perfil(id_usuario_actual)
    elif eleccion == "c":
        print(f"{Fore.GREEN}Volviendo al menú principal...")
        os.system("pause")
        return False
    else:
        print(f"{Style.DIM}{Fore.RED}¡OPCIÓN INVÁLIDA! ELIJA ENTRE LAS OPCIONES A-B-C")

def reto():
    cont = 0
    print(f"{Fore.RED}No hay ningún like, por tanto, no es posible hacer análisis alguno.")
    salida = input("Ingrese enter para salir!")
    while salida != "":
        cont += 1
        if cont >= 1 and cont <= 5:
            salida = input("Ingrese solo enter para salir...")
        else:
            print(f"{Style.DIM}{Fore.RED}¡Váyase! ˋ︿ˊ")
            print(f"{Style.BRIGHT}{Fore.RED}Toque cualquier botón. Ya no nos importa.")
            os.system("pause")

#Funcion reportes estadisticas
def reportes_estadisticos_alumnos(cant_alumnos, alumno):
    os.system("cls")
    arreglo_compilacion = [-1] * ((cant_alumnos - 1) * 2) #SE DETERMINA ESTA FÓRMULA PORQUE TENGO LA POSIBILIDAD DE N ALUMNOS - 1 PARA DAR LIKES Y LO MISMO PARA QUIENES PUEDAN DARME LIKE A MÍ. A LO SUMO SOBRAN ESPACIOS
    for i in range(0,(cant_alumnos-1)*2): #el arrego es arr[0..(cant_alumnos -1)*2.. 2]
        arreglo_compilacion[i] = [-1] * 2
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.GREEN}Bienvenido al menú de reportes estadísticos!")
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
    opc = "m" #char
    ALL.seek(0)
    tam = os.path.getsize(AFL) #int
    if tam != 0:
        cont = 0 #int
        while ALL.tell() < tam:
            registro_likes = pickle.load(ALL)
            if registro_likes.remitente == alumno or registro_likes.destinatario == alumno:
                arreglo_compilacion[cont][0] = registro_likes.remitente
                arreglo_compilacion[cont][1] = registro_likes.destinatario
                cont += 1
    while opc != "d":
        opc = 'm'
        print(f"{Style.BRIGHT} ¿Qué opción de las siguientes quiere? \n {Fore.BLUE}a.{Fore.RESET} Ver el porcentaje de los likes que dio y no recibió \n {Fore.GREEN}b.{Fore.RESET} Ver el porcentaje de likes que recibió y no dio \n {Fore.MAGENTA}c.{Fore.RESET} Ver el porcentaje de likes correspondidos\n d. Salir")
        while opc not in ['a', 'b', 'c', 'd']:
            opc = input("Ingrese su opción aquí: ")
        match opc:
            case 'a':
                cont_dados_y_no_recibidos = 0 #int
                likes_dados = 0 #int
                if os.path.getsize(AFL) != 0:
                    for i in range(0,(cant_alumnos-1)*2):
                        if arreglo_compilacion[i][0] != alumno and arreglo_compilacion[i][0] != "X":
                            nada = None #bool (?
                        else:
                            likes_dados += 1
                            alumno_a_buscar = arreglo_compilacion[i][1] #int
                            encontro = False #Bool
                            pivote = 0 #int
                            while pivote < ((cant_alumnos - 1) * 2) and not encontro:
                                if arreglo_compilacion[pivote][0] == alumno_a_buscar and arreglo_compilacion[pivote][1] == alumno:
                                    encontro = True
                                pivote += 1
                            if not encontro:
                                cont_dados_y_no_recibidos += 1
                    if likes_dados != 0:
                        print(f"{Fore.BLUE}Cantidad de dados y no recibidos: {cont_dados_y_no_recibidos}")
                        os.system("pause")
                    else:
                        print(f"{Fore.BLUE}Usted no le dio like a nadie...")
                        os.system("pause")
                else:
                    reto()
            case 'b':
                cont_no_dados_y_recibidos = 0 #int
                likes_posiblemente_no_dados = 0 #int
                if os.path.getsize(AFL) != 0:
                    for i in range(0,(cant_alumnos-1)*2):
                        if arreglo_compilacion[i][1] != alumno and arreglo_compilacion[i][0] != "X":
                            nada = None
                        else:
                            likes_posiblemente_no_dados += 1 #int
                            alumno_a_buscar = arreglo_compilacion[i][0] #int
                            encontro = False #bool
                            pivote = 0 #int
                            while pivote < ((cant_alumnos - 1) * 2) and not encontro:
                                if arreglo_compilacion[pivote][0] == alumno and arreglo_compilacion[pivote][1] == alumno_a_buscar:
                                    encontro = True
                                pivote += 1
                            if not encontro:
                                cont_no_dados_y_recibidos += 1 #int
                    if likes_posiblemente_no_dados != 0:
                        print(f"{Fore.GREEN}La cantidad de likes no dados y recibidos es de: {cont_no_dados_y_recibidos}")
                        os.system("pause")
                    else:
                        print(f"{Fore.GREEN}Nadie le dio likes :(")
                        os.system("pause")
                else:
                    reto()
            case 'c':
                cont_dados_y_recibidos = 0 #int
                likes_dados = 0 #int
                if os.path.getsize(AFL) != 0:
                    for i in range(0,(cant_alumnos-1)*2):
                        if arreglo_compilacion[i][0] != alumno and arreglo_compilacion[i][0] != "X":
                            nada = None
                        else:
                            likes_dados += 1 #int
                            alumno_a_buscar = arreglo_compilacion[i][1] #int
                            encontro = False #bool
                            pivote = 0 #int
                            while pivote < ((cant_alumnos - 1) * 2) and not encontro:
                                if arreglo_compilacion[pivote][0] == alumno_a_buscar and arreglo_compilacion[pivote][1] == alumno:
                                    cont_dados_y_recibidos += 1
                                pivote += 1
                    if likes_dados != 0:
                        print(f"{Fore.MAGENTA}La cantidad de likes que dio y son correspondidos: {round(cont_dados_y_recibidos/likes_dados, 3) * 100}%")
                        os.system("pause")
                    else:
                        print(f"{Fore.MAGENTA}Usted no le dio like a nadie...")
                        
                        os.system("pause")
                else:
                    reto()
            case 'd':
                print(f"{Fore.MAGENTA}Devuélvase al menú!")
                opc = 'd'

def reportes_estadisticos_administradores():
    #cant report
    os.system("cls")
    cant = cantidadregistros() #int
    if cant != 0:
        t = os.path.getsize(AFR) #int
        #porcentaje reportes ignorados
        ig = 0 #int
        ALR.seek(0)
        while ALR.tell() < t:
            r = pickle.load(ALR)
            if r.estado == 2:
                ig += 1
        print(f"{Fore.GREEN}Porcentaje de reportes ignorados:",ig/cant*100,"%")
        #porcentaje reportes aceptados
        ig = 0
        ALR.seek(0)
        while ALR.tell() < os.path.getsize(AFR):
            r = pickle.load(ALR)
            if r.estado == 1:
                ig += 1
        print(f"{Fore.GREEN}Porcentaje de reportes aceptados:",ig/cant*100,"%")
        #mod que mas cant de rportes ignoro
        ALM.seek(0)
        tm = os.path.getsize(AFM) #int
        cantmax = 0 #int
        nommaxi = 0 #int
        while ALM.tell() < tm:
            r = pickle.load(ALM)
            if r.repi > cantmax:
                cantmax = r.repi
                nommaxi = r.idmod
        if nommaxi == 0:
            print(f"{Fore.GREEN}No hubo moderadores que ignoren reportes")
        else:
            print(f"{Fore.GREEN}El moderador que ignoró más reportes ignoró fue",nommaxi)
        #mod que mas cant de rportes aceptó
        ALM.seek(0)
        cantmax = 0 #int
        nommaxa = 0
        while ALM.tell() < tm:
            r = pickle.load(ALM)
            if r.repa > cantmax:
                cantmax = r.repi
                nommaxa = r.idmod
        if nommaxa == 0:
            print(f"{Fore.GREEN}No hubo moderadores que acepten reportes")
        else:
            print(f"{Fore.GREEN}El moderador que aceptó más reportes aceptó fue",nommaxa)
        #mod que mas cant de rportes procesó
        ALM.seek(0)
        cantmaxt = 0 #int
        nommaxt = 0
        while ALM.tell() < tm:
            r = pickle.load(ALM)
            tot = r.repa + r.repi
            if tot > cantmaxt:
                cantmaxt = tot
                nommaxt = r.idmod
        if nommaxt == 0:
            print(f"{Fore.GREEN}No hubo moderadores que trabajen con reportes")
        else:
            print(f"{Fore.GREEN}El moderador que procesó más reportes fue:",nommaxt)
    else:
        print(f"{Fore.RED}No hay datos para mostrar")

#Funcion gestionar candidatos
def gestionar_candidato(): #retorno:boolean
    os.system("cls")
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.MAGENTA}{Style.BRIGHT}☆ Gestionando candidatos".center(45))
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━\n")
    print(f"{Fore.WHITE}{Style.BRIGHT}a. Ver candidatos.")
    print(f"{Fore.WHITE}{Style.BRIGHT}b. Reportar un candidato.")
    print(f"{Fore.WHITE}{Style.BRIGHT}c. Revelar candidatos.")
    print(f"{Fore.WHITE}{Style.BRIGHT}d. Volver.")
    eleccion = input("Ingrese su elección: ").lower() #char
    if eleccion == "a":
        ver_candidatos() 
    elif eleccion == "b":
        reportar_candidato(id_usuario_actual)
    elif eleccion == "c":
        global byte_usuario
        revelar_candidato(id_usuario_actual)
        os.system("pause")
    elif eleccion == "d":
        print(f"{Fore.CYAN}Volviendo al menú principal...")
        return False
    else:
        print(f"{Style.BRIGHT}{Fore.RED}¡OPCIÓN INVÁLIDA! ELIJA ENTRE LAS OPCIONES A-B-C")

def revelar_candidato(id):
    global byte_usuario
    total_selec = 0 #int
    b = ["*"] * 3
    encontrado = False
    ALE.seek(0)
    while ALE.tell() < os.path.getsize(AFE) and not encontrado:
        puntero = ALE.tell()
        registro = pickle.load(ALE)
        if registro.id == id:
            puntero_definitivo = puntero
            encontrado = True
    ALE.seek(puntero_definitivo)
    a = pickle.load(ALE)
    if a.revelar == True:
        tm = os.path.getsize(AFL)
        primera_vez = True
        ALL.seek(0)
        while ALL.tell() < tm:
            pos = ALL.tell()
            candidato = pickle.load(ALL)
            pos2 = ALL.tell()
            if candidato.destinatario == id:
                otro = candidato.remitente
                bothlike = False
                tm2 = os.path.getsize(AFL)
                ALL.seek(0)
                while ALL.tell() < tm2 and not bothlike:
                    like2 = pickle.load(ALL)
                    if like2.remitente == id and like2.destinatario == otro:
                        bothlike = True
                if not bothlike:
                    if total_selec < 3:
                        b[total_selec] = otro
                        total_selec += 1
                    elif random.random() < 3 / (total_selec + 1):
                        reemplazo = random.randint(0, 2)
                        b[reemplazo] = otro
                ALL.seek(pos2)
        if total_selec == 0:
            print(f"{Fore.RED}No se encontraron personas que le hayan dado like a su perfil :( (no se le restarán créditos)")
            return True
        else:
            print(f"{Fore.WHITE}{Style.BRIGHT}Candidatos revelados: ")
            for i in range(2):
                if b[i] != "*":
                    print(f"{Fore.WHITE}{Style.BRIGHT}ID de usuario:",b[i])
            ALE.seek(byte_usuario)
            a = pickle.load(ALE)
            a.revelar = False
            ALE.seek(byte_usuario)
            pickle.dump(a,ALE)
            ALE.flush()
            return True
    else:
        print(f"{Fore.RED}Usted no tiene créditos suficientes para revelar candidatos")
        return True
    

#Funcion gestionar usuarios
def gestionar_usuarios_mod():
    os.system("cls")
    opc = "*"
    while opc != "b":
        print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
        print(f"{Fore.MAGENTA}{Style.BRIGHT}☆ Gestionando usuarios".center(45))
        print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━\n")
        print(f"{Fore.WHITE}{Style.BRIGHT}a. Desactivar usuario")
        print(f"{Fore.WHITE}{Style.BRIGHT}b. Volver")
        while opc != "a" and opc != "b":
            opc = str(input("- "))
        if opc == "a":
            eleccion = input("Ingresar el email o ID del estudiante: ")
            if desactivar_usuario(eleccion,2):
                print(f"{Fore.GREEN}El usuario" ,eleccion, "ha sido desactivado con éxito.")
                os.system("pause")
            opc = "*"
        if opc == "b":
            os.system("pause")

#Funcion para reportar candidato
def reportar_candidato(id_de_quien_reporta):
    tam = os.path.getsize(AFE) #Pedimos tamaño total del archivo REPORTES, tam = int

    if tam == 0:
        print(f"{Style.BRIGHT}{Fore.RED}No hay estudiantes registrados D:")
        return False

    ALE.seek(0,0) #Cargamos al puntero al inicio del programa

    id_o_nombre = input(f"{Fore.WHITE}{Style.BRIGHT}Ingrese el ID o nombre del estudiante que quiere reportar: ") #string

    #Si el usuario decide digitar por id llamamos a esta funcion con try
    try:
        claveCandidato = int(id_o_nombre) #int

    #SI el usuario DECIDE digitar por nombre entonces llamamso a esta funcion
    except ValueError:
        claveCandidato = None #int (por ahora NaN)
        ALE.seek(0,0)
        tam = os.path.getsize(AFE) #int
        while ALE.tell() < tam:
            registro = pickle.load(ALE) #Estudiantes()
            if registro.nombre.strip().lower() == id_o_nombre.strip().lower():
                claveCandidato = registro.id   #int                                            
        if not claveCandidato:
            print(f"{Fore.RED}No se encontró a ningún usuario con ese nombre!")
            os.system("pause")
            return False
        
    ALE.seek(0)
    band = False #bool
    #Realizamos busqueda del candidato en e l archivo 
    while ALE.tell() < tam: #Mientras el puntero en la posicion actual sea menor al tam 
        estudiante = pickle.load(ALE) #Cargamos los registros de archivo estudiante
        if estudiante.id == claveCandidato:
            band = True
            motivo = input("Ingrese el motivo por el cual reporta al alumno: ")
            if estudiante.id != id_de_quien_reporta:
                nuevo_reporte = Reportes() #Aca llamamos al reportes para tener acceso a los datos de la clase
                nuevo_reporte.id_reportante = id_de_quien_reporta
                nuevo_reporte.id_reportado = claveCandidato
                nuevo_reporte.razon = motivo.ljust(255, ' ')
                nuevo_reporte.estado = 0 #MODELO DE DATOS -> 0 PORQUE NO FUE VISTO, SERÍA 1 SI HA SIDO TOMADO Y DESACTIVADO, SERÍA 2 SI HA SIDO IGNORADO
                pickle.dump(nuevo_reporte, ALR) #Cargamos los datos de estudiante en el archivo
                ALR.flush() #Nos aseguramos que se carguen inmediatamente 
                print(f"{Fore.GREEN}Reporte registrado exitosamente contra el usuario {nuevo_reporte.id_reportado}.")
                print(f"{Fore.LIGHTRED_EX}Motivo: {Fore.RESET}")
                print(nuevo_reporte.razon.strip())
            else:
                print(f"{Fore.LIGHTMAGENTA_EX}No auspiciamos el amor propio, pero tampoco el autosabotaje. No se reporte.")
    if band == False:
        print(f"{Fore.RED}Los datos ingresados no coinciden con ninguno de los usuarios preexistentes")
        os.system("pause")  
#
#Funcion gestionar usuarios adm     
def gestionar_usuarios_adm():
    os.system("cls")
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
    print(f"{Fore.MAGENTA}{Style.BRIGHT}☆ Gestionando usuarios".center(45))
    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━\n")
    print(f"{Fore.WHITE}{Style.BRIGHT}a. Eliminar un usuario")             
    print(f"{Fore.WHITE}{Style.BRIGHT}b. Dar de alta un moderador")
    print(f"{Fore.WHITE}{Style.BRIGHT}c. Desactivar usuario")
    print(f"{Fore.WHITE}{Style.BRIGHT}d. Volver")
    opc = input("")
    while opc.lower() != "a" and opc.lower() != "b" and opc.lower() != "c" and opc.lower() != "d":
        opc = input("")
    if opc == "a":
        eliminar_usuario_menu()
    elif opc == "b":
        alta_moderador()
    elif opc == "c":
        opcion_admin()
    else:
        return True
#Funcion PPAL
def ppal():
    esentero = False #int
    opc = -1    #int
    bool_login = login() #bool
    while opc != 0 and bool_login == True:
        if tipo == "E":
            menu_estudiante()
            opc = input("Digite número entre [0-4]: ") #int
            while validaRangoEntero(opc,-1,4):
                print("Digite número entre [0-4]: ")
                opc = input("-")
            opc = int(opc)
            if opc == 1:
                gestionar_perfil()
                os.system("pause")
                opc = 5
            elif opc == 2:
                gestionar_candidato()
                os.system("pause")
                opc = 5
            elif opc == 3:
                print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
                print(Style.BRIGHT +"SU ID:", id_usuario_actual)
                print(f"{Fore.WHITE}{Style.BRIGHT}¿Quiere matchearse o cancelar un matcheo?\n")
                print(f"{Fore.WHITE}{Style.BRIGHT}OPCIONES:\n0.Matchearme\n1.Desmatchearme")
                print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
                opcmatch = 2 #int
                while opcmatch != 1 and opcmatch != 0:
                    opcm = input(f"{Fore.WHITE}{Style.BRIGHT}Ingrese su opción:\n")#int
                    if opcm.strip() == '':
                        print(f"{Fore.RED}Ingrese una opción válida")
                    else:
                        try:
                            opcmatch = int(opcm)
                            if opcmatch != 1 and opcmatch != 0:
                                print(f"{Fore.RED}Ingrese una opción válida")
                        except ValueError:
                            print(f"{Fore.RED}Ingrese una opción válida")
                if opcmatch == 0:
                    matcheos(id_usuario_actual)
                elif opcmatch == 1:
                    desmatcheos(id_usuario_actual)
                os.system("pause")
                opc = 5
            elif opc == 4:
                reportes_estadisticos_alumnos(cuenta_estudiantes(), id_usuario_actual) #Hay que poner la cantidad de alumnos por parámetro
                os.system("pause")
                opc = 5
            elif opc ==-1:
                alta_adm()
                os.system("pause")
            else:
                    print(f"\n{Style.BRIGHT}{Fore.CYAN}Gracias por visitarnos =D....\n\n")
                    ALA.close()
                    ALE.close()
                    ALL.close()
                    ALM.close()
                    ALR.close()
        elif tipo == "M":
            menu_moderador()
            opc = input("Ingrese opcion [0-2]: ")
            while validaRangoEntero(opc, 0 , 2):
                opc = input(f"{Fore.RED}Incorrecto - Ingrese opcion [0-2]: ")
            opc = int(opc)
            if opc == 1:
                gestionar_usuarios_mod()
                os.system("pause")
                opc = 5
            elif opc == 2:
                gestionar_reportes()
                opc = 5
            else:
                print(f"\n{Style.BRIGHT}{Fore.CYAN}Gracias por visitarnos =D....\n\n")
                ALA.close()
                ALE.close()
                ALL.close()
                ALM.close()
                ALR.close()
        elif tipo == "A":
            menu_admin()
            opc = input("Ingrese opcion [0-5]: ")
            while validaRangoEntero(opc, 0, 5):
                opc = input(f"{Fore.RED}Incorrecto - Ingrese opcion [0-5]: ")
            opc = int(opc)
            if opc == 1:
                gestionar_usuarios_adm()
                os.system("pause")
                opc = 5
            elif opc == 2:
                os.system("cls")
                print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
                print(f"{Fore.MAGENTA}{Style.BRIGHT}☆ Gestionando reportes".center(45))
                print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━✰━━━━━━━━━━━━━━━━━━━━")
                print("a. Ver reportes")
                print("B. Salir")
                elec = input("- ") #char
                while elec.lower() != "a" and elec.lower() != "b":
                    elec = input("- ")
                if elec.lower() == "a":
                    gestionar_reportes()
                    os.system("pause")
                    opc = 5
                else:
                    opc = 5
            elif opc == 3:
                reportes_estadisticos_administradores()
                os.system("pause")
                opc = 5
            elif opc == 4:
                puntuando_candidatos(cuenta_estudiantes())
                os.system("pause")
                opc = 5
            else:
                print(f"\n{Style.BRIGHT}{Fore.CYAN}Gracias por visitarnos =D....\n\n")
                ALA.close()
                ALE.close()
                ALL.close()
                ALM.close()
                ALR.close()

#Funcion gestionar reportes
def gestionar_reportes():
    global pointer_reportante
    global pointer_reportado
    os.system("cls")
    ALR.seek(0)
    rep = 0 #int
    pos = 0 #int
    tm = os.path.getsize(AFR) #int
    while ALR.tell() < tm:
        pos = ALR.tell() #int
        r = pickle.load(ALR) #Reportes()
        if getattr(r,"estado", None) == 0:
            os.system("pause")
            encountered = False #bool
            encontrado = False #bool
            reportante = r.id_reportante #int
            reportado = r.id_reportado #int
            ALE.seek(0)
            while ALE.tell() < os.path.getsize(AFE) and not (encontrado and encountered):
                pointer = ALE.tell()                                                                                                                                                              
                register = pickle.load(ALE) #Estudiantes()
                if register.id == reportante:
                    encontrado = True
                    pointer_reportante = pointer
                if register.id == reportado:
                    encountered = True
                    pointer_reportado = pointer
            ALE.seek(pointer_reportante)
            reg_reportante = pickle.load(ALE)
            if reg_reportante.estado:    
                ALE.seek(pointer_reportado)
                reg_reportado = pickle.load(ALE)
                if reg_reportado.estado:
                    ALR.seek(pos)
                    r = pickle.load(ALR)
                    rep +=1
                    print("REPORTE", rep)
                    print(f"{Fore.WHITE}{Style.BRIGHT}☆━━━━━━━━━━━━━━━━━━━━━━━━━━━☆")
                    print(f"{Fore.WHITE}{Style.BRIGHT}ID del reportante:",r.id_reportante)
                    print(f"{Fore.WHITE}{Style.BRIGHT}ID del reportado:",r.id_reportado)
                    print(f"{Fore.WHITE}{Style.BRIGHT}Razón del reporte",r.razon)
                    print(f"{Fore.WHITE}{Style.BRIGHT}━━━━━━━━━━━━━━━━━━━━━━━━━━━")
                    print(f"{Fore.WHITE}{Style.BRIGHT}Elija una opción:")
                    print(f"{Fore.WHITE}{Style.BRIGHT}1. Ignorar reporte")
                    print(f"{Fore.WHITE}{Style.BRIGHT}2. Bloquear usuario reportado")
                    print(f"{Fore.WHITE}{Style.BRIGHT}☆━━━━━━━━━━━━━━━━━━━━━━━━━━━☆")
                    opc = str(input("- ")) #string
                    while opc != "1" and opc != "2":
                        opc = str(input("- "))
                    match opc:
                        case "2":
                            ALE.seek(pointer_reportado)
                            e = pickle.load(ALE) #Estudiantes()
                            e.estado = False #Bool
                            ALE.seek(pointer_reportado)
                            print(f"{Fore.WHITE}{Style.BRIGHT}El usuario número:",reportado,"ha sido desactivado.")
                            ALR.seek(pos)
                            r = pickle.load(ALR) #Reportes()
                            r.estado = 1
                            ALR.seek(pos)
                            ALM.seek(0)
                            encontrado = False
                            try:
                                while ALM.tell() < os.path.getsize(AFM) and not encontrado:
                                    puntero = ALM.tell() #int
                                    reg = pickle.load(ALM) #Moderadores()
                                    if reg.idmod == int(id_usuario_actual): #int
                                        punteroutil = puntero #int
                                        encontrado = True
                                ALM.seek(punteroutil)
                                moderador = pickle.load(ALM) #Moderadores()
                                moderador.repa += 1 #int
                                ALM.seek(punteroutil)
                                pickle.dump(moderador,ALM)
                                ALM.flush()
                            except NameError:
                                nada = "nada"
                            pickle.dump(r,ALR)
                            pickle.dump(e,ALE)
                            ALR.flush()
                            ALE.flush()
                        case "1":
                            ALR.seek(pos)
                            r = pickle.load(ALR) #Reportes()
                            r.estado = 2 #int
                            ALR.seek(pos) #int
                            pickle.dump(r,ALR)
                            print(f"{Fore.GREEN}Reporte ignorado.")
                            encontrado = False
                            ALM.seek(0)
                            try:
                                while ALM.tell() < os.path.getsize(AFM) and not encontrado:
                                    puntero = ALM.tell() #int
                                    reg = pickle.load(ALM) #Moderadores()
                                    if reg.idmod == int(id_usuario_actual): #int
                                        punteroutil = puntero #int
                                        encontrado = True
                                ALM.seek(puntero)
                                moderador = pickle.load(ALM) #Moderadores()
                                moderador.repi += 1
                                ALM.seek(puntero)
                                pickle.dump(moderador, ALM)
                                ALM.flush()
                            except NameError:
                                nada = "nada"
                            ALR.flush()
    if rep == 0:
        print(f"{Fore.RED}No hay reportes disponibles.")

ppal()