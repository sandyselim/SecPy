from urllib.request import Request, urlopen

SECURITY_HEADERS={
    "Content-Security-Policy":
      "Helps control which resources a browser may load.",

    "Strict-Transport-Security":
      "Helps enforce HTTPS connections.",

    "X-Content-Type-Options":
      "Helps prevent MIME-type sniffing.",

    "Referrer-Policy":
      "Controls referrer information sent by browsers.",

    "Permissions-Policy":
      "Controls access to selected browser features."
}

def analyze_headers(url):
    request=Request(
        url,
        headers={
            "User-Agent":"SecPy/1.0"
        }
    )

    try:
        with urlopen(request, timeout=10) as response:
            headers=response.headers

            result={
                "status": response.status,
                "headers":{}
            }

            for header in SECURITY_HEADERS:
                result["headers"][header]=(
                    headers.get(header)
                )

            return result

            
    except Exception as error:
        return{
            "error": str(error)
        } 