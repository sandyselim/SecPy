import re


IP_PATTERN= r"\b(?:\d{1,3}\.){3}\d{1,3}\b"

DOMAIN_PATTERN = (
 r"\b(?:[a-zA-Z0-9-]+\.)+"
 r"[a-zA-Z]{2,}\b"
)

HASH_PATTERN = r"\b[a-fA-F0-9]{32,64}\b"

def extract_iocs(text):
    ips=set(
        re.findall(IP_PATTERN, text)
    )

    domains=set(
        re.findall(DOMAIN_PATTERN, text)
    )

    hashes=set(
        re.findall(HASH_PATTERN, text)
    )

    return{
        "ips": sorted(ips),
        "domains":sorted(domains),
        "hashes":sorted(hashes)
    }




