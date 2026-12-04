import ipaddress

def validate_ip(ip):
    try:
        address = ipaddress.ip_address(ip)
        print("Valid IP address")
    except ValueError:
        print("Invalid IP address!")


ip = input("Enter IP:")
validate_ip(ip)