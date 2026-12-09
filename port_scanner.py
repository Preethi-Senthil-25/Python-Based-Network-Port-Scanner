
import socket
import datetime
import sys


def scan_port(target_ip, port, timeout=1):
    
   # Checks whether a TCP port is open or closed.
    

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        result = sock.connect_ex((target_ip, port))

        if result == 0:
            status = "OPEN"
        else:
            status = "CLOSED"

        sock.close()
        return status

    except socket.timeout:
        return "FILTERED / TIMEOUT"

    except OSError:
        return "ERROR"


def scan_network(target, start_port, end_port):
    
   # Scans a specified range of TCP ports.
    

    try:
        target_ip = socket.gethostbyname(target)

    except socket.gaierror:
        print("\nError: Unable to resolve hostname.")
        return

    print("\n" + "=" * 55)
    print("          PYTHON NETWORK PORT SCANNER")
    print("=" * 55)

    print(f"Target Host : {target}")
    print(f"Target IP   : {target_ip}")
    print(f"Start Port  : {start_port}")
    print(f"End Port    : {end_port}")
    print(f"Scan Started: {datetime.datetime.now()}")
    print("-" * 55)

    open_ports = []
    closed_ports = []
    other_ports = []

    for port in range(start_port, end_port + 1):

        status = scan_port(target_ip, port)

        print(f"Port {port:<6} : {status}")

        if status == "OPEN":
            open_ports.append(port)

        elif status == "CLOSED":
            closed_ports.append(port)

        else:
            other_ports.append(port)

    print("\n" + "=" * 55)
    print("                 SCAN SUMMARY")
    print("=" * 55)

    print(f"Total Ports Scanned : {end_port - start_port + 1}")
    print(f"Open Ports          : {len(open_ports)}")
    print(f"Closed Ports        : {len(closed_ports)}")
    print(f"Other Results       : {len(other_ports)}")

    if open_ports:
        print("\nOpen Ports Found:")
        for port in open_ports:
            print(f"  - Port {port}")

    else:
        print("\nNo open ports found.")

    print("\nScan Completed:", datetime.datetime.now())
    print("=" * 55)


def main():

    print("\nWelcome to Python Network Port Scanner")
    print("--------------------------------------")

    target = input("Enter target IP or hostname: ").strip()

    # Restrict scanning to localhost for this beginner project.
    try:
        target_ip = socket.gethostbyname(target)

    except socket.gaierror:
        print("Invalid hostname or IP address.")
        return

    try:
        is_loopback = ipaddress_is_loopback(target_ip)

        if not is_loopback:
            print("For safety, this version scans localhost only.")
            print("Use 127.0.0.1 or localhost.")
            return

        start_port = int(input("Enter starting port (1-65535): "))
        end_port = int(input("Enter ending port (1-65535): "))

        if not (1 <= start_port <= 65535):
            print("Invalid starting port.")
            return

        if not (1 <= end_port <= 65535):
            print("Invalid ending port.")
            return

        if start_port > end_port:
            print("Starting port cannot exceed ending port.")
            return

        scan_network(target, start_port, end_port)

    except ValueError:
        print("Please enter valid numeric port numbers.")


def ipaddress_is_loopback(ip):
    
    #Checks whether an IP address belongs to localhost.
  
    import ipaddress
    return ipaddress.ip_address(ip).is_loopback


if __name__ == "__main__":
    main()
