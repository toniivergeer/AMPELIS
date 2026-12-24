#
# PROTOTIPO PARA REDES MUY PEQUEÑAS. NO TENEMOS EN CUENTA LA RAM NI CACHÉ, SOLO RESULTADOS.
# PUEDE NO SER MUY EFICIENTE EN REDES MÁS GRANDES.
#


# Importamos las librerías necesarias.

# os nos permitirá leer las variables del sistema.
import os 
# sys la usamos para que Python pueda encontrar módulos que no están instalados globalmente; gracias a sys.path
import sys
# Path nos permite construir y resolver rutas de archivos (moderno).
from pathlib import Path

# Localizar la variable de entorno SUMO_HOME.
sumo_home = os.environ.get("SUMO_HOME")

if not sumo_home:
    raise EnvironmentError("No se ha encontrado SUMO_HOME")

# Añadimos a las rutas donde Python busca módulos la carpeta <SUMO_HOME>/tools.
# ES UN PASO PREVIO: Así, vamos a poder importar sumolib o traci (si usamos un paquete instalado vía pip).
sys.path.append(os.path.join(sumo_home, "tools"))

# Importar la biblioteca auxiliar de SUMO que nos permite leer, consultar y manipular rutas.
import sumolib

# Localizar el archivo de la red: obtenemos su ruta absoluta.
# parents[2]: significa subir dos jerarquías de directorios respecto la actual del script: parents[0] (dic padre).
project_root = Path(__file__).resolve().parents[2]

# unimos carpetas y osm.net.xml.gz (mediante el operador "/" de Path) 
network_file = (
    project_root
    / "2026-12-16-22-28-30"
    / "osm.net.xml.gz"
)

# 1. Convertimos el network_file creado a un String.
# 2. Leemos la red.
net = sumolib.net.readNet(str(network_file))

# Obtener los elementos de la red
nodes = net.getNodes()
edges = net.getEdges()

lanes = sum(
    len(edge.getLanes())
    for edge in edges
)

print("INFORMACIÓN DE LA RED AMPELIS")
print("-----------------------------")

print(f"Número de nodos: {len(nodes)}")
print(f"Número de edges: {len(edges)}")
print(f"Número de lanes: {lanes}")

print("\nEJEMPLO DE EDGES")
print("----------------")

for edge in edges[:5]:
    print(f"\nID (de SUMO): {edge.getID()}")
    print(f"Origen (nodo que inicia el tramo): {edge.getFromNode().getID()}")
    print(f"Destino (nodo que acaba el tramo): {edge.getToNode().getID()}")
    print(f"Longitud: {edge.getLength():.2f} metros")
    print(f"Número de carriles: {len(edge.getLanes())}")
    print(f"Velocidad máxima del tramo: {edge.getSpeed():.2f} m/s")

# ESTADÍSTICAS GENERALES DE LA RED

lengths = [edge.getLength() for edge in edges]
speeds = [edge.getSpeed() for edge in edges]

print("\nESTADÍSTICAS DE LA RED")
print("----------------------")

print(f"Longitud media: {sum(lengths) / len(lengths):.2f} m")
print(f"Longitud mínima: {min(lengths):.2f} m")
print(f"Longitud máxima: {max(lengths):.2f} m")

print(f"Velocidad máxima media: {sum(speeds) / len(speeds):.2f} m/s")

short_edges = sum(1 for edge in edges if edge.getLength() < 5)

print(f"Edges menores de 5 metros: {short_edges}")

print("\nDISTRIBUCIÓN DE CARRILES")
print("-----------------------")

for number in sorted(set(len(edge.getLanes()) for edge in edges)):
    count = sum(1 for edge in edges if len(edge.getLanes()) == number)
    print(f"{number} carril(es): {count} edges")

# ANALIZAR LOS EDGES MÁS CORTOS

shortest_edges = sorted( # Nos permite ordenar una colección de elementos.
    edges,
    key=lambda edge: edge.getLength() # Los ordenaremos por longitud.
)[:10] # Solo queremos los 10 primeros resultados.

print("\n10 EDGES MÁS CORTOS")
print("-------------------")

for edge in shortest_edges:
    print(f"\nID: {edge.getID()}")
    print(f"Longitud: {edge.getLength():.2f} m") 
    print(f"Origen: {edge.getFromNode().getID()}")
    print(f"Destino: {edge.getToNode().getID()}")

# INFORMACIÓN GEOMÉTRICA DE UN EDGE

edge_id = "1119212212#2"
edge = net.getEdge(edge_id)

print("\nGEOMETRÍA DEL EDGE")
print("------------------")

print(f"ID: {edge.getID()}")
print(f"Longitud: {edge.getLength()} m")
print(f"Coordenadas: {edge.getShape()}")


# INFORMACIÓN GEOGRÁFICA DEL EDGE

edge_id = "1119212212#2"
edge = net.getEdge(edge_id)

print("\nINFORMACIÓN GEOGRÁFICA")
print("----------------------")

print(f"ID: {edge.getID()}")
print(f"Coordenadas: {edge.getShape()}")

print(f"Nodo origen: {edge.getFromNode().getID()}")
print(f"Nodo destino: {edge.getToNode().getID()}")
print(f"Nombre de la vía: {edge.getName()}")
print(f"Tipo de vía: {edge.getType()}")

# DISTRIBUCIÓN DE TIPOS DE VÍA

from collections import Counter

road_types = Counter(
    edge.getType()
    for edge in edges
)

print("\nDISTRIBUCIÓN DE TIPOS DE VÍA")
print("----------------------------")

for road_type, count in road_types.most_common():
    print(f"{road_type}: {count}")