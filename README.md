# PROYECTO: CLIENTES

# TECNOLOGIA: FastAPI

# AUTOR: Instructor jhonny guerrero

# DESCRIPCION: Sistema de Gestión de Facturación y Transacciones (API de A prendizaje)

# CONTEXTO:

El proyecto simula el núcleo financiero de una plataforma comercial, Trabajaremos con tres entidades pincipales, simulando al inicio una relacion como BD:
1. **Clientes** (id, nombre, email, descripcion)
2. **Facturas** (id, fecha, vr_total, cliente)
3. **Transacciones** (id, catidad, vr_unitario, id_factura)

---
## Inicio del proyecto clientes

Para mantener el enfoque en los fundamentos de FastAPI, el proyecto inicia de la forma mas simple posible:

1. **Sin estructura de carpetas complejas** (Todo el codigo vive temporalmente en un archivo principal).
2. **Sin rourters (APIsRouters)** (Todos los enpoints se registran directamente en la aplicacion central).
3. **Sin Base de Datos** (Los datos se gestionan en memoria utilizando listas y diccionarios de python).
   
### Prerequisitos

1. Python 3.12 o superior (esa version en mi equipo)
2. Git (recomendado) - GitHub
3. Gestion de entornos virtuales ('venv')
4. Instalar FastAPI [standard]
   **nota:** Utilizaremos el gestor de dependencias por defecto PIP, pero pueden hacer uso del gestor UV


## Instalacion y Configuracion
 Sigue estos pasos para poner en marcha tu entorno de desarrollo local:
1. Crear una carpeta del proyecto y abrir con visual studio code
2. En la console de VsCode digitar los siguientes comandos:
    1. Crear entorno virtual:
   **Windows**  python -m venv .mi_venv
   **macOS/Linux** python3 -m venv .mi_venv

   2. Activar el entorno , en console o terminal:
    **Windows**  .mi_venv\Scripts\activate
   **macOS/Linux** source .mi_venv\bin\activate

   3. Instalador , ejecutando los comandos en la console:
   Pip install "fastapi[standard]"
   pip list -> ver listado de las instalaciones.

   4. Crear el archivo main.py
   Escribir codigo propio de una API

   5. Ejecutar, (modo desarrollo- recomendado):
      1. **MODO PRODUCCION** uvicorn main:app --reload
      2. **MODO DESARROLLO** fastapi dev main.py
   
   6. Ejecutando el comando de desarrollo, en la consola podemos ver diferentes lineas, como por ejemplo estas que nos interesan para ver la documentacion interactiva (Swaggeer Interfaz Grafica) asi:
    SERVER http://127.0.0.1:8000
    SERVER http://127.0.0.1:8000/docs

    7. Detener el servidor Uvicorn , digitando  en la consola el siguiente comando:
   Ctrl+ C

# 2 VIDEO ==================================
Como trabajaremos git, deben instalar git, yo creare mi repositorio de forma local, pra mi computador, mas adelante lo vinculo con mi repositorio remoto de github para que todos tengan acceso.

NOTA de ayuda: Comprobar versiones instaladas de python, y git para aprender comandos, comprobar pip y uv 
1. Iniciarlizar el repositorio con el comando :git init
2. Crear un archivo 'gitgnore', y añadir lo pertinente 
3. Crear el archivo 'requeriments.txt'
   **NOTA** SI utilizaron el gestor uv  SE CREA archivo 'pyproject.toml', que hace lo mismo que requeriments.txt 
4. Ahora realiza el primer commit , para ir guardando las versiones de mi proyecto clientes.

# 3 VIDEO   ================================
