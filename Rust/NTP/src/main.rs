use std::io::{self, Write};
use std::process::Command;
use std::fs::OpenOptions;
use std::{thread, time::Duration};
use nix::unistd::geteuid;
use std::process;
fn main() {
    
    //check for root
    if geteuid().is_root() {
    } else {
        eprintln!("This program must run as root!");
        process::exit(1);
    }

    //get proxy IP
    print!("Proxy IP: ");
    io::stdout().flush().unwrap();
    
    let mut ip = String::new();
    io::stdin()
        .read_line(&mut ip)
        .expect("Failed input");
    
    //get port
    println!("Proxy port: ");
    io::stdout().flush().unwrap();

    let mut port = String::new();
    io::stdin()
        .read_line(&mut port)
        .expect("Failed input");

    //set environment
    let proxy = format!("http://{}:{}", ip.trim(), port.trim());

    unsafe {
        std::env::set_var("http_proxy", &proxy);
        std::env::set_var("https_proxy", &proxy);
        std::env::set_var("ftp_proxy", &proxy);
    }

    println!("Proxy configured: {}", proxy);

    //install chrony
    let chrony = Command::new("sudo")
        .args(["-E", "apt", "install", "chrony", "-y"])
        .status()
        .expect("Failed to install");
    
    if chrony.success() {
        println!("Chrony installed");
    } else {
        println!("Chrony could not be installed");
    }
    
    //Comment default ntp pools in config file
    Command::new("sed")
        .args(["-i", "/pool.*/s/^/#/", "/etc/chrony/chrony.conf"])
        .status()
        .expect("Failed to comment ntp pools");
    
    //add your ntp server
    //get ntp IP
    print!("NTP server IP: ");
    io::stdout().flush().unwrap();
    let mut ntp_ip = String::new();
    io::stdin()
        .read_line(&mut ntp_ip)
        .expect("Failed input");
    let argument = format!("20a server {} iburst prefer", ntp_ip.trim());

    //make changes in file
    Command::new("sed")
        .args(["-i", &argument, "/etc/chrony/chrony.conf"])
        .status()
        .expect("Failed to add server");

    //Add distance to the DC
    let distance = "maxdistance 16.0";
    
    let mut file = OpenOptions::new()
        .append(true)
        .open("/etc/chrony/chrony.conf")
        .expect("Could not write to file");

    writeln!(file, "{}", distance).expect("Could not write to file");

    //enable service
    Command::new("systemctl")
        .args(["enable", "chrony"])
        .status()
        .expect("Could not enable service");

    //Set timezone
    Command::new("timedatectl")
        .args(["set-timezone", "Europe/Ljubljana"])
        .status()
        .expect("Could not set timezone");

    //wait 2 minutes
    println!("Waiting 2 minutes for setup");
    thread::sleep(Duration::from_secs(120));

    //restart chrony
    Command::new("systemctl")
        .args(["restart", "chrony"])
        .status()
        .expect("Could not restart chrony");

}
