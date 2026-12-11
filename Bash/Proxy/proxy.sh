#!/bin/bash
#change ip and port
sed -i "/# for examples/a function setproxy() {\n	export {http,https,ftp}_proxy='http://10.10.0.81:3128'\n}" /home/simspace/.bashrc
