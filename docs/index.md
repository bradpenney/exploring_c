---
date: "2025-09-10 21:33"
title: "Memory, Pointers, and Systems Programming"
description: "Modern C (C23) from first principles: compiling, pointers, memory, and how C programs talk to the operating system, with every example compiled and run."
---

<img src="images/exploring_c.png" alt="Exploring C" class="img-responsive-right" width="300">

# Welcome to Exploring C

C is the language underneath operating systems, compilers, language runtimes and most embedded firmware. Its abstractions sit close to the hardware, so learning C means learning what memory, pointers and system calls actually are, rather than what a higher-level language hides.

This site works through modern C (the C23 standard) from first principles, with every example compiled with strict warnings and run before it's published.

## Topics to Explore

The site starts with a single article and grows from there:

- **[Hello World](hello_world.md)** — the smallest complete program: headers, `main`, compiling with `gcc`, and the exit status a program hands back to the shell.

Planned topics *(in progress)* will cover the compilation process, pointers, the stack and the heap, memory management with `malloc` and `free`, structs and unions, and the system calls C uses to talk to the operating system, with examples drawn from Linux.

## Part of the BradPenney.io Network

C is the language underneath a lot of the other sites here: the Linux kernel, most compilers, and a good share of embedded firmware are written in it. This site is part of a family of progressive technical learning resources:

- [Exploring Linux](https://linux.bradpenney.io) — the operating system written in C, and where C tooling like `gcc` and `gdb` runs
- [Exploring Computer Science](https://cs.bradpenney.io) — the compiler and parser theory behind how C source becomes a running program
- [Exploring Python](https://python.bradpenney.io) — CPython, the reference interpreter, is itself written in C

## Subscribe by RSS

New articles publish straight to the [RSS feed](https://c.bradpenney.io/feed_rss_created.xml) — no algorithm, no email required.

<a href="https://iheartrss.com/"><img src="https://iheartrss.com/iheartrss-dark.svg" alt="I ♥ RSS" width="88" height="31"></a>
