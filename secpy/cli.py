import argparse

def create_parser():
 parser = argparse.ArgumentParser(
  description="SecPy - Python Cybersecurity Toolkit"
)
 subparsers = parser.add_subparsers(dest="command")

 subparsers.add_parser(
   "system",
     help="Display system information"
)
 subparsers.add_parser(
  "network",
  help="Display local network information"
)
 dns_parser = subparsers.add_parser(
  "dns",
  help="Resolve a domain"
)
 dns_parser.add_argument(
  "domain",
  help="Domain to resolve"
)
# return parser 

 http_parser = subparsers.add_parser(
 "http",
 help="Analyze HTTP security headers"
)
 http_parser.add_argument(
  "url",
  help="URL to analyze"
)

 hash_parser = subparsers.add_parser(
  "hash",
  help="Calculate a file hash"
)
 hash_parser.add_argument(
  "file",
  help="File to hash"
)

 return parser