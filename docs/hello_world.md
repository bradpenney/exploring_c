---
date: "2025-09-12 09:32"
title: "Hello World in C: Your First Program, Compiled and Run"
description: "Write, compile and run hello world in C with gcc and strict C23 warnings, and see what each line, compiler flag and exit status actually does."
---

# Hello World

Every C program, from a five-line utility to the Linux kernel, has the same outline: headers that declare what the code uses, a `main` function where execution starts, and a compiler that turns the source into a native executable. "Hello, world", the first example in Kernighan and Ritchie's *The C Programming Language* (1978), is the smallest program that shows all three.

This page writes that program, explains each line, compiles it with strict warnings, and shows the exit status it hands back to the shell.

<figure markdown>
![Diagram: hello.c goes into gcc with -std=c23 -Wall -Wextra -pedantic. If the stdio.h include is missing, gcc stops with "error: implicit declaration of function printf" and no executable. Otherwise it builds the native executable hello. Running ./hello produces two things: the text hello, world on standard output, and exit status 0, which echo $? reads.](images/hello_world/compile_and_run.svg){ width="900" }
<figcaption>One fork at compile time (an executable, or an error and nothing to run) and two outputs at run time: the text on the terminal and the exit status the shell keeps.</figcaption>
</figure>

## Installing a Compiler

C source has to be compiled before it runs, so a compiler comes first. The examples use `gcc`; `clang` accepts the same flags. C23 support (`-std=c23`) needs GCC 14 or Clang 18 or later; older compilers spell it `-std=c2x`.

=== ":material-linux: Linux"

    ```bash title="Install a C Compiler on Linux" linenums="1"
    # Debian/Ubuntu: gcc, make and the C library headers
    sudo apt update && sudo apt install build-essential

    # Fedora/RHEL
    sudo dnf install gcc
    ```

=== ":material-apple: macOS"

    ```bash title="Install a C Compiler on macOS" linenums="1"
    xcode-select --install
    ```

    This installs Apple's Command Line Tools. On macOS, `gcc` runs Apple's `clang`, which accepts the same commands.

=== ":material-microsoft-windows: Windows"

    Install a Linux distribution under WSL (Windows Subsystem for Linux), then follow the Debian/Ubuntu instructions inside it.

Check the installed version with `gcc --version`.

## The Program

The whole program is six lines:

``` c title="hello.c" linenums="1"
#include <stdio.h> // (1)!

int main(void) { // (2)!
    printf("hello, world\n"); // (3)!
    return 0; // (4)!
} // (5)!
```

1.  Includes the standard input/output header, which declares `printf`. The `#include` line is handled by the preprocessor, which pastes the header's declarations in before compilation proper begins.
2.  `main` is where execution starts. `int` is its return type, the exit status handed back to the operating system; `(void)` says it takes no arguments.
3.  `printf` writes the string to standard output. `\n` is a newline: without it, the shell prompt appears on the same line as the text.
4.  Returns exit status 0, the convention for success. Since C99, reaching the closing brace of `main` without a `return` also returns 0, but writing it out keeps the intent visible.
5.  Ends the body of `main`.

## Compiling and Running

The compiler turns `hello.c` into an executable file, which then runs like any other program:

```bash title="Compile and Run" linenums="1"
gcc -std=c23 -Wall -Wextra -pedantic -o hello hello.c # (1)!
./hello # (2)!
```

1.  Compiles `hello.c` into an executable named `hello`:
    - `-std=c23` selects C23, the current standard (published as ISO/IEC 9899:2024).
    - `-Wall` enables the common warnings.
    - `-Wextra` adds further warnings that `-Wall` doesn't cover.
    - `-pedantic` warns about anything that isn't strict ISO C, so compiler extensions don't creep in unnoticed.
    - `-o hello` names the output file; without it, the compiler writes `a.out`.
2.  Runs the program. The `./` is needed because the current directory isn't on the shell's `PATH`.

The program prints one line:

```text title="Output"
hello, world
```

![Compiling hello.c with gcc and running the resulting binary, printing "hello, world"](images/terminal/hello_world.gif)

## The Exit Status

The value `main` returns doesn't print anywhere, but the shell keeps it. Right after a command, `$?` holds its exit status:

```bash title="Read the Exit Status" linenums="1"
./hello
echo $?
```

```text title="Output"
hello, world
0
```

Shell scripts, `make` and CI systems all decide whether a step succeeded from this number: 0 means success, anything from 1 to 255 means some kind of failure. [Conditionals](https://linux.bradpenney.io/essentials/bash_conditionals/) on the Linux site shows how a Bash `if` branches on it.

## Practice Problems

??? question "Practice Problem 1: The Missing Header"

    Delete the `#include <stdio.h>` line and compile again with the same command. What happens, and why?

    ??? tip "Solution"

        The compile fails. GCC 16 reports:

        ```text title="Compiler Output"
        hello.c: In function ‘main’:
        hello.c:2:5: error: implicit declaration of function ‘printf’ [-Wimplicit-function-declaration]
            2 |     printf("hello, world\n");
              |     ^~~~~~
        hello.c:1:1: note: include ‘<stdio.h>’ or provide a declaration of ‘printf’
          +++ |+#include <stdio.h>
        ```

        Without the header, the compiler has never seen a declaration of `printf`, so it doesn't know its parameters or return type. Old C compilers guessed and carried on; GCC 14 and later treat this as an error by default, because the guess caused real bugs.

??? question "Practice Problem 2: A Failing Exit Status"

    Change `return 0;` to `return 3;`, recompile, and run `./hello; echo $?`. What prints?

    ??? tip "Solution"

        The program still prints `hello, world`, and `echo $?` prints `3`. The return value of `main` becomes the process's exit status, and any nonzero value tells the shell (or a script, or CI) that the program failed.

??? question "Practice Problem 3: Where Did the Newline Go?"

    Remove the `\n` from the string and run the program. What changes?

    ??? tip "Solution"

        The text prints without a line break, so the shell prompt appears straight after it: `hello, world$`. `printf` prints exactly the characters it's given; the newline is just another character, written as the escape sequence `\n`.

## Key Takeaways

| Concept | What It Means |
|:--------|:--------------|
| **`#include <stdio.h>`** | Declares `printf` and the rest of standard I/O; required before use |
| **`int main(void)`** | Where execution starts; its return value is the exit status |
| **`return 0`** | Success; reaching the end of `main` also returns 0 (since C99) |
| **`gcc -std=c23 -Wall -Wextra -pedantic`** | Compile against the current standard, with strict warnings |
| **`-o hello`** | Name the executable (default `a.out`) |
| **`echo $?`** | Show the exit status of the last command |

## What's Next

- **[How Parsers Work (cs.bradpenney.io)](https://cs.bradpenney.io/efficiency/how_parsers_work/)** — the lexing and parsing the compiler does before it can reject a missing declaration.
- **[Conditionals (linux.bradpenney.io)](https://linux.bradpenney.io/essentials/bash_conditionals/)** — branching in Bash on the exit status a C program returns.

## Further Reading

### Official Documentation

- [GCC Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) - What `-Wall`, `-Wextra` and `-pedantic` each enable.
- [Porting to GCC 14](https://gcc.gnu.org/gcc-14/porting_to.html) - Why implicit function declarations became errors.

### Language Reference

- [cppreference: `printf`](https://en.cppreference.com/w/c/io/fprintf) - Format strings and return values.
- [cppreference: Main function](https://en.cppreference.com/w/c/language/main_function) - The rules for `main`, including the implicit `return 0`.
- [C working draft N3220](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3220.pdf) - A free working draft, essentially C23 with editorial fixes; the published standard is sold by ISO.
