#!/bin/bash
if [[ $EUID -ne 0 ]]; then
   echo "This script must be run as root" 
   exit 1
fi

#This will set an allow rule to all users
sed -i "1191 s/^/#/" /etc/squid/squid.conf
sed -i "1194 s/^/#/" /etc/squid/squid.conf
sed -i "1192 s/^$/http_access allow all/" /etc/squid/squid.conf

#WIll save the 10.10 local ip in ip variable
IP=$(hostname -I | tr ' ' '\n' | grep '^10\.10\.' | head -n1)

#set proxy to work on static ip
sed -i "1612 c\http_port $IP:3128" /etc/squid/squid.conf

#change dns settings 
sed -i "s/127.0.0.53/64.6.64.6/g" /etc/resolv.conf

#disable puppet 
/opt/puppetlabs/bin/puppet agent --disable

#set network configuration 
sed -i "975 c\acl localnet src 10.10.0.0/16    # RFC1918 possible internal network" /etc/squid/squid.conf

#start squid proxy
systemctl start squid
