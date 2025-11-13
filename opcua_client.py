from opcua import Client
import time, random

client = Client("opc.tcp://localhost:4840/freeopcua/server/")

try:
    client.connect()
    print("Client connected to OPC UA server.")

    # Get the root object
    root = client.get_root_node()

    # Find the variable
    myvar = root.get_child(["0:Objects", "2:MyObject", "2:MyVariable"])

    # Read the variable value
    value = myvar.get_value()
    print(f"Initial value of MyVariable: {value}")

    # Write a new value to the variable
    myvar.set_value(random.random() * 100)
    print("Wrote new value to MyVariable.")

    # Read the updated value
    updated_value = myvar.get_value()
    print(f"Updated value of MyVariable: {updated_value}")

except Exception as e:
    print(f"Error: {e}")
finally:
    client.disconnect()
    print("Client disconnected.")