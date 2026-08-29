import socket

def resolve_domain(domain):
    try:
        addresses=socket.getaddrinfo(
            domain,
            None
        )

        ips=set()

        for address in addresses:
            ip = address[4][0]
            ips.add(ip)
            return sorted(ips)

    except socket.gsierror:
        return[]    
