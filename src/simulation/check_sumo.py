
import os
import sys

print("================================")
print("       AMPELIS - SYSTEM CHECK")
print("================================")

print(f"Python version: {sys.version}")
print(f"Python executable: {sys.executable}")

sumo_home = os.environ.get("SUMO_HOME")

if sumo_home:
    print(f"SUMO_HOME: {sumo_home}")
else:
    print("ERROR: SUMO_HOME no está configurado.")

try:
    import traci
    print("TraCI: OK")
except ImportError as e:
    print(f"TraCI: ERROR - {e}")

print("================================")
