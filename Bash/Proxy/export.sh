#!/bin/bash 

#change ip and pot if needed
sed -i '/# some more ls aliases$/a alias setproxy="export {http,https,ftp}_proxy="http://10.10.0.81:3128""' /home/simspace/.bashrc
