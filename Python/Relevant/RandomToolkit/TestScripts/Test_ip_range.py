import ipaddress

def ip_range():
    print("\nType your IP range that will be used in this case.\n")
    global ipF, ipL
    while True:
        try:
            ipF = input("Enter first ip address: ")
            check = ipaddress.ip_address(ipF)
            ipL = input("Enter last ip address: ")
            check2 = ipaddress.ip_address(ipL)
            break
        except ValueError:
            print(f"\n{RED}Check inserted values. Syntax must be \"x.x.x.x\", try again!{RESET}\n")
            continue 
    print("\n")


ip_range()
print(ipF, ipL)
