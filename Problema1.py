# Estudiante: Victoria Estefanía González Reyes
# Grupo: 213022_529
# Actividad: Fase 5
# Ejercicio: Problema 1 - Clasificación del nivel de compromiso de sesiones de clientes


sesiones = [
     [101, 200, 12],
     [102, 40,10],
     [103, 120, 5],
     [104, 80, 8],
     [105, 60, 6]
]

def clasificar_sesion(duración,clics):
    if duración > 180 and clics > 8:
        return "Alto"
    elif duración < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"
    
for sesión in sesiones:
    Id = sesión [0]
    duración = sesión [1]
    clics = sesión [2]  
    
   
    print ("Informe de compromiso de los clientes")
    print ("------------------------------------")
    print ("ID del cliente:", Id, "Duración en la sesión:", duración, "Clics:", clics)
    Nivel_de_compromiso = clasificar_sesion(duración,clics)
    print ("ID:", Id, "Nivel de compromiso:",Nivel_de_compromiso)
    