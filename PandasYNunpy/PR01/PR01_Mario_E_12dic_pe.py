import pandas as pd
import pprint as pprint
from datetime import date
excel = "PR01 Datos.xlsx"


def cargar_datos():
    with pd.ExcelFile(excel, engine="openpyxl") as xls:
        nombres_hojas = xls.sheet_names
        datos = {}
        for hoja in nombres_hojas:
            df = pd.read_excel(xls, sheet_name=hoja)
            df = df.fillna("")
            datos[hoja] = df.to_dict(orient="records")
    print("Datos cargados")
    return datos
datos = cargar_datos()

def guardar_datos(datos):
    with pd.ExcelWriter(excel, engine="openpyxl") as writer:
        for hoja, lista in datos.items():
            df = pd.DataFrame(lista)
            df.to_excel(writer, sheet_name=hoja, index=False)
    print("Datos guardados")

def validar_email_corporativo(email_corporativo: str):
    return email_corporativo.strip().endswith('@g.educaand.es')

def generar_email_corporativo_alumno(alumno_id: str):
    return f"al{alumno_id[3:]}@g.educaand.es"
def generar_email_corporativo_profesor(profesor_nombre: str, profesor_apellidos: str):
    primer_apellido = profesor_apellidos.split()[0]
    return f"{profesor_nombre[:1].lower()}{primer_apellido.lower()}@g.educaand.es"
def alta_alumno(datos):
    ids_alumnos = []
    for alumno in datos["Alumnos"]:
        ids_alumnos.append(alumno.get("id_persona", "").strip().upper())
        
    id = str(input("Pon el id del alumno nuevo: ")).strip().upper()
    if id in ids_alumnos:
        print("Ese ID ya existe pon otro")
        return
    nombre = str(input("Pon el nombre del alumno nuevo: ")).strip().title()
    apellidos = str(input("Pon los apellidos del alumno nuevo: ")).strip().title()
    telefono = int(input("Pon el numero de telefono del alumno nuevo: "))
    email_corporativo = generar_email_corporativo_alumno(id)
    email_personal = str(input("Pon el correo personal: ")).strip().lower()
    grupo_actual = str(input("Pon el grupo (DAW1 / DAW2): ")).strip().upper()
    fecha_ingreso = str(date.today())
    curso_academico = '2025-2026'

    nuevo_alumno = {
        "id_persona": id,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": email_corporativo,
        "email_personal": email_personal,
        "fecha_ingreso": fecha_ingreso,
        "fecha_salida": "",
        "grupo_actual": grupo_actual,
        "curso_academico": curso_academico
    }
    datos["Alumnos"].append(nuevo_alumno)
    print(f"Alumno {nombre} dado de alta")

def alta_profesor(datos):
    ids_profesores = []
    for profesor in datos["Profesores"]:
        ids_profesores.append(profesor.get("id_persona", "").strip().upper())
        
    id = str(input("Pon el id del profesor nuevo: ")).strip().upper()
    if id in ids_profesores:
        print("Ese ID ya existe pon otro")
        return
    nombre = str(input("Pon el nombre del profesor nuevo: ")).strip().title()
    apellidos = str(input("Pon los apellidos del profesor nuevo: ")).strip().title()
    telefono = int(input("Pon el numero de telefono del profesor nuevo: "))
    email_corporativo = generar_email_corporativo_profesor(nombre, apellidos)
    email_personal = str(input("Pon el correo personal: ")).strip().lower()
    fecha_ingreso = str(date.today())
    curso_academico = '2025-2026'
    asignaturas_impartidas = ""

    nuevo_profesor = {
        "id_persona": id,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": email_corporativo,
        "email_personal": email_personal,
        "fecha_ingreso": fecha_ingreso,
        "fecha_salida": "",
        "curso_academico": curso_academico,
        "asignaturas_impartidas": asignaturas_impartidas
    }
    datos["Profesores"].append(nuevo_profesor)
    print(f"Profesor {nombre} dado de alta")

def alta_conserje(datos):
    ids_conserjes = []
    for conserje in datos["Conserjeria"]:
        ids_conserjes.append(conserje.get("id_persona", "").strip().upper())
        
    id = str(input("Pon el id del conserje nuevo: ")).strip().upper()
    if id in ids_conserjes:
        print("Ese ID ya existe pon otro")
        return
    nombre = str(input("Pon el nombre del conserje nuevo: ")).strip().title()
    apellidos = str(input("Pon los apellidos del conserje nuevo: ")).strip().title()
    telefono = int(input("Pon el numero de telefono del conserje nuevo: "))
    email_corporativo = "N/A"
    email_personal = str(input("Pon el correo personal: ")).strip().lower()
    fecha_ingreso = str(date.today())
    turno = str(input("Pon el turno (Mañana o Tarde): ")).strip().lower()
    if turno not in ("mañana", "tarde"):
        return print("El turno debe ser solo de mañana o de tarde")
    
    nuevo_conserje = {
        "id_persona": id,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": email_corporativo,
        "email_personal": email_personal,
        "fecha_ingreso": fecha_ingreso,
        "fecha_salida": "",
        "turno": turno.title()
    }
    datos["Conserjeria"].append(nuevo_conserje)
    print(f"Conserje {nombre} dado de alta")

def alta_personal_limpieza(datos):
    ids_limpiadores = []
    for limpiador in datos["Limpieza"]:
        ids_limpiadores.append(limpiador.get("id_persona", "").strip().upper())

    id = str(input("Pon el id del limpiador nuevo: ")).strip().upper()
    if id in ids_limpiadores:
        print("Ese ID ya existe pon otro")
        return
    nombre = str(input("Pon el nombre del limpiador nuevo: ")).strip().title()
    apellidos = str(input("Pon los apellidos del limpiador nuevo: ")).strip().title()
    telefono = int(input("Pon el numero de telefono del limpiador nuevo: "))
    email_corporativo = "N/A"
    email_personal = str(input("Pon el correo personal: ")).strip().lower()
    fecha_ingreso = str(date.today())
    turno = str(input("Pon el turno (Mañana o Tarde): ")).strip().lower()
    if turno not in ("mañana", "tarde"):
        return print("El turno debe ser solo de mañana o de tarde")
    zona_asignada = str(input("Pon la zona asignada (Planta Baja, Planta 1, Planta 2): ")).strip().title()
    if zona_asignada not in ("Planta Baja", "Planta 1", "Planta 2"):
        return print("La zona asignada debe ser entre Planta Baja, Planta 1 y Planta 2")
        
    nuevo_limpiador = {
        "id_persona": id,
        "nombre": nombre,
        "apellidos": apellidos,
        "telefono": telefono,
        "email_corporativo": email_corporativo,
        "email_personal": email_personal,
        "fecha_ingreso": fecha_ingreso,
        "fecha_salida": "",
        "turno": turno.title(),
        "zona_asignada": zona_asignada
    }
    datos["Limpieza"].append(nuevo_limpiador)
    print(f"Limpiador {nombre} dado de alta")

def baja_alumno(datos):
    id = str(input("Pon el id del alumno a dar de baja: ")).strip().upper()
    id_encontrado = False
    for alumno in datos["Alumnos"]:
        if alumno.get("id_persona", "") == id:
            id_encontrado = True
            alumno["fecha_salida"] = str(date.today())
            print("Baja del alumno hecha")
    if id_encontrado is False:
        print("No hay ningun alumno con ese id")

def baja_profesor(datos):
    id = str(input("Pon el id del profesor a dar de baja: ")).strip().upper()
    id_encontrado = False
    for profesor in datos["Profesores"]:
        if profesor.get("id_persona", "") == id:
            id_encontrado = True
            profesor["fecha_salida"] = str(date.today())
            print("Baja del profesor hecha")
    if id_encontrado is False:
        print("No hay ningun profesor con ese id")

def baja_conserje(datos):
    id = str(input("Pon el id del conserje a dar de baja: ")).strip().upper()
    id_encontrado = False
    for conserje in datos["Conserjeria"]:
        if conserje.get("id_persona", "") == id:
            id_encontrado = True
            conserje["fecha_salida"] = str(date.today())
            print("Baja del conserje hecha")
    if id_encontrado is False:
        print("No hay ningun conserje con ese id")

def baja_limpiador(datos):
    id = str(input("Pon el id del limpiador a dar de baja: ")).strip().upper()
    id_encontrado = False
    for limpiador in datos["Limpieza"]:
        if limpiador.get("id_persona", "") == id:
            id_encontrado = True
            limpiador["fecha_salida"] = str(date.today())
            print("Baja del limpiador hecha")
    if id_encontrado is False:
        print("No hay ningun limpiador con ese id")

def alerta_alumnos_daw1(datos):
    alumnos_daw1 = []
    for alumno in datos["Alumnos"]:
        if alumno.get("fecha_salida", "").strip().lower() != "":
            continue
        if alumno.get("grupo_actual", "").strip().lower() == "daw1":
            alumnos_daw1.append(alumno)
    if len(alumnos_daw1) < 10:
        return f"Faltan alumnos en DAW1 (Actual: {len(alumnos_daw1)} / Mínimo: 10)"
    if len(alumnos_daw1) > 20:
        return f"Sobran alumnos en DAW1 (Actual: {len(alumnos_daw1)} / Máximo: 10)"
def alerta_alumnos_daw2(datos):
    alumnos_daw2 = []
    for alumno in datos["Alumnos"]:
        if alumno.get("fecha_salida", "").strip().lower() != "":
            continue
        if alumno.get("grupo_actual", "").strip().lower() == "daw2":
            alumnos_daw2.append(alumno)
    if len(alumnos_daw2) < 10:
        return f"Faltan alumnos en DAW2 (Actual: {len(alumnos_daw2)} / Mínimo: 10)"
    if len(alumnos_daw2) > 20:
        return f"Sobran alumnos en DAW2 (Actual: {len(alumnos_daw2)} / Máximo: 10)"
    
def alerta_asignatura_profesor_asignado(datos):
    ids_profesores = set()
    for profesor in datos["Profesores"]:
        ids_profesores.add(profesor.get("id_persona", "").strip().lower())
    sin_profesor = []
    for asignatura in datos["Asignaturas"]:
        profesor = asignatura.get("id_profesor_asignado", "").strip().lower()
        if profesor == "" or profesor not in ids_profesores:
            sin_profesor.append(asignatura.get("id_asignatura", ""))
    if sin_profesor:
        return f"Asignaturas sin profesor asignado {sin_profesor}"
def alerta_personal_consejeria(datos):
    conserjes_activos = []
    for conserje in datos["Conserjeria"]:
        if conserje.get("fecha_salida", "") != "":
            continue
        conserjes_activos.append(conserje)
    if len(conserjes_activos) > 4:
        return "Sobra personal de consejeria"
    if len(conserjes_activos) < 4:
        return "Falta personal de conserjeria"
def alerta_turno_consejeria(datos):
    mañana = 0
    tarde = 0
    for conserjes in datos["Conserjeria"]:
        if conserjes.get("fecha_salida", "") != "":
            continue
        if conserjes.get("turno").strip().lower() == "mañana":
            mañana += 1
        if conserjes.get("turno").strip().lower() == "tarde":
            tarde += 1
    if mañana != 2 or tarde != 2:
        return "El personal de consejeria tiene que ser 2 de mañana y 2 de tarde"
def alerta_personal_limpieza(datos):
    limpiadores_activos = []
    for limpiadores in datos["Limpieza"]:
        if limpiadores.get("fecha_salida", "") != "":
            continue
        limpiadores_activos.append(limpiadores)
    if len(limpiadores_activos) < 6:
        return "Falta personal de limpieza"
def alerta_turnos_limpieza(datos):
    mañana = 0
    tarde = 0
    for limpiador in datos["Limpieza"]:
        if limpiador.get("fecha_salida", "") != "":
            continue
        if limpiador.get("turno").strip().lower() == "mañana":
            mañana += 1
        if limpiador.get("turno").strip().lower() == "tarde":
            tarde += 1
    if mañana != 3 or tarde != 3:
        return "Reparto de turnos del personal de limpieza incorrecto"
def alerta_zonas_limpieza(datos):
    plantas = ['Planta Baja', 'Planta 1', 'Planta 2']
    turnos = ['Mañana', 'Tarde']
    cubiertos = set()
    descubiertos = []
    for limpiador in datos["Limpieza"]:
        if limpiador.get("fecha_salida", "") != "":
            continue
        planta = limpiador.get("zona_asignada").strip().title()
        turno = limpiador.get("turno").strip().title()
        if planta and turno:
            cubiertos.add((planta, turno))
    for planta in plantas:
        for turno in turnos:
            if (planta, turno) not in cubiertos:
                descubiertos.append((planta, turno))
    if len(descubiertos) != 0:
        return f"Zonas asignadas al personal de limpieza mal repartidos: {descubiertos}"

def mostrador_de_alertas(datos):
    alerta_a_d1 = alerta_alumnos_daw1(datos)
    alerta_a_d2 = alerta_alumnos_daw2(datos)
    alerta_a_s_p_a = alerta_asignatura_profesor_asignado(datos)
    alerta_p_c = alerta_personal_consejeria(datos)
    alerta_t_c = alerta_turno_consejeria(datos)
    alerta_p_l = alerta_personal_limpieza(datos)
    alerta_t_l = alerta_turnos_limpieza(datos)
    alerta_z_l = alerta_zonas_limpieza(datos)
    alertas = [alerta_a_d1, alerta_a_d2, alerta_a_s_p_a, alerta_p_c, alerta_t_c, alerta_p_l, alerta_t_l, alerta_z_l]
    print(f"[!] ALERTAS Y ESTADO DEL CENTRO:")
    for alerta in alertas:
        if alerta is None:
            pass
        else: 
            print(f"    [!] ALERTA: {alerta}")

def menu(datos):
    print("===============================")
    print("SISTEMA DE GESTIÓN ACADÉMICA - INSTITUTO DAW")
    print("===============================")
    mostrador_de_alertas(datos)
    print("===============================")
    print(
    "1. Alta de Alumno\n"
    "2. Alta de Profesor\n"
    "3. Alta de Conserje\n"
    "4. Alta de Personal de Limpieza\n"
    "5. Baja de Alumno\n"
    "6. Baja de Profesor\n"
    "7. Baja de Conserje\n"
    "8. Baja de Personal de Limpieza\n"
    "9. Guardar Cambios y Salir"
    )
    print("===============================")
def pedir_opcion(minimo, maximo):
    while True:
        numero = input(f"Seleccione una opcion ({minimo}-{maximo}): ")
        try:
            valor = int(numero)
        except ValueError:
            print("Eso no es un número entero.")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"Debe estar entre {minimo} y {maximo}.")

while True:
    menu(datos)
    opcion = pedir_opcion(1, 9)
    match opcion:
        case 1:
            alta_alumno(datos)
        case 2:
            alta_profesor(datos)
        case 3:
            alta_conserje(datos)
        case 4:
            alta_personal_limpieza(datos)
        case 5:
            baja_alumno(datos)
        case 6:
            baja_profesor(datos)
        case 7:
            baja_conserje(datos)
        case 8:
            baja_limpiador(datos)
        case 9:
            guardar_datos(datos)
            print("Saliendo")
            break