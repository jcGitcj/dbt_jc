#Fichero de despliegue para ejecutar según programación horaria
#Comprobar si estoy en el entorno, veo y puedo trabajar con dbt
import sys
import os
import shutil
import unicodedata
import subprocess
from pathlib import Path

#Seleccionamos el interprete: 
#Primero hacer con Shift + Mayus + P
#Escribir Python: Select Interpreter
#Enter interpreter path C:\Curso_dbt\dbt_cv\venv\Scripts\python.exe
#Pegar la ruta del Python sin las comillas + enter
print("Intérprete actual:",sys.executable)

try:
    import dbt
    print("dbt detectado correctamente en este entorno",dbt.__file__)
except ImportError:
    print("dbt no esta instalado en este interprete")

#Codigo para el despliegue
#1.1) Función para limpiar los nombres de los ficheros
def limpiar_nombre(nombre):
    # Quitar los acentos
    nombre = unicodedata.normalize('NFKD', nombre).encode('ASCII','ignore').decode()
    # Cambiar el espacio en blanco por guion bajo
    nombre = nombre.replace(" ","_")
    return nombre

#1.2) Ajustar las rutas de origen y destino
origen = r"C:\Datos Origen"
destino = r"C:\Curso_dbt\dbt_cv\dbt_cv\seeds"

#1.3) Comprobar si existe el Destino, y si no crearlo
os.makedirs(destino, exist_ok=True)

#1.4) ver o recorrer todos los archivos de la carpeta, bucle for
for fichero in os.listdir(origen):
    if fichero.lower().endswith(".csv"):
        #Llamar a la función que modifica el nombre
        nombre_modificado = limpiar_nombre(fichero).lower()
        #Copiar el fichero del external stage al internal stage
        shutil.copy(
            os.path.join(origen, fichero),
            os.path.join(destino, nombre_modificado)
        )

        print(fichero,"->",nombre_modificado)

print("Punto 1 - Terminado con éxito")

#2.1) Ajustar las carpetas de seeds + staging
ruta_seeds = r'C:\Curso_dbt\dbt_cv\dbt_cv\seeds'
ruta_staging = r'C:\Curso_dbt\dbt_cv\dbt_cv\models\staging'

#2.2) Vamos a recorrer los ficheros de la carpeta seeds
for fichero in os.listdir(ruta_seeds):
    #Filtrar que sea solo los csv
    if fichero.lower().endswith(".csv"):
        nombre_tabla = fichero.replace(".csv","")
        nombre_modelo = f"stg_{nombre_tabla}.sql"
        plantilla = f"""
            SELECT
                Nombre,
                Servicios,
                Genero,
                "Fecha Nacimiento",
                Localidad,
                "Fecha factura",
                {{{{ limpiar_importe('"Importe factura"') }}}} as Importe,
                {{{{ mes_letras_2('"Fecha factura"') }}}} as mes_factura,
                Satisfacción,
                IdComercial
            from {{{{ ref('{nombre_tabla}') }}}}
        """
        #2.3) Crear el fichero
        with open(os.path.join(ruta_staging,nombre_modelo),"w", encoding='utf-8') as f:
            f.write(plantilla)    
        #Visualizar si se ha creado
        print(f"Creado: {nombre_modelo}")

#3.0 Crear el modelo para el fichero de comerciales
nombre_modelo = f"stg_comerciales.sql"
plantilla = f"""
    Select
        IdComercial,
        Nombre as Comercial
    from {{{{ ref('comerciales') }}}}
"""

#3.1 Crear el fichero
with open(os.path.join(ruta_staging,nombre_modelo),"w", encoding='utf-8') as f:
            f.write(plantilla)

#3.2 Mensaje de exito
print("Modelo creado",nombre_modelo)   

#4.0 ajustar la ruta de la carpeta marts
ruta_marts = r'C:\Curso_dbt\dbt_cv\dbt_cv\models\marts'

#4.1 Si no esta la carpeta crearla
os.makedirs(ruta_marts, exist_ok=True)

#4.2 Crear una lista en blanco
selects = []

#4.3 Recorrer los archivos de la carpeta staging
for modelo in os.listdir(ruta_staging):
    if modelo.lower().endswith(".sql") and modelo.lower().startswith("stg_facturacion"):
        nombre_tabla = modelo.replace(".sql","")
        selects.append(f"   Select * from {{{{ ref('{nombre_tabla}') }}}}")

#4.4 Voy a hacer el union
union_all = "\n   union all\n".join(selects)

#4.5 Configurar el objeto .sql
sql = f"""
with union_facturas as (
{union_all}
)
Select
    c.Comercial,
    f.mes_factura,
    f.Servicios,
    f.Importe
from union_facturas f
left join {{{{ ref('stg_comerciales') }}}} c
on f.IdComercial = c.IdComercial
"""

#4.6 ruta modelo marts
ruta_modelo = os.path.join(ruta_marts,"mar_importe_servicios.sql")

#4.7 abrir + escribir
with open(ruta_modelo, "w", encoding='utf-8') as f:
    f.write(sql)

#4.8 Comprobar
print(f"Modelo creado {ruta_modelo}")

#5.0 Disparar el pipeline de dbt (dbt build = seed + run + test)
ruta_proyecto = Path(r"C:\Curso_dbt\dbt_cv\dbt_cv")
ruta_ambiente = Path(r"C:\Curso_dbt\dbt_cv")
ruta_exe_dbt = ruta_ambiente / "venv" / "Scripts" / "dbt.exe"

resultado = subprocess.run(
     [str(ruta_exe_dbt), "build", "--target","dev"],
     cwd= ruta_proyecto
)

if resultado==0:
     print("Pipeline realizado con éxito")