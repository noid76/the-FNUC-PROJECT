import requests
import socket
import time
import os 

services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP"
}

def scan_port(ip, port):
    try:
        sock = socket.socket()
        sock.settimeout(1)  # timeout 1 saat
        sock.connect((ip, port))
        
       
        try:
            banner = sock.recv(1024).decode().strip()
        except:
            banner = "Tidak ada banner"
        
        # Cari service ikut peta
        service = services.get(port, "Unknown")
        
        print(f"[+] Port {port} open ({service}) → {banner}")
        sock.close()
    except:
        pass  # kalau gagal connect, biarkan
    
def port_scanner(target, start_port, end_port):
    
    print(f"\nScanning {target} from {start_port} to {end_port}...\n")
    print("+======================PORT SCANNING========================+")
    for port in range(start_port, end_port + 1):
        scan_port(target, port)


def clear_terminal():
    if os.name == 'nt':
        _ = os.system('cls')  
    else:
        _ = os.system('clear')      




def ipchecker():
    
    
    
    
    while True:
        try:
            target = input("Please enter an IP (or type 'exit' to quit): ")

            if target.lower() == "exit":
                print("Goodbye!")
                break

            url = f"http://ip-api.com/json/{target}"
            response = requests.get(url)
            data = response.json()

            if data.get("status") == "success":
                for key, value in data.items():
                    print(f"[✔] {key:<20}: {value}")
                    time.sleep(0.5)
            else:
                print("[✘] Invalid IP or domain. Try again.")

        except KeyboardInterrupt:
            print("\nExiting program...")
            break
        except Exception as e:
            print(f"[!] Error: {e}")
            time.sleep(1)


def domain_scanner(domain_name, sub_domnames):
    print('-----------Scanner Started-----------')
    print('----URL after scanning subdomains----')
    print('-------------------------------------')
    
    for subdomain in sub_domnames:
        url = f"https://{subdomain}.{domain_name}"
        try:
            requests.get(url)
            print(f'[+] {url}')
        except requests.ConnectionError:
            pass
    
    print('\n----Scanning Finished----')
    print('-----Scanner Stopped-----')

print("""
  █████▒ ██████  ▒█████    ██████  ██▓ ▄▄▄       ██▓    
▓██   ▒▒██    ▒ ▒██▒  ██▒▒██    ▒ ▓██▒▒████▄    ▓██▒    
▒████ ░░ ▓██▄   ▒██░  ██▒░ ▓██▄   ▒██▒▒██  ▀█▄  ▒██░    
░▓█▒  ░  ▒   ██▒▒██   ██░  ▒   ██▒░██░░██▄▄▄▄██ ▒██░    
░▒█░   ▒██████▒▒░ ████▓▒░▒██████▒▒░██░ ▓█   ▓██▒░██████▒
 ▒ ░   ▒ ▒▓▒ ▒ ░░ ▒░▒░▒░ ▒ ▒▓▒ ▒ ░░▓   ▒▒   ▓▒█░░ ▒░▓  ░
 ░     ░ ░▒  ░ ░  ░ ▒ ▒░ ░ ░▒  ░ ░ ▒ ░  ▒   ▒▒ ░░ ░ ▒  ░
 ░ ░   ░  ░  ░  ░ ░ ░ ▒  ░  ░  ░   ▒ ░  ░   ▒     ░ ░   
             ░      ░ ░        ░   ░        ░  ░    ░  ░
                                                        
""")
def main():
    while True:
        
        print("+=========SUPER FaR1S UNDER c0ntr0l==========+")
        print("please type op-control for tutorial")
        user = input("super@undercover: ").replace(" ", "")
        
        if user.lower() == "sf":
            print("""
░██████████ ░██    ░██ ░██████░██              ░██████   ░██████████
░██         ░██    ░██   ░██  ░██             ░██   ░██  ░██        
░██         ░██    ░██   ░██  ░██            ░██         ░██        
░█████████  ░██    ░██   ░██  ░██             ░████████  ░█████████ 
░██          ░██  ░██    ░██  ░██                    ░██ ░██        
░██           ░██░██     ░██  ░██             ░██   ░██  ░██        
░██████████    ░███    ░██████░██████████      ░██████   ░██        
                                                                    
                                                                    
                                                                    
""")
            
            dom_name = input("Enter the Domain Name: ")
            dom_name = dom_name.replace(" ", "")
            print('\n')
            with open('sublist.txt','r') as file:
                sub_dom = file.read().splitlines()
            domain_scanner(dom_name, sub_dom)
            
        
        elif user.lower() in ["exit", "quit"]:
            break 
        
        elif user.lower() == "op-control":
            print("PR0J3CT FARRIS THE TROUBLE")
            print("[1] subfinder type sf")
            print("[2] port scanner type ps")  
            print("[3] ip checker type ipc")
            print("[4] directory search type dirs")
        elif user.lower() == "ipc":
            ipchecker()
        elif user.lower() == "ps":
            print("""
███╗   ███╗ ██████╗ ██████╗ ███████╗██╗    ██████╗ ███████╗
████╗ ████║██╔═══██╗██╔══██╗██╔════╝██║    ██╔══██╗██╔════╝
██╔████╔██║██║   ██║██████╔╝█████╗  ██║    ██████╔╝███████╗
██║╚██╔╝██║██║   ██║██╔══██╗██╔══╝  ╚═╝    ██╔═══╝ ╚════██║
██║ ╚═╝ ██║╚██████╔╝██║  ██║███████╗██╗    ██║     ███████║
╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝    ╚═╝     ╚══════╝
                                                           
""")
            target_ip = input("please enter ip or domain: ")
            port_scanner(target_ip, 1, 1024)
        elif user.lower() == "cls" or user.lower() == "clear":
            clear_terminal()

if __name__ == '__main__':
    main()
