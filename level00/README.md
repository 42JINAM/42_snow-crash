# Level 00

## Solution

For the first challenge we tried to list all of the files from `flag00` where we have
the **read** rights.

```bash
find / -type f -user flag00 -perm -o+r 2>/dev/null
```

We got these files in the result

```
/usr/sbin/john
/rofs/usr/sbin/john
```

When trying to cat for both file we can see that the content is the same.
If we look closely, we can see that the content as it is in the file is not readable,
we can assume that the password has been encoded in some form, something really easy like ROT13.
We use [cyberchef](https://gchq.github.io/CyberChef/#recipe=ROT13_Brute_Force(true,true,false,100,0,true,'')&input=Y2RpaWRkd3Bnc3d0Z3Q) to try ROTXX decoding, and we can see that ROT11 works well.

## Password

The password is: `nottoohardhere`.
