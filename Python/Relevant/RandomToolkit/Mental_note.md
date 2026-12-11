### Make it for windows modification  
 Create two functions for a menu. One would be for scripts that configure Windows and the other Linux. Program would automatically detect the OS and run that function. Or make it simpler and just define run on one of the functions befor compiling.  

SSH is possible, over port 8022  

Windows scripts:  
- [x] Make it work with the setting proxy script 
- [x] Clean registries so that the proxy will be gone on all windows hunt VM's
 -  Command: `Set-ItemProperty -Path 'HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\Connections' -Name 'DefaultConnectionSettings' -Value ([byte[]](0..59 | ForEach-Object { 0 }))`
- [ ] Make it so you can enable proxy from the script (for some reason)
 - Command: `powershell -Command "Set-ItemProperty -Path 'HKCU:\SOFTWARE\Microsoft\Windows\CurrentVersion\Internet Settings\Connections' -Name 'DefaultConnectionSettings' -Value ([byte[](0x46,0x00,0x00,0x00,0x01,0x00,0x00,0x00,0x02,0x00,0x00,0x00,0x0F,0x00,0x00,0x00,0x31,0x30,0x2E,0x31,0x30,0x2E,0x30,0x2E,0x38,0x30,0x3A,0x33,0x31,0x32,0x38,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00,0x00))"`
- [x] Create bookmarks
- [ ] Create network drives (if possible)
- [ ] For disabling proxy remotly user can choose one device or a range


  ---  
  
### Make it generaly better  
- [x] When setting "setproxy" command on Linux, implement a check if it was written in in file or not, then report to user.
- [x] Add "docker proxy setup" in the program
- [x] Make proxy delete work for emulated users
- [ ] Make delete proxy work for one computer only

  ---  
  
### Make it more usable  
Rewrite the whole thing in C++ so it can be just compiled and dropped as .EXE/ELF
Try to do everything over ssh, so it's scalable. 
