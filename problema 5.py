# ===========================================================
#                        ENTRADA
# ============================================================

mt = []                                                       # matriz
dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]  # lista de dias
umb = 40                                                      # umbral

print("=== REGISTRO DE HORAS SEMANALES ===\n")

for i in range(4):                                         # recorre las 4 personas
    print(f"--- Persona {i + 1} ---")
    nom = input("  Ingrese el nombre: ")                   # ingresa el nombre

    hrs = [nom]                                            #  horas 
    for d in dias:                                         
        while True:                                        # repite hasta que el dato sea valido
            ent = input(f"  Horas trabajadas el {d}: ")    # entrada del usuario
            if ent.isdigit():                              # valida que sea numero entero
                hrs.append(int(ent))                       # agrega hora valida a la fila
                break
            else:
                print("  Dato invalido, por favor ingrese un valor numerico.")

    mt.append(hrs)                                         # agrega fila completa a la matriz
    print()

# ============================================================
#                        PROCESO
# ============================================================

def calcular_jornada(rec, umb):                            
    nom = rec[0]                                           # nombre
    th = sum(rec[1:])                                      # total horas 

    if th > umb:                                           # clasificacion segun umbral
        clas = "Sobretiempo"                               # clasificacion
    else:
        clas = "Horario Estandar"

    return nom, th, clas

# ============================================================
#                        SALIDA
# ============================================================

print("=== RESULTADOS SEMANALES ===\n")
for rec in mt:                                             
    nom, th, clas = calcular_jornada(rec, umb)
    print(f"  Persona: {nom} | Total horas: {th} | Jornada: {clas}")