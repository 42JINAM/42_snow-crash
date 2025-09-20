# Level 09

### Enumeration

We found a binary named `level09` and a `token` file.
When we `cat` the `token` file, the first letters are ascii and other ones are binary.
If we use the `level09` binary in order to decode the `token` file with : `./level09 token`
it returns `tpmhr`.

Not interesting, so how do we decode this token ?

### Exploit

When trying with some popular method like casesar cipher, rot13, rot bruteforce or base64,
we don't get anything.

By doing some trial and error, we found a solution where we rotate the character by it's index.
The first character will be shifted by 0, then second 1, etc...

We wrote a script using this theory.

### Password

The password is: `f3iji1ju5yuevaus41q1afiuq`
