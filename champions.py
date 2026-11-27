import numpy as np
import matplotlib.pyplot as plt



equipos = np.loadtxt( #guardo el nombre de los equipos en la variable que cree llamada equipos y alli guarda los datos 
    "equiposChampions.csv", # nombre del archivo donde esta guardad
    delimiter=",", #por q estan delimitados?
    skiprows=1, # la fila que se va a saltar
    usecols=0, #que columnas leer
    dtype=str, #tipo de dato que se va a leer
    encoding="utf-8" #lectura correcta de todas las palabras 
)

datos_numericos = np.loadtxt( # las columanas se reenumeran 2 pasa a ser el 0 
    "equiposChampions.csv",
    delimiter=",",
    skiprows=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int
)

ganados = datos_numericos[:, 0] # de la matriz se extrae en filas todas, y en columnas la 0
empatados = datos_numericos[:, 1] # se extraen todas las filas y la segunda columna, la de los empatados 
perdidos = datos_numericos[:, 2]

puntos = (ganados * 3) + (empatados * 1) + (perdidos * 0)  #se suman las cuentas automaticamanete para cada equipo

goles_favor = datos_numericos[:, 3]
goles_contra = datos_numericos[:, 4]

diferencia_goles = goles_favor - goles_contra

tabla_final = np.column_stack((equipos, puntos, diferencia_goles))

np.savetxt(
    "tabla_posiciones.csv",
    tabla_final,
    delimiter=",",
    fmt="%s",
    header="equipo,puntos,diferencia_goles",
    comments="",
    encoding="utf-8"
)
plt.figure(figsize=(12, 6))
plt.bar(equipos, puntos, color="palevioletred")

plt.title("Puntos obtenidos por equipo en la Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.savefig("grafica_puntos.png")
plt.show()


