#!/bin/bash 

#check for internet connection and get ip if needed 
while ! ping -c1 10.10.0.80 &>/dev/null
        do dhclient eth0 
done 
echo "Connection established"

#set the real internet connection 
export {http,https,ftp}_proxy="http://10.10.0.80:3128" 

#download the file
sudo -E wget http://http.kali.org/kali/pool/main/k/kali-archive-keyring/kali-archive-keyring_2025.1_all.deb 

#install it
dpkg -i kali-archive-keyring_2025.1_all.deb 

#remove this file 
rm kali-archive-keyring_2025.1_all.deb 

#update 
sudo -E apt update && sudo -E apt full-upgrade -y 

sudo -E apt upgrade --fix-missing
sudo -E apt update && sudo -E apt full-upgrade -y 

reboot 
