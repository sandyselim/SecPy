from secpy.ioc import extract_iocs

def test_extract_ip():

    text= (
        "Connection from 192.0.2.15"
    )

    result= extract_iocs(text)

    assert "192.0.2.15" in result ["ips"]