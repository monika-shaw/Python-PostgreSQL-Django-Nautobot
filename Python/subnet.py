import ipaddress

network = ipaddress.ip_network("192.168.1.0/24")

print("Network", network.network_address)
print("Broadcast", network.broadcast_address)
print("Subnet Mask", network.netmask)
print("Total IPs", network.num_addresses)
