# Level 02

1. We copy the content of pcap because we don't have right to read it from
another user. `cat level02.pcap > /tmp/level02.pcap`.
2. We copy the pcap file in local to analyze it with python and scapy `scp -P 54242 level02@localhost:/tmp/level02.pcap ./level02`
3. We found a password `ft_wandrNDRelL0L`.
4. Between the letters, we found there are multiple DEL character.
5. it means the user press del key.
6. so we removed some words, where we found DEL.

Note :
The password is transmitted by the **source** at address `59.223.235.218`, every packet from
this source with the `PSH/ACK` contains a 1 byte payload containing every byte of the password.
Some of the byte in the password contains the `DEL` character, meaning that every time we encounter
this character we have to delete the previous character in the buffer.
That is how we are able to reconstruct the password.

## Password

The password is: `ft_waNDReL0L`
