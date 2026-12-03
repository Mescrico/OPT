import pandas as pd
import pprint as pprint
from datetime import date
excel = pd.ExcelFile("PR01 Datos.xlsx")
nombres_hojas = excel.sheet_names


def cargar_datos():
    datos = {}
    for hoja in nombres_hojas:
        df = pd.read_excel(excel, sheet_name=hoja, index_col=None)
        df = df.fillna("")

        datos[hoja] = df.to_dict(orient="records")
        pprint.pprint(datos)
    return datos
datos = cargar_datos()
pprint(datos)
def guardar_datos():
    print("por hacer")

def validar_email_corporativo(email_corporativo: str):
    return email_corporativo.strip().endswith('@g.educaand.es')

def alta_alumno(datos):
    ids_alumnos = []
    for alumno in datos["Alumnos"]:
        ids_alumnos.append(alumno.get("id_persona", "").strip().upper())
        
    id = str(input("Pon el id del alumno nuevo:")).strip().upper()
    if id in ids_alumnos:
        print("Ese ID ya existe pon otro")
        return
    nombre = str(input("Pon el nombre del alumno nuevo: ")).strip().title()
    apellidos = str(input("Pon los apellidos del alumno nuevo: ")).strip().title()
    telefono = int(input("Pon el numero de telefono del alumno nuevo: "))
    email_corporativo = str(input("Pon el correo corporativo (@g.educaand.es): ")).strip()
    email_personal = str(input("Pon el correo personal: ")).strip().lower()
    grupo_actual = str(input("Pon el grupo (DAW1 / DAW2): ")).strip().upper()
    fecha_ingreso = str(date.today())
    curso_academico = '2026-2027'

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

def alerta_alumnos_daw1(datos):
    alumnos_daw1 = []
    for alumno in datos["Alumnos"]:
        if alumno.get("grupo_actual").strip().lower() == "daw1":
            alumnos_daw1.append(alumno)
    if len(alumnos_daw1) < 10:
        return f"Faltan alumnos en DAW1 (Actual: {len(alumnos_daw1)} / Mínimo: 10)"
    if len(alumnos_daw1) > 20:
        return f"Sobran alumnos en DAW1 (Actual: {len(alumnos_daw1)} / Máximo: 10)"
def alerta_alumnos_daw2(datos):
    alumnos_daw2 = []
    for alumno in datos["Alumnos"]:
        if alumno.get("grupo_actual").strip().lower() == "daw2":
            alumnos_daw2.append(alumno)
    if len(alumnos_daw2) < 10:
        return f"Faltan alumnos en DAW2 (Actual: {len(alumnos_daw2)} / Mínimo: 10)"
    if len(alumnos_daw2) > 20:
        return f"Sobran alumnos en DAW2 (Actual: {len(alumnos_daw2)} / Máximo: 10)"

# SIN TERMINAR
def alerta_asignatura_profesor_asignado(datos):
    id_profesor = set()
    id_asignatura = set()
    profesor_asignado = set()
    sin_profesor_asignado = set()
    for profesor in datos["Profesores"]:
        id_profesor.add(profesor.get("id_persona").strip().lower())
    for asignatura in datos["Asignaturas"]:
        profe_asignado = asignatura.get("id_profesor_asignado").strip().lower()
        id_asignatura.add(asignatura.get("id_asignatura").strip().lower())

        if profe_asignado not in id_profesor:
            sin_profesor_asignado.add(id_asignatura)
        else:
            profesor_asignado.add((profe_asignado))
    
def alerta_personal_consejeria(datos):
    if datos["Conserjeria"] > 4:
        return "Sobra personal de consejeria"
    if datos["Conserjeria"] < 4:
        return "Falta personal de consejeria"
def alerta_turno_consejeria(datos):
    mañana = 0
    tarde = 0
    for conserjes in datos["Conserjeria"]:
        if conserjes.get("turno").strip().lower() == "mañana":
            mañana += 1
        if conserjes.get("turno").strip().lower() == "tarde":
            tarde += 1
    if mañana != 2 or tarde != 2:
        return "El personal de consejeria tiene que ser 2 de mañana y 2 de tarde"
def alerta_personal_limpieza(datos):
    if datos["Limpieza"] < 6:
        return "Falta personal de limpieza"
def alerta_turnos_limpieza(datos):
    mañana = 0
    tarde = 0
    for limpiador in datos["Limpieza"]:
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
    alerta_p_c = alerta_personal_consejeria(datos)
    alerta_t_c = alerta_turno_consejeria(datos)
    alerta_p_l = alerta_personal_limpieza(datos)
    alerta_t_l = alerta_turnos_limpieza(datos)
    alerta_z_l = alerta_zonas_limpieza(datos)
    alertas = [alerta_a_d1, alerta_a_d2, alerta_p_c, alerta_t_c, alerta_p_l, alerta_t_l, alerta_z_l]
    print(f"[!] ALERTAS Y ESTADO DEL CENTRO:")
    for alerta in alertas:
        if alerta is None:
            pass
        else: 
            print(f"[!] ALERTA: {alerta}")
