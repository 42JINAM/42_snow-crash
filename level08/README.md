# Level 08

### Enumeration

As usual, we start by enumerating the files in the current user root directory.
We can see a binary named `level08`
Let's see further by running `ghidra` and reverse.

```C
int main(int argc, char **argv, char **envp) {
  char buffer[1024];

  if (argc == 1) {
    printf("%s [file to read]\n", argv[1]);
    exit(1);
  }
  char *found = strstr((char *)argv[1], "token");
  if (found != NULL) {
    printf("You may not access \'%s\'\n", argv[1]);
    exit(1);
  }
  int fd = open((char *)argv[1], 0);
  if (fd == -1) {
    printf("Unable to open %s", argv[1]);
    exit(1);
  }
  size_t n = read(fd, buffer, 1024);
  if (n == 0xffffffff) {
    printf("Unable to read fd %d", fd);
    exit(1);
  }
  size_t written = write(1, buffer, n);
  return written;
}
```
this program get argv[1] and compare with 'token'
so if we can open token file with this program, we will get the token. 
we have to find a way to bypass that block

### Exploit

so, we decided to use ln command. 
that command makes soft link. 
`ln -s /home/user/level08/token /tmp/test/lv08`
and we run this program again! 
voilà! 

### Password

The password for `flag08` is `quif5eloekouj29ke0vouxean`
The password for `level09` is `25749xKZ8L7DkSCwJkT9dyv6f`
