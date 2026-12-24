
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

El objetivo principal es el análisis y evaluación de la red urbana de la ciudad de Granada mediante la simulación de tráfico, algoritmos de análisis y machine learning: con el fin de detectar problemas de circulación y, posteriormente, estudiar posibles soluciones.

Nos centraremos principalmente, gracias al simulador, en la Eficiencia Operativa: cómo funciona realmente bajo una determinada demanda de tráfico.

El proyecto se definirá en 6 módulos independientes y ordenados que segmentarán el trabajo:

Stage 1. CONSTRUCCIÓN DE LA NETWORK: 

        Este módulo se encargará de obtener y preparar la representación digital de la red de carreteras y calles de Granada.

        Para ello, se utilizará OpenStreetMap (OSM) como fuente de información geográfica y SUMO como herramienta para transformar esos datos en una red viaria que pueda utilizarse en simulaciones.

        La red estará formada por diferentes elementos:
        - Nodos (Nodes): representan intersecciones, extremos de carreteras y otros puntos de conexión.
        - Aristas (Edges): representan los tramos de carretera que conectan los nodos.
        - Carriles (Lanes): representan los carriles disponibles en cada tramo.
        - Intersecciones (Junctions): representan los puntos donde se conectan diferentes vías.
        - Conexiones (Connections): definen los movimientos permitidos entre carriles y tramos.
        Además, será necesario establecer una relación entre los elementos internos de SUMO y las calles reales de Granada. Esto permitirá que el sistema no trabaje únicamente con tramos individuales, sino que también pueda analizar calles completas y zonas de la ciudad.

        Resultado del módulo: una representación digital de la red viaria de Granada preparada para ser utilizada por el motor de simulación.

Stage 2. GENERACIÓN DE ESCENARIO: 

        Una vez construida la red viaria, será necesario definir las condiciones de tráfico que se quieren simular.

        Este módulo se encargará de generar los diferentes escenarios que posteriormente serán ejecutados por SUMO.

        Para ello, se deberán establecer los siguientes parámetros:
        - Demanda de tráfico: cantidad de vehículos que circulan por la red.
        - Origen y destino: puntos entre los que se desplazan los vehículos.
        - Rutas: caminos que seguirán los vehículos para llegar a sus destinos.
        - Horario de salida: momento en el que cada vehículo comienza su recorrido.
        - Tipos de vehículos: coches, motocicletas, autobuses, camiones, etc.
        - Comportamiento de los vehículos: parámetros que determinan aspectos como la velocidad, aceleración o distancia de seguridad.
        Se podrán generar diferentes escenarios para representar distintas situaciones de tráfico:
        - Tráfico bajo.
        - Tráfico medio.
        - Horas punta.
        - Situaciones de congestión elevada.
        Inicialmente, se utilizarán escenarios sintéticos, es decir, situaciones de tráfico generadas artificialmente. En el futuro, se podrán incorporar datos reales para conseguir simulaciones más representativas de la movilidad de Granada.

        También será importante garantizar la reproducibilidad de los experimentos. Para ello, se almacenarán los parámetros utilizados en cada escenario, incluyendo la demanda, la duración de la simulación y las semillas aleatorias.

        Resultado del módulo: un escenario de tráfico completo y reproducible, preparado para ejecutarse sobre la red viaria.

Stage 3. MOTOR DE SIMULACIÓN: 

        Este módulo será el encargado de ejecutar las simulaciones de tráfico utilizando SUMO (Simulation of Urban MObility).

        SUMO permite simular el movimiento de vehículos dentro de una red viaria, teniendo en cuenta diferentes factores como:
        - Velocidad y aceleración de los vehículos.
        - Distancia de seguridad entre vehículos.
        - Cambios de carril.
        - Interacciones entre vehículos.
        - Funcionamiento de los semáforos.
        - Congestiones y formación de colas.
        Para controlar las simulaciones desde Python se utilizará TraCI (Traffic Control Interface), una interfaz que permite establecer una comunicación entre Python y SUMO.

        Gracias a TraCI, AMPELIS podrá consultar información durante la ejecución de la simulación, como la posición, velocidad o estado de los vehículos. También permitirá modificar determinados elementos, como las rutas de los vehículos o la configuración de los semáforos.

        El motor de simulación no será el encargado de determinar si una carretera es eficiente o ineficiente. Su función será reproducir el comportamiento del tráfico y proporcionar los datos necesarios para realizar posteriormente ese análisis.

        Resultado del módulo: una simulación ejecutada y una recopilación de datos sobre el comportamiento del tráfico.

Stage 4. DATA ANALYSIS:

        Una vez finalizada la simulación, será necesario procesar la información obtenida para extraer indicadores que permitan evaluar el funcionamiento de la red viaria.

        Este módulo se encargará de recopilar, organizar y analizar los datos generados por SUMO y TraCI.

        Entre los principales indicadores que se estudiarán se encuentran:
        - Velocidad media: velocidad promedio de los vehículos en un tramo.
        - Tiempo de viaje: tiempo que necesitan los vehículos para recorrer un determinado tramo o calle.
        - Tiempo de espera: tiempo durante el cual los vehículos permanecen detenidos o esperando.
        - Longitud de las colas: cantidad de vehículos acumulados en determinadas zonas.
        - Densidad de tráfico: número de vehículos presentes por unidad de longitud.
        - Flujo de tráfico: cantidad de vehículos que atraviesan un determinado punto durante un intervalo de tiempo.
        - Ocupación: proporción del espacio de la vía ocupado por los vehículos.
        Los datos deberán organizarse de manera que puedan analizarse a diferentes niveles:
        1. Tramos: análisis individual de cada segmento de carretera.
        2. Calles: agrupación de varios tramos que pertenecen a una misma calle.
        3. Zonas: análisis conjunto de diferentes calles dentro de una determinada área de Granada.
        También será necesario realizar tareas de limpieza y validación de los datos, evitando que valores ausentes, simulaciones incompletas o situaciones especiales distorsionen los resultados.

        Inicialmente, los datos se almacenarán en archivos CSV, aunque en fases posteriores se podrá estudiar la incorporación de una base de datos.

        Resultado del módulo: un conjunto de datos estructurado y procesado que servirá como entrada para los algoritmos de evaluación.

Stage 5. ÍNDICE DE EFICIENCIA Y ANÁLISIS DE IA:

        Este módulo constituye una de las partes centrales de AMPELIS. Su objetivo será transformar los indicadores obtenidos en la fase anterior en información útil para determinar el funcionamiento de la red viaria.

        Se dividirá en dos líneas de análisis complementarias.

        Se desarrollará un índice matemático denominado AMPELIS Efficiency Index (AEI), cuyo objetivo será asignar una puntuación de eficiencia a cada tramo de carretera.

        El índice tendrá una escala de 0 a 100, donde las puntuaciones más elevadas representarán un funcionamiento más eficiente.

        Para calcularlo se combinarán diferentes indicadores, previamente normalizados para que puedan compararse entre sí.

        Posteriormente, se desarrollarán métodos para obtener índices de eficiencia de calles completas y zonas, teniendo en cuenta factores como la longitud de los tramos y el volumen de tráfico.

        Es importante que el índice tenga en cuenta las características de cada vía y las condiciones del escenario simulado. Por ejemplo, una carretera con poco tráfico no debe considerarse automáticamente eficiente por el simple hecho de presentar velocidades elevadas.

        Además del índice matemático, AMPELIS incorporará técnicas de inteligencia artificial para detectar patrones y relaciones que no siempre resultan evidentes mediante un análisis tradicional

        Entre las posibles aplicaciones se encuentran:
        - Clustering: agrupar tramos de carretera que presentan comportamientos similares.
        - Detección de anomalías: identificar tramos cuyo comportamiento se aleja considerablemente del habitual.
        - Predicción: estimar variables como los tiempos de viaje o los niveles de congestión.
        - Análisis de variables: estudiar qué factores están más relacionados con el comportamiento del tráfico.
        Se podrán estudiar algoritmos como K-Means, Random Forest o XGBoost, dependiendo del problema que se quiera resolver y de la cantidad de datos disponibles.

        La incorporación de estos algoritmos será progresiva, comenzando por técnicas sencillas y avanzando hacia modelos más complejos cuando se disponga de suficientes datos fiables.

        Resultado del módulo: una puntuación de eficiencia para cada tramo, junto con su clasificación correspondiente e información adicional sobre patrones de tráfico, anomalías y posibles predicciones que complemente la evaluación matemática.

Stage 6. OPTIMIZACIÓN Y VISUALIZACIÓN: 

        La última etapa tendrá como objetivo utilizar los resultados obtenidos para proponer y evaluar posibles mejoras en la red viaria.

        Una vez identificados los tramos y calles con peor comportamiento, se podrán estudiar diferentes alternativas para mejorar su funcionamiento.

        Entre las posibles medidas se encuentran:
        - Modificación de los tiempos de los semáforos.
        - Coordinación de semáforos para favorecer la circulación.
        - Redistribución de determinados flujos de tráfico.
        - Modificación de rutas.
        - Cambios en la organización de determinadas intersecciones.
        - Evaluación de diferentes escenarios de demanda.
        Cada alternativa se implementará en una nueva simulación y sus resultados se compararán con los obtenidos en el escenario inicial.

        De esta manera, se podrá estudiar si una determinada modificación consigue reducir los tiempos de espera, disminuir las colas o mejorar el índice de eficiencia AEI.

        Por otra parte, este módulo también se encargará de presentar los resultados de forma visual e intuitiva.

        Se pretende desarrollar una interfaz que permita:
        - Visualizar un mapa de Granada con los tramos clasificados según su eficiencia.
        - Identificar las calles y zonas con mayores problemas.
        - Consultar los indicadores de tráfico de cada tramo.
        - Comparar diferentes escenarios de simulación.
        - Analizar la evolución del tráfico a lo largo del tiempo.
        - Visualizar los resultados antes y después de aplicar una medida de optimización.
        La representación geográfica será especialmente importante, ya que permitirá localizar rápidamente los problemas detectados y comprender cómo afectan a las zonas próximas.

        Resultado del módulo: propuestas de mejora evaluadas mediante simulación y una representación visual de los resultados obtenidos.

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
(III) TÍTULO: 24/12/2026
-----------------------

Empezamos con el Stage 1: Construcción de la Network.

Para esto entendemos las representaciones de SUMO:
    1. Nodos: puntos que conectan tramos de carreteras (intersecciones, extremos de vías...)
    2. Aristas (edges): tramos de carreteras que conectan dos nodos.
    3. Carriles (lanes): por donde circulan los vehículos. Cada arista puede tener uno o varios carriles.

Dentro del archivo /src/inspect_network.py preparamos el código. Este código está pensado para comprobar si podemos, a partir de un escenario de SUMO (osm.net.xml.gz), extraer sus variables y convertirlas a texto interpretable, utilizando la biblioteca sumolib. Empezamos sacando las estadísticas de una red de prueba que generamos previamente:
        
        INFORMACIÓN DE LA RED AMPELIS
        -----------------------------
        Número de nodos: 2416
        Número de edges: 4377
        Número de lanes: 4709

Hemos aprendido que un edge no tiene por qué representar una calle completa. Una misma calle puede estar dividida en varios edges: 1.798 de los 4.377 edges tienen menos de 5 metros (41.1%). Estos segmentos son poco representativos y nos pueden alterar las conclusiones finales.

Hemos ido ampliando el programa a las necesidades que iban surgiendo.

Necesitábamos consultar las características individuales de los edges para ver cómo estaban organizadas por SUMO. Hemos apreciado identificadores negativos o nodos cluster (agrupaciones generadas durante el procesamiento de red).

        EJEMPLO DE EDGES
        ----------------

        ID (de SUMO): -10101241#3
        Origen (nodo que inicia el tramo): 6004518976
        Destino (nodo que acaba el tramo): cluster_310159683_6004518951_6004518952_7736760592
        Longitud: 92.81 metros
        Número de carriles: 1
        Velocidad máxima del tramo: 8.33 m/s

Hemos incorporado nuevos cálculos para conocer mejor las características físicas de nuestra red.

        ESTADÍSTICAS DE LA RED
        ----------------------
        Longitud media: 30.89 m
        Longitud mínima: 0.10 m
        Longitud máxima: 2719.18 m
        Velocidad máxima media: 6.11 m/s
        Edges menores de 5 metros: 1798

        DISTRIBUCIÓN DE CARRILES
        -----------------------
        1 carril(es): 4086 edges
        2 carril(es): 254 edges
        3 carril(es): 34 edges
        4 carril(es): 2 edges
        5 carril(es): 1 edges

Hemos ordenado ( sorted() ) los edges más cortos por longitud (los 10 / 100 más cortos). Seleccionamos uno de ellos para estudiarlo:
        ID: 1119212212#2.
        Longitud: 0,10 metros.
        Nodo de origen: 12578465002.
        Nodo de destino: 12578465003.

Mediante edge.getShape() hemos obtenido sus coordenadas geométricas:

        [(619.76, 1338.63), (619.86, 1338.63)]

Hemos localizado mediante la gui de SUMO el segmento, gracias a la herramienta de selección (Localizar -> Aristas).
Finalmente, consultamos sus metadatos (nombre y tipo de vía [highway.footway]).

        highway.footway indica que es una vía de peatones. Pendiente de analizar: ¿Estamos analizando posibles vías sólo de peatones?

Instrucciones siguiente sesión: obtener una distribución de los edges según su tipo de vía (getType()), utilizando Counter para conocer cuántos tramos corresponden a cada categoría, para comenzar a clasificar la red y estudiar qué tipos de vías serán relevantes para AMPELIS.


-----------------------
(IV) TÍTULO: --/--/----
-----------------------