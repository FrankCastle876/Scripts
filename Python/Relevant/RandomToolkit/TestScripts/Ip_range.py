ipF = input("Enter first ip address: ")
ipL = input("Enter last ip address: ")
ip_first = ipF.split(".")
ip_last = ipL.split(".")
ip_first[3] = int(ip_first[3])
ip_last[3] = int(ip_last[3])


while ip_first[3] <= ip_last[3]:
    print(f"{ip_first[0]}.{ip_first[1]}.{ip_first[2]}.{ip_first[3]}")
    ip_first[3] += 1
