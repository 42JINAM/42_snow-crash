from struct import pack
from scapy.all import rdpcap, TCP, IP, Raw

DEL_CHAR = 127

packets = rdpcap("level02.pcap")

data_chunks = []

for packet in packets:
    if packet.haslayer(TCP) and packet.haslayer(IP):
        tcp = packet[TCP]
        ip = packet[IP]


        if ip.src == "59.233.235.218" and (tcp.flags & 0x18) == 0x18:
            # If the packet contains data
            if packet.haslayer(Raw):
                seq = tcp.seq
                payload = packet[Raw].load
                if len(payload) == 1:
                    # print(payload)
                    data_chunks.append((seq, payload))

            
data_chunks.sort(key=lambda x: x[0])

reconstructed_data = b''.join(chunk[1] for chunk in data_chunks)

password = []

for c in reconstructed_data:
    if c == DEL_CHAR:
        password.pop()
    else:
        password.append(chr(c))

password = "".join(password)
print(password)
