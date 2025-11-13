from opcua import Server, ua
import time

server = Server()
server.set_endpoint("opc.tcp://localhost:4840/freeopcua/server/")

# Add a namespace
uri = "http//freeopcua/defaults/modeler"
idx = server.register_namespace(uri)

# Get the root object
objects = server.get_objects_node()

# Add a new object
myobj = objects.add_object(idx, "MyObject")

# Add a variable to the object
myvar = myobj.add_variable(idx, "MyVariable", 67.0)
myvar.set_writable() # Allow client to write to this variable

server.start()

old = myvar.get_value()
try:
    while True:
        time.sleep(1)
        # Update variable value periodically
        new_val = myvar.get_value()
        # myvar.set_value(new_val)
        if new_val != old:
            print(f"Updated value of MyVariable: {new_val}")
        old = new_val
except KeyboardInterrupt:
    pass
finally:
    server.stop()