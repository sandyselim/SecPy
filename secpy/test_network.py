from network import get_network_info

info=get_network_info()

print("Hostname:" ,info["hostname"])
print("Local IP:", info["local_ip"])