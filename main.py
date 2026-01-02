import socket
import subprocess
import nmap



## General way to get all network address of the laptop (network cards)
#for iface, addrs in psutil.net_if_addrs().items():
#    for addr in addrs:
#        if addr.family == socket.AF_INET:
#            print(f"{iface}: {addr.address}")


# Windows only alternative, depends on ipconfig
#if __name__ == "__main__":
#    output = subprocess.check_output(r"C:\Windows\System32\ipconfig.exe",shell=True).decode()
#    print(output) 



# Showing all the network cards for Windows
#output = subprocess.check_output(
#    [r"C:\Windows\System32\netsh.exe",
#     "interface", "ipv4", "show", "interfaces"],
#    text=True
#)
#print(output)


# Setting the ip address statically

#print("Before configuring")
#output = subprocess.check_output(r"C:\Windows\System32\ipconfig.exe",shell=True).decode()
#print(output) 

# I need to know the name of the adapter, here it's Ethernet 2
#interface = "Ethernet"

#subprocess.run(
#    [r"C:\Windows\System32\netsh.exe",
#¤     "interface", "ipv4", "set", "address",
#     f"name={interface}",
#     "static",
 #    "172.18.2.150",
  #   "255.255.255.0"],
#    check=True
#)

#print("Ethernet IP configured")
#output = subprocess.check_output(r"C:\Windows\System32\ipconfig.exe",shell=True).decode()
#print(output) 


## Reset Ethernet to DHCP
#subprocess.run(
#    [r"C:\Windows\System32\netsh.exe",
#     "interface", "ipv4", "set", "address",
#     f"name={interface}",
#     "dhcp"],
#    check=True
#)
#print("Ethernet reset to DHCP")

NETWORK = "192.168.0.0/24"   # adjust if needed

nm = nmap.PortScanner()

print(f"Scanning network {NETWORK} ...")
nm.scan(hosts=NETWORK, arguments="-sn -PR")

hosts_up = []

for host in nm.all_hosts():
    if nm[host].state() == "up":
        hosts_up.append(host)


print("\nDiscovered devices:")
for host in hosts_up:
    print(f" - {host}")
