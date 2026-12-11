#!/bin/bash
export {http,https,ftp}_proxy="http://10.10.0.81:3128"
#will install chrony
sudo -E apt install chrony -y

#Comment default ntp pools in config file
sed -i '/pool.*/s/^/#/' /etc/chrony/chrony.conf

#Add your own ntp server
sed -i '20a server 172.16.2.7 iburst prefer' /etc/chrony/chrony.conf

#Add distance to work with DC
echo "maxdistance 16.0" >> /etc/chrony/chrony.conf
#enable service
systemctl enable chrony

#Set correct timezone
timedatectl set-timezone Europe/Ljubljana
#Waits for everything to get set
echo "Waiting 2 minutes for setup"
sleep 2m

#Restart chrony service
systemctl restart chrony
