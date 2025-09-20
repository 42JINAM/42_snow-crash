# Level 06

### Enumeration

We started by looking in the current folder, and we see a binary and a php file.
By looking at it, we get the following code :
```php
#!/usr/bin/php
<?php
function y($m)
{
    $m = preg_replace("/\./", " x ", $m);
    $m = preg_replace("/@/", " y", $m);
    return $m;
}
function x($y, $z)
{
    $a = file_get_contents($y);
    $a = preg_replace("/(\[x (.*)\])/e", "y(\"\\2\")", $a);
    $a = preg_replace("/\[/", "(", $a);
    $a = preg_replace("/\]/", ")", $a);
    return $a;
}
$r = x($argv[1], $argv[2]);
print $r;

?>

```
### Reverse
In this file we can see a lot of false clues, like the `$argv[2]` or the `y` function.
We noticed something very interesting in the first regex `/(\[x (.*)\])/e`, the `/e` modifier.
The `/e` modifier allows to evaluate PHP code, if we check the current PHP version, it is **5.3.10**,
but we cannot exploit this as it as been fixed later to version `5`, meaning that we cannot exploit this.

So the question is, how can we evaluate code ? Another way is to use the inerpolation in PHP 
like this `{${code_to_be_evaluated}}`.

### Exploit
We exploit the following code with the interpolation, but it is not as easy as we can think.
The interpolation will be first evaluated by the regex interpreter.
The regex `"/(\[x (.*)\])/e"` will match the following string `[x code_to_be_evaluated]` and will take
the second part to be evaluated.

We first tried with `[x {${system("getflag")}}]` but the quote `"` is a big problem as it is already
placed by the replacing string.

So we tried `[x {${system(getflag)}}]` and because the quotes are already placed by the replacing
string, it gives `y("{${system(\"getflag\")}}")`, giving us the result we want.

### Password

Check flag.Here is your token : wiok45aaoguiboiki2tuin6ub
