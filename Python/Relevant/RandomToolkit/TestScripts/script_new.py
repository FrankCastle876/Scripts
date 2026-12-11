import os
import paramiko
import requests

USERNAME = "administrator"
PASSWORD = "Simspace1!Simspace1!"

def ssh_code(my_command):
    ipF = input("Enter first ip address: ")
    ipL = input("Enter last ip address: ")
    ip_first = ipF.split(".")
    ip_last = ipL.split(".")
    ip_first[3] = int(ip_first[3])
    ip_last[3] = int(ip_last[3])
    ip_list = []

    while ip_first[3] <= ip_last[3]:
        ip_list.append(f"{ip_first[0]}.{ip_first[1]}.{ip_first[2]}.{ip_first[3]}")
        ip_first[3] += 1


    for ip in ip_list:
        try:
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(ip, username=USERNAME, password=PASSWORD, port=8022, timeout=10, look_for_keys=False, allow_agent=False)
            #ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command('powershell -Command "Set-ItemProperty -Path \'HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Internet Settings\\Connections\' -Name \'DefaultConnectionSettings\' -Value ([byte[]](0..59 | ForEach-Object { 0 }))"')
            ssh_stdin, ssh_stdout, ssh_stderr = ssh.exec_command(my_command)
        except:
            print(f"Could not connect to {ip}")

cmd = 'powershell -Command "Set-ItemProperty -Path \'HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Internet Settings\\Connections\' -Name \'DefaultConnectionSettings\' -Value ([byte[]](0..59 | ForEach-Object { 0 }))"'
ssh_code(cmd)
