import subprocess
from urllib import response

devices = [
    {"Hostname": "Router-01", "IP": "192.168.1.1","Device Type": "Router"},
    {"Hostname": "Switch-01", "IP": "192.168.1.2","Device Type": "Switch"},
    {"Hostname": "Server-01", "IP": "192.168.1.3","Device Type": "Server"}
]
def print_device_info(devices):
    for device in devices:
        print(f"Hostname: {device['Hostname']} | IP: {device['IP']} | Device Type: {device['Device Type']}")


def check_device_status(devices):
    for device in devices:
        response = subprocess.run(["ping", "-c", "1", device["IP"]], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if response.returncode == 0:
            print(f"{device['Hostname']} ({device['IP']}) is reachable.")
        else:
            print(f"{device['Hostname']} ({device['IP']}) is not reachable.")

def get_network_health_summary(devices):
    for device in devices:  
        print("Network Health Summary")
        print("----------------------")
        print(f'Total Devices: {len(devices)}')
        print(f"Reachable Devices: {sum(1 for device in devices if subprocess.run(['ping', '-c', '1', device['IP']], stdout=subprocess.PIPE, stderr=subprocess.PIPE).returncode == 0)}")
        print(f"Unreachable Devices: {sum(1 for device in devices if subprocess.run(['ping', '-c', '1', device['IP']], stdout=subprocess.PIPE, stderr=subprocess.PIPE).returncode != 0)}")
        break

def get_local_ip(device):
   response = subprocess.run(["ifconfig", "en0"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
   return response.stdout.decode('utf-8').split( 'inet ')[1].split(' ')[0]

get_local_ip(devices[0])
get_network_health_summary(devices)