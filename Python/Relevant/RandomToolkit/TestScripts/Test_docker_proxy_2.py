import os
import ipaddress

DOCKER_LOCATION = "/etc/systemd/system"
#DOCKER_LOCATION = "/home/kali/Desktop"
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
    

def docker():
    def docker_install():
        proxy_command = f"-o Acquire::http::Proxy=\"http://{proxyIP}:{proxyPORT}\""
        commands = [f"apt-get install ca-certificates curl {proxy_command} -y", f"install -m 0755 -d /etc/apt/keyrings", f"curl -x http://{proxyIP}:{proxyPORT} -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc", f"chmod a+r /etc/apt/keyrings/docker.asc", 
        "echo \"deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu  $(. /etc/os-release && echo \"${UBUNTU_CODENAME:-$VERSION_CODENAME}\") stable\" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null]", 
        f"apt update {proxy_command} -y", f"sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin {proxy_command} -y"]
        
        for cmd in commands:
            os.system(cmd)

    def docker_proxy():

        os.system(f"mkdir -p {DOCKER_LOCATION}/docker.service.d")
        os.system(f"touch {DOCKER_LOCATION}/docker.service.d/http-proxy.conf")

        with open(DOCKER_LOCATION_FINAL, 'a') as file:
            file.writelines(f'[Service]\nEnvironment="HTTP_PROXY=http://{proxyIP}:{proxyPORT}/"\nEnvironment="HTTPS_PROXY=http://{proxyIP}:{proxyPORT}/"')

        os.system(f"systemctl daemon-reload")
        os.system(f"systemctl restart docker")
    while True:
        print(f"1: Install docker (for ubuntu)")
        print(f"2: Set docker proxy settings")
        print(f"3: Combine")
        print(f"4: Quit")
        choise = int(input())
        if choise == 1:
            docker_install()
        elif choise == 2:
            docker_proxy()
        elif choise == 3:
            docker_install()
            docker_proxy()
        elif choise == 4:
            print("Quitting")
            break


def main():
    try:
        proxy_ip()
        docker()
    except KeyboardInterrupt:
        print("\n\nUser exit!\nHave a nice day :D")
main()
