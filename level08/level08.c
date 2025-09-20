#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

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
