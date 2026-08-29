import socket

def get_hostname():
 return socket.gethostname()

def get_local_ip():
  hostname = socket.gethostname()
  try:
   return socket.gethostbyname(hostname)
  except socket.error:
   return "Unable to determine local IP"
  
def get_network_info():
  return {
    "hostname": get_hostname(),
     "local_ip": get_local_ip()
}