# client.py
import bluetooth

server_mac = "XX:XX:XX:XX:XX:XX"  # replace with Fedora PC's BT MAC
port = 1  # RFCOMM channel (often 1)

sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
sock.connect((server_mac, port))

print("Connected. Type messages:")
while True:
    msg = input("You: ")
    sock.send(msg.encode("utf-8"))
    data = sock.recv(1024)
    print("Server:", data.decode("utf-8"))
