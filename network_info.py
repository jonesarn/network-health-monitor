import subprocess
import platform

def get_default_gateway():
    response = subprocess.run(["route","-n","get","default"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    for line in response.stdout.decode('utf-8').splitlines():
        if line.strip().startswith("gateway: "):
            return line.split()[1]
    return None

get_default_gateway()