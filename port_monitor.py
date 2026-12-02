import socket
 
def check_port(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2)
 
            result = s.connect_ex((host, port))
 
            if result == 0:
                print(f"✅ Port {port} is OPEN on {host}")
            else:
                print(f"❌ Port {port} is CLOSED on {host}")
 
    except socket.gaierror:
        print("Invalid host address.")
    except Exception as e:
        print("Error:", e)
 
def main():
    print("=== Port Status Checker ===")
 
    host = input("Enter Host/IP Address: ")
    port = int(input("Enter Port Number: "))
 
    check_port(host, port)
 
if __name__ == "__main__":
    main()
