import os
import paramiko
import requests
import ipaddress

#Configuration 
ZSH_USER_PATH = "/home/kali/.zshrc"
ZSH_ROOT_PATH = "/root/.zshrc"
BASH_USER_PATH = "/home/simspace/.bashrc"
BASH_ROOT_PATH = "/root/.bashrc"
PARROT_USER_PATH = "/home/parrot/.bashrc"
PARROT_ROOT_PATH = "/root/.bashrc"
SQUID_PATH = "/etc/squid/squid.conf"
SYSCTL_PATH = "/etc/sysctl.conf"
GRUB_PATH = "/etc/default/grub"
INTERFACES_PATH = "/etc/network/interfaces"
USERNAMELINUX = "simspace"
PASSWORDLINUX = "simspace1"
USERNAMEWINDOWS = 'administrator'
PASSWORDWINDOWS = "Simspace1!Simspace1!"
KALI_UPDATE_URL = "http://http.kali.org/kali/pool/main/k/kali-archive-keyring/kali-archive-keyring_2025.1_all.deb"
DOCKER_LOCATION = "/etc/systemd/system"
DOCKER_LOCATION_FINAL = f"{DOCKER_LOCATION}/docker.service.d/http-proxy.conf"

# ANSI colors
RED = "\033[1;31m"
CYAN = "\033[1;36m"
CRIMSON = "\033[38;2;220;20;60m"
WHITE = "\033[1;37m"
GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
RESET = "\033[0m"
BOLD = "\033[1m"
UNBOLD = "\033[0m"

#Check for root user (on linux) at execution
def check_root():
    if os.getuid() == 0:
        None
    else:
        print(f"{CRIMSON}This script must run as root{RESET}")
        raise SystemExit

#will set global variables, so you only need to type it once at execution
def proxy_ip():
    print(f"\nType your proxy configuration as it is needed for a lot of scripts.\nIf proxy server is not set at this point, input desired proxy settings\n({BOLD}note: proxy IP needs to match the one in range, even if haven't configured it{RESET}).\n")
    global proxyIP, proxyPORT
    while True:
        try:
            proxyIP = input("Type your proxy IP (should be on control network): ")
            check = ipaddress.ip_address(proxyIP)
            proxyPORT= int(input("Insert your proxy port (default 3128): ").strip() or 3128)
            break
        except ValueError:
            print(f"\n{RED}Check inserted values. Port must be a number and IP syntax must be \"x.x.x.x\", try again!{RESET}\n")
            continue 
    print("\n")

#Will take input IP range for some scripts where this is needed and used in "create_ip_range" function
def ip_range():
    print("\nType your IP range that will be used in this case.\n")
    while True:
        try:
            ipF = input("Enter first ip address: ")
            check = ipaddress.ip_address(ipF)
            ipL = input("Enter last ip address: ")
            check2 = ipaddress.ip_address(ipL)
            return ipF, ipL
            break
        except ValueError:
            print(f"\n{RED}Check inserted values. Syntax must be \"x.x.x.x\", try again!{RESET}\n")
            continue 
    print("\n")

#Will create a list of ip's changing the last octect by 1 and is used in "upload_bookmakrs" and "windows_proxy_of" functions
def create_ip_range():    
    ipF, ipL = ip_range()
    ip_first = ipF.split(".")
    ip_last = ipL.split(".")
    ip_first[3] = int(ip_first[3])
    ip_last[3] = int(ip_last[3])
    ip_list = []

    while ip_first[3] <= ip_last[3]:
        ip_list.append(f"{ip_first[0]}.{ip_first[1]}.{ip_first[2]}.{ip_first[3]}")
        ip_first[3] += 1
    
    return ip_list

#This will check if the alias is in file used in "setproxy" function
def check_settings(location, compare, user):
    with open(location,'r') as file:
        content = file.read()
        if compare not in content:
            print(f"Could not create alias in {location}")
        else:
            print(f"{RED}setproxy{RESET} and {RED}rmproxy{RESET} commands were set for '{CYAN}{user}{RESET}'")
        
# Script that sets "setproxy" alias for linux
def setproxy():
    alias_line=str(f"alias setproxy='export {{http,https,ftp}}_proxy='http://{proxyIP}:{proxyPORT}''\nalias rmproxy='unset {{http,https,ftp}}_proxy'\n")
    #alias_line2=str(f"alias rmproxy='unset {{http,https,ftp}}_proxy'\n")
    while True:
        print(f"1: {RED}Kali{RESET}")
        print(f"2: {CRIMSON}Parrot{RESET}")
        print(f"3: {CYAN}Ubuntu{RESET}")
        print("0: Exit to menu")
        choise = int(input())
        if choise == 1:
            try:
                with open(ZSH_USER_PATH, 'a') as file:
                    file.writelines(alias_line)
                    
            except:
                print(f"Could not find {ZSH_USER_PATH} file")
            else:
                check_settings(ZSH_USER_PATH, alias_line, "kali")

            try:
                with open(ZSH_ROOT_PATH, 'a') as file:
                    file.writelines(alias_line)
            except:
                print(f"Could not find {ZSH_ROOT_PATH} file")
            
            else:            
                check_settings(ZSH_ROOT_PATH, alias_line, "root")
            break
        
        elif choise == 2:
            try:
                with open(PARROT_USER_PATH, 'a') as file:
                    file.writelines(alias_line)
            except:
                print(f"Could not find {PARROT_USER_PATH} file")
            else: 
                check_settings(PARROT_USER_PATH, alias_line, "parrot")

            try:
                with open(PARROT_ROOT_PATH, 'a') as file:
                    file.writelines(alias_line)
            except:
                print(f"Could not find {PARROT_ROOT_PATH} file")
            else:
                check_settings(PARROT_ROOT_PATH, alias_line, "root")

            break

        elif choise == 3:
            try:
                with open(BASH_USER_PATH, 'a') as file:
                    file.writelines(alias_line)
            except:
                print(f"Could not find {BASH_USER_PATH} file")
            else: 
                check_settings(BASH_USER_PATH, alias_line, "simspace")

            try:
                with open(BASH_ROOT_PATH, 'a') as file:
                    file.writelines(alias_line)
            except:
                print(f"Could not find {BASH_ROOT_PATH} file")
            else:
                check_settings(BASH_ROOT_PATH, alias_line, "root")

            break

        elif choise == 0:
            print("Quitting")
            break
        else:
            print(f"{CRIMSON}Not a valid option{RESET}")
#Configures proxy server trough ssh 
def proxy_server():
    ssh = paramiko.SSHClient()
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect(proxyIP, username=USERNAMELINUX, password=PASSWORDLINUX, timeout=10, look_for_keys=False, allow_agent=False)
    
    commands = [f"echo {PASSWORDLINUX} | sudo -S sed -i '1191 s/^/#/' {SQUID_PATH}", f"echo {PASSWORDLINUX} | sudo -S sed -i '1194 s/^/#/' {SQUID_PATH}", f"echo {PASSWORDLINUX} | sudo -S sed -i '1192 s/^$/http_access allow all/' {SQUID_PATH}",
     f"echo {PASSWORDLINUX} | sudo -S sed -i '1612 c\\http_port {proxyIP}:{proxyPORT}' {SQUID_PATH}", f"echo {PASSWORDLINUX} | sudo -S sed -i 's/127.0.0.53/64.6.64.6/g' /etc/resolv.conf", 
     f"echo {PASSWORDLINUX} | sudo -S /opt/puppetlabs/bin/puppet agent --disable", f"echo {PASSWORDLINUX} | sudo -S sed -i '975 c\\acl localnet src 10.10.0.0/16    # RFC1918 possible internal network' {SQUID_PATH}",
     f"echo {PASSWORDLINUX} | sudo -S systemctl start squid"]

    for cmd in commands:
        ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command(cmd)
        #print(ssh_stdout.read().decode())
    
    ssh.close()

#Setup kali gpg keys
def kali_setup():
    #print("test") 
    proxy = f"http://{proxyIP}:{proxyPORT}"
    filename = KALI_UPDATE_URL.split("/")[-1]
    os.system(f'wget -e http_proxy={proxy} {KALI_UPDATE_URL}')
    os.system(f'dpkg -i {filename}')
    os.system(f'rm {filename}')   

#Disable IPv6
def disable_v6():

    #Adds to sysctl.conf
    file_sysctl_conf = os.path.exists(SYSCTL_PATH)
    if file_sysctl_conf == True:
        with open(SYSCTL_PATH, "a") as file:
           file.writelines("net.ipv6.conf.all.disable_ipv6=1\nnet.ipv6.conf.default.disable_ipv6=1\nnet.ipv6.conf.lo.disable_ipv6=1")
           os.system("sysctl -p")
    else:
        print(f"Could not find {SYSCTL_PATH}")

    #Will add to /etc/network/interfaces
    file_interfaces = os.path.exists(INTERFACES_PATH)   
    if file_interfaces == True:
        with open(INTERFACES_PATH, "a") as file:
            file.writelines("ipv6.disable=1")
    else:
        print(f"Could not find {INTERFACES_PATH}")
    
    #Will modify grub
    file_grub = os.path.exists(GRUB_PATH)
    if file_grub == True:
        os.system(f"sed -i 's/\\(GRUB_CMDLINE_LINUX_DEFAULT=\\).*/\\1\"ipv6.disable=1\"/' {GRUB_PATH}")
        os.system(f"sed -i 's/\\(GRUB_CMDLINE_LINUX=\\).*/\\1\"ipv6.disable=1\"/' {GRUB_PATH}")
        os.system("update-grub")
    else:
        print(f"Could not find {GRUB_PATH}")

#Turns of real internet proxy in a range of windows VM's
def windows_proxy_off():
    #Trys to execute the powershell command, if it can't connect you will get error and it will proceed
    #Ip range of it will be given by another function
    for ip in create_ip_range():
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(ip, username=USERNAMEWINDOWS, password=PASSWORDWINDOWS, port=8022, timeout=10, look_for_keys=False, allow_agent=False)
            ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command('powershell -Command "Set-ItemProperty -Path \'HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Internet Settings\\Connections\' -Name \'DefaultConnectionSettings\' -Value ([byte[]](0..59 | ForEach-Object { 0 }))"')
        except:
            print(f"{RED}Could not connect to: {ip}{RESET}")

#Upload a hosted bookmark file for chrome
def upload_bookmarks():
    
    #Will upload local bookmarks file (you need it in the same directory as the script), if some machines don't work it will continue
    for ip in create_ip_range():
        try:
           ssh = paramiko.SSHClient()
           ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
           ssh.connect(ip, username=USERNAMEWINDOWS, password=PASSWORDWINDOWS, port=8022, timeout=10, look_for_keys=False, allow_agent=False)
           sftp = ssh.open_sftp()
           sftp.put("./Bookmarks", "C:/Users/Administrator/AppData/Local/Google/Chrome/User Data/Default/Bookmarks")
           sftp.close()
           ssh.close()
        except:
            print(f"Could not connect to {ip}")

# will setup docker configuration for linux
def docker():

    #Nested function that will install docker on ubuntu
    def docker_install():
        proxy_command = f"-o Acquire::http::Proxy=\"http://{proxyIP}:{proxyPORT}\""
        commands = [f"apt-get install ca-certificates curl {proxy_command} -y", f"install -m 0755 -d /etc/apt/keyrings", f"curl -x http://{proxyIP}:{proxyPORT} -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc", f"chmod a+r /etc/apt/keyrings/docker.asc", 
        "echo \"deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu  $(. /etc/os-release && echo \"${UBUNTU_CODENAME:-$VERSION_CODENAME}\") stable\" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null]", 
        f"apt update {proxy_command} -y", f"sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin {proxy_command} -y"]
        
        for cmd in commands:
            os.system(cmd)
    
    #Can be run indipendent and will set configuration to work with proxy (if docker already installed)
    def docker_proxy():
        os.system(f"mkdir -p {DOCKER_LOCATION}/docker.service.d")
        os.system(f"touch {DOCKER_LOCATION}/docker.service.d/http-proxy.conf")

        with open(DOCKER_LOCATION_FINAL, 'a') as file:
            file.writelines(f'[Service]\nEnvironment="HTTP_PROXY=http://{proxyIP}:{proxyPORT}/"\nEnvironment="HTTPS_PROXY=http://{proxyIP}:{proxyPORT}/"')

        os.system(f"systemctl daemon-reload")
        os.system(f"systemctl restart docker")

    while True:
        print(f"1: {CYAN}Install docker (for ubuntu){RESET}")
        print(f"2: {GREEN}Set docker proxy settings{RESET}")
        print(f"3: {RED}Combine{RESET}")
        print(f"0: Exit to menu")
        choise = int(input())
        if choise == 1:
            docker_install()
        elif choise == 2:
            docker_proxy()
        elif choise == 3:
            docker_install()
            docker_proxy()
        elif choise == 0:
            break
        else:
            print(f"{CRIMSON}Not a valid option{RESET}")

#Create a menu 
def main_menu():
    while True: 
        print("\n")       
        print(f"1: {CRIMSON}Set Kali download configuration{RESET}")
        print(f"2: {GREEN}Make a command to set proxy in environment{RESET}")
        print(f"3: {GREEN}Configure proxy server (need connection over control network and ssh){RESET}")
        print(f"4: {GREEN}Disable IPv6 on host VM{RESET}")
        print(f"5: {GREEN}Docker setup for linux{RESET}")
        print(f"6: {CYAN}Turn off real internet proxy in a range of windows VM's{RESET}")
        print(f"7: {CYAN}Import Chrome bookmarks (need 'Bookmarks' file in the same directory){RESET}")
        print(f"0: {RED}Quit{RESET}")

        choise = int(input())
        if choise == 1:
            kali_setup()
        elif choise == 2:
            setproxy()
        elif choise == 3:
            proxy_server()
        elif choise == 4:
            disable_v6()
        elif choise == 5:
            docker()
        elif choise == 6:
            windows_proxy_off()
        elif choise == 7:
            upload_bookmarks()
        elif choise == 0:
            print(f"\n{CYAN}User exit!\nHave a nice day :D{RESET}")
            break
        else:
            print("Not a valid option!")

# Function was made to handle user exit with ctrl+c
def main():
    try:
        check_root()
        proxy_ip()
        main_menu()
    except KeyboardInterrupt:
        print(f"\n\n{CYAN}User exit!\nHave a nice day :D{RESET}")

main()
