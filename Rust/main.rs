//use std::io;
use std::process::Command;

fn main() {
    //get proxy IP
    /*println!("Proxy IP");
    
    let mut ip = String::new();
    io::stdin()
        .read_line(&mut ip)
        .expect("Failed input");
    
    //get port
    println!("Proxy port");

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

    println!("Proxy configured: {}", proxy); */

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

}
