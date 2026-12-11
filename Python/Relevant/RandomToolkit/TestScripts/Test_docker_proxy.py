import os
import ipaddress

#DOCKER_LOCATION = "/etc/systemd/system"
DOCKER_LOCATION = "/home/kali/Desktop"
DOCKER_LOCATION_FINAL = f"{DOCKER_LOCATION}/docker.service.d/http-proxy.conf"

def proxy_ip():
    print("\nType your proxy configuration as it is needed for a lot of scripts.\nIf proxy is not set yet, input future proxy settings.\n")
    global proxyIP, proxyPORT
    while True:
        try:
            proxyIP = input("Insert your proxy IP (should be on control network): ")
            check = ipaddress.ip_address(proxyIP)
            proxyPORT= int(input("Insert your proxy port (default 3128): ").strip() or 3128)
            break
        except ValueError:
            print("\nCheck inserted values. Port must be a number and IP syntax must be 'x.x.x.x', try again!\n")
            continue 
    

def docker_proxy():
    os.system(f"mkdir -p {DOCKER_LOCATION}/docker.service.d")
    os.system(f"touch {DOCKER_LOCATION}/docker.service.d/http-proxy.conf")
    with open(DOCKER_LOCATION_FINAL, 'a') as file:
        file.writelines(f'[Service]\nEnvironment="HTTP_PROXY=http://{proxyIP}:{proxyPORT}/"\nEnvironment="HTTPS_PROXY=http://{proxyIP}:{proxyPORT}/"')
    #os.system(f"systemctl daemon-reload")
    #os.system(f"systemctl restart docker")

def main():
    try:
        proxy_ip()
        docker_proxy()
    except KeyboardInterrupt:
        print("\n\nUser exit!\nHave a nice day :D")
main()
