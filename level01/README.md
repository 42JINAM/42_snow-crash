# Level 01

## Solution

For this challenge, we tried different enumerations in order to
find hints about the challenge, one of our basic test is searching
in the `/etc/passwd` file.

When we `cat /etc/passwd` we see that there is this password `42hDRfypTqqnw` that seems in plaintext. We tried to decode it with few basic methods like **rot13**, **reverse** and then **rot13** but it wasn't successful.

We then think about the fact that the password is maybe encrypted with `bcrypt`
or another method. For this purpose, we tried to crack the password with
[John The Ripper](https://www.openwall.com/john/).

download wordlist: `wget
https://github.com/brannondorsey/naive-hashcat/releases/download/data/rockyou.txt`

Firs thing to do is craking the password `echo "42hDRfypTqqnw" > hash.txt ; john --wordlist=rockyou.txt
--format=descrypt hash.txt` then we can read the result `john --format=descrypt
--show hash.txt`.


## Password

The password is: `abcdefg`
