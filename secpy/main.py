from cli import create_parser
from network import get_network_info
from dns import resolve_domain
from http_analyzer import analyze_headers
from hashing import calculate_hash
from pathlib import Path
from ioc import extract_iocs
from system_info import get_system_info

parser = create_parser()
args = parser.parse_args()

def handle_network():
    info = get_network_info()
    
    print("\nNetwork Information")
    print("-------------------")
    
    print(f"Hostname: {info['hostname']}")
    print(f"Local IP: {info['local_ip']}")

def handle_system():
    info = get_system_info()
    
    print("\nSystem Information")
    print("------------------")
    
    for key, value in info.items():
        print(
            f"{key.replace('_', ' ').title()}: "
            f"{value}"
        )
    
def handle_dns(domain):
    print("\nDNS Information")
    print("----------------")
    
    print(f"Domain: {args.domain}")
    
    addresses = resolve_domain(args.domain)
    
    if not addresses:
        print("No Addresses Found.")
        return
    
    for ip in addresses:
        print(ip)

def handle_http(file_path):
    print("\nHTTP Security Analysis")
    print("----------------------")
    
    print(f"URL: {args.url}")
    
    result = analyze_headers(args.url)
    
    if "error" in result:
        print("Error:", result["error"])
        return
    
    print(f"Status Code: {result['status']}")
    
    print("\nHeaders:")
    
    for header, value in result["headers"].items():
        if value:
            print(f"[+] {header}")
        else:
            print(f"[-] {header}")

def handle_hash(file_path):
    print("\nFile Hash")
    print("---------")
    
    print(f"File: {args.file}")
    
    try:
      file_hash = calculate_hash(args.file)
    
      print(f"SHA-256: {file_hash}")
    
    except FileNotFoundError:
        print("File Not Found.")
    
    except PermissionError:
        print("Permission denied.")
    
    except ValueError:
        print("Error: Invalid input.")    

def handle_ioc(file_path):
    text = Path(
        "sample_data/evidence.txt"
    ).read_text(
        encoding="utf-8"
    )
    
    results = extract_iocs(text)
    
    print("IP Addresses:")
    
    for ip in results["ips"]:
        print("-", ip)
    
    print("\nDomains:")
    
    for domain in results["domains"]:
        print("-", domain)
    
    print("\nHashes:")
    
    for file_hash in results["hashes"]:
        print("-", file_hash)
    

def main():
    print("SecPy - Python Cybersecurity Toolkit")
    print("Project initialized successfully!")


    if args.command == "network":
        handle_network()


    elif args.command == "system":
        handle_system()


    elif args.command == "dns":
        handle_dns(args.domain)


    elif args.command == "http":
        handle_http(args.path)


    elif args.command == "hash":
       handle_hash(args.file) 


    elif args.command == "ioc":
       handle_ioc(args.file)


    else:
        parser.print_help()


if __name__ == "__main__":
    main()