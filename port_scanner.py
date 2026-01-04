import socket

target = input("Enter target IP or hostname: ")
start_port = 1
end_port = 1024

print("\nScanning started...\n")

for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(1)

    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is OPEN")

    s.close()

print("\nScan completed.")
