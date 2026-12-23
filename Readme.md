# Network Health Monitor

A Python-based network monitoring and diagnostic tool designed to automate basic network troubleshooting, device reachability checks, and local network information retrieval.

## Features

- Device inventory management
- ICMP connectivity testing
- Reachable and unreachable device reporting
- Network health summaries
- Local IPv4 address detection
- macOS terminal command execution through Python

## Technologies

- Python 3
- subprocess
- ICMP
- IPv4
- macOS
- Git and GitHub

## Installation

```bash
git clone https://github.com/jonesarn/network-health-monitor.git
cd network-health-monitor
python3 main.py
```

## Code Examples

### Device Inventory

Devices are represented using a list of dictionaries.

```python
devices = [
    {
        "Hostname": "Router-01",
        "IP": "192.168.1.1",
        "Device Type": "Router"
    }
]
```

### ICMP Connectivity Check

Python executes the operating system's ping command and evaluates its return code.

```python
response = subprocess.run(
    ["ping", "-c", "1", device["IP"]],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

if response.returncode == 0:
    print("Device is reachable")
else:
    print("No successful ping response")
```

### Local Network Information

The subprocess module retrieves network interface information from macOS.

```python
response = subprocess.run(
    ["ifconfig", "en0"],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

print(response.stdout.decode("utf-8"))
```

## Example Output

```text
Router-01 (192.168.1.1) is reachable.
Switch-01 (192.168.1.2) is not reachable.
Server-01 (192.168.1.3) is not reachable.

Network Health Summary
----------------------
Total Devices: 3
Reachable Devices: 1
Unreachable Devices: 2
```

The example device addresses are placeholders. A failed ICMP check does not necessarily mean a device is offline.


## Project Roadmap

- [x] Device inventory
- [x] ICMP reachability checks
- [x] Network health summary
- [x] Local IPv4 detection
- [x] Default gateway detection
- [x] Default gateway connectivity check
- [ ] Latency monitoring
- [ ] Packet loss measurement
- [ ] DNS troubleshooting
- [ ] TCP port connectivity checks
- [ ] Error handling and timeouts
- [ ] JSON report generation
- [ ] Automated monitoring
- [ ] Web dashboard


## Learning Objectives

This project develops practical skills in Python programming, network automation, operating system integration, and network troubleshooting.

## Current Limitations

- Designed for macOS.
- Device inventory currently uses hardcoded addresses.
- Connectivity checks require further optimization.
- Local interface detection currently assumes en0.

## Author

Armond Jones

Network Install Technician | Aspiring Network Engineer

GitHub: https://github.com/jonesarn

## Project Status

Under active development.