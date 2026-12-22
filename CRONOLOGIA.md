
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
(II) TÍTULO: 22/12/2026
-----------------------

Segundo día.

Antes de empezar, hemos redefinido los objetivos y los módulos de este proyecto:

El objetivo principal es el análisis y evaluación de la red urbana de la ciudad de Granada mediante la simulación de tráfico, algoritmos de análisis e inteligencia artificial: con el fin de detectar problemas de circulación y, posteriormente, estudiar posibles soluciones.

Distinguimos dos tipos de eficiencia a tener en cuenta:

- Eficiencia intrínseca: cómo funciona la infraestructura en relación con su capacidad y características.
- Eficiencia operativa: cómo funciona realmente bajo una determinada demanda de tráfico.

Vamos a trabajar principalmente, gracias al simulador, sobre la eficiencia operativa.

Se divide el proyecto en seis módulos independientes:

1. CONSTRUCCIÓN DE LA NETWORK: Construcción de la red viaria. Obtener y preparar la red de calles e intersecciones.

2. GENERACIÓN DE ESCENARIO: Generación de escenarios de circulación. Definir cuántos vehículos circulan, de dónde vienen y adónde van.

3. MOTOR DE SIMULACIÓN: Ejecución de la simulación. Ejecutar el tráfico y permitir que Python interactúe con SUMO.

4. DATA ANALYSIS: Recopilación y procesamiento de métricas. Extraer y organizar las métricas de cada tramo.

5A. ÍNDICE DE EFICIENCIA: Índice matemático y clasificación de las diferentes zonas.

5B. ANÁLISIS DE IA: Detección de patrones y anomalías.

6. OPTIMIZACIÓN Y VISUALIZACIÓN: Valoración final, visualización y comparaciones. Presentación de resultados.

---

Decidimos también los indicadores, ya que una carretera tiene congestiones diferentes dependiendo del momento. Entonces, para cada tramo 't' definimos los siguientes datos:

    VARIABLE            DESCRIPCIÓN              NOTACIÓN
    V                   Velocidad media          (km/h)
    T                   Tiempo de recorrido      (sg)
    W                   Tiempo de espera         (sg)
    Q                   Longitud media de cola   (vehículos)
    D                   Densidad                 (vehículos/km)
    F                   Flujo                    (vehículos/hora)

Los datos serán obtenidos mediante TraCI y sus mecanismos que nos permiten recopilar estadísticas de la simulación de SUMO. Es importante diferenciar el flujo de la densidad: tener muchos vehículos no implica mal flujo de éste.

A cada indicador le construiremos una combinación ponderada. Definimos la variable AEI como el Índice de Eficiencia de Ampelis, con una escala de 0 a 100:
    0 - 24 MUY deficiente.
    25 - 44 Deficiente.
    45 - 64 Mejorable.
    64 - 79 Eficiente.
    80 - 100 MUY eficiente.

AEI_i = \sum_{j=1}^{n} w_j S_{ij}

Cada tramo i será analizado por el índice mediante el cociente de la puntuación normalizada del indicador j en el tramo i (S) y el peso asignado al indicador (w) 
    Notas:  - La suma de los pesos será 1.
            - El peso de los indicadores aún no está definido.

Posteriormente, el índice AEI evaluará la eficiencia. Machine Learning nos ayudará a descubrir patrones y explicar comportamientos.

Se propone, mediante IA, experimentar con algoritmos como:
- K-Means: agrupación de tramos según sus características.
- Random Forest: predicción y análisis de importancia de variables.
- XGBoost: predicción de indicadores de tráfico.
- Redes neuronales: modelos más complejos cuando dispongamos de suficientes datos.


-----------------------
(III) TÍTULO: --/--/----
-----------------------


-----------------------
(IV) TÍTULO: --/--/----
-----------------------