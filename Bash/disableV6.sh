#!/bin/bash 

#add lines to /etc/sysctl.conf 
echo "net.ipv6.conf.all.disable_ipv6=1" >> /etc/sysctl.conf 
echo "net.ipv6.conf.default.disable_ipv6=1" >> /etc/sysctl.conf 
#if errored, comment this line
echo "net.ipv6.conf.lo.disable_ipv6=1"  >> /etc/sysctl.conf

#apply the changes 
sysctl -p 

#add a line to interfaces 
echo "ipv6.disable=1" >> /etc/network/interfaces 

#modify some lines int /etc/default/grub 
sed -i 's/\(GRUB_CMDLINE_LINUX_DEFAULT=\).*/\1"ipv6.disable=1"/' /etc/default/grub
sed -i 's/\(GRUB_CMDLINE_LINUX=\).*/\1"ipv6.disable=1"/' /etc/default/grub

#update
update-grub
