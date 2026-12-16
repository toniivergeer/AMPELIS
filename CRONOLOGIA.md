
----------------------------------------------
CRONOLOGIA DE PROYECTO:
----------------------------------------------

Este archivo está pensado para mantener una cronología del proyecto. El objetivo está en mantener un orden claro sobre qué se ha desarrollado cada día y aprender correctamente los conceptos y pasos llevados a cabo.

Además, este archivo permite ver el crecimiento del proyecto, las funciones que aprendo y informar rápidamente sobre el estado del proyecto detalladamente.

-----------------------
(I) CONFIGURACIÓN DE PROYECTO INICIAL: 16/12/2026
-----------------------

Primer día.

Se ha creado, gracias a un LLM (ChatGPT Go), todas las carpetas y configuración necesaria para desarrollar este proyecto de manera adecuada. Debido a la inexperiencia actual sobre las herramientas, se aprovechará el uso y consejo de Inteligencia Artificial para aprender finalmente a desarrollar el proyecto de manera autónoma.

Se ha preparado el entorno de desarrollo del simulador de tráfico. Hemos instalado varias herramientas:

    - Python: lenguaje de programación principal. Controla las simulaciones, genera el tráfico, analiza los datos y genera los algoritmos.

    - SUMO: motor de simulación. Representa las carreteras, vehículos, semáforos, tráfico...

Hemos creado un entorno virtual de Python independiente dentro del proyecto (python -m venv .venv).

Para la comunicación entre SUMO y Python, usamos la herramienta TraCI (interfaz de comunicación). Así, Python podrá consultar y ordenar al motor que realice ciertos cambios.
Todo está correctamente instalado.

Hemos comprobado SUMO_HOME (variable de entorno del sistema), para que el programa peuda localizar las herramientas y bibliotecas disponibles sin tener que escribir rutas completas todo el tiempo.

Además, hemos organizado el proyecto en diferentes directorios según las partes del proyecto.
    - data/: datos geográficos y redes de carreteras.
    - scenarios/: configuraciones de los escenarios de tráfico.
    - results/: resultados de las simulaciones.
    - src/: nuestro código fuente.
    - tests/: pruebas para comprobar que el código funciona.
    - docs/: documentación.

Actualmente estoy utilizando OSM Web Wizard (OpenStreetMap): una base de datos geográfica que contiene información sobre la vía urbana. 

Gracias al comando python "$env:SUMO_HOME\tools\osmWebWizard.py" hemos iniciado OSM Web Wizard; que ha creado la carpeta dentro del proyecto AMPELIS (2026-12-16-22-28-30), y varios archivos, destacando: 
    - osm.sumocfg: Configuración principal para abrir el escenario.
    - osm.net.xml.gz: Red de carreteras: calles, conexiones e intersecciones.
    - osm_bbox.osm.xml.gz: Datos originales descargados de OpenStreetMap.

Con esta, hemos generado una red de tráfico compatible con SUMO, creando una primera representación de una parte de la ciudad de Granada.

Fin del trabajo por hoy. El próximo día, si quiero volver a abrir el mapa ya creado y trabajar sobre él, debo:
1. Iniciar el entorno virtual:
    .\.venv\Scripts\Activate.ps1
2. Abrir el escenario guardado:
    sumo-gui "2026-12-16-22-28-30\osm.sumocfg"
    
En la próxima sesión se comprobará la simulación, entenderemos los archivos generados y trabajaremos con Python. El progreso también está guardado en una conversación con una Inteligencia Artifical.

-----------------------
(II) TÍTULO: --/--/----
-----------------------


-----------------------
(III) TÍTULO: --/--/----
-----------------------


-----------------------
(IV) TÍTULO: --/--/----
-----------------------