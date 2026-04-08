"""
Test conexiune la CoppeliaSim
"""
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

print("Încerc să mă conectez la CoppeliaSim...")

# Conectare la simulator
client = RemoteAPIClient()
sim = client.require('sim')

print("Conexiune reușită!")

# Obține versiunea simulatorului
version = sim.getInt32Param(sim.intparam_program_version)
print(f"Versiune CoppeliaSim: {version}")

# Obține handle-ul robotului
robot = sim.getObject('/PioneerP3DX')
print(f"Handle robot: {robot}")

# Obține poziția robotului
position = sim.getObjectPosition(robot, sim.handle_world)
print(f"Poziție robot: X={position[0]:.2f}, Y={position[1]:.2f}, Z={position[2]:.2f}")

print("\n✅ Test reușit! Conexiunea funcționează.")