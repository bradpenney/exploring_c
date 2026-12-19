"""Figure for docs/hello_world.md: what compiling and running hello.c produces.

Structure: a fork at the compiler (executable, or an error and no executable when
the header is missing) and a fork at run time (standard output vs exit status).
Every string shown was produced by running the commands on GCC 16.2 (2026-12-19):
the error line is GCC's own message, the output and the exit status are real.

Run: python3 illustrations/hello_world.py
"""

import pathlib

from kit import arrow, card, code, curve, BLUE
from style3d import (AMBER, AMBER_LIGHT, GREEN, MUTED, RED, SLATE, TEXT, box3d,
                     common_defs, panel, pill, render_all, svg, text)

W, H = 960, 430


def run_fork():
    p = [common_defs()]
    # --- source file -------------------------------------------------------
    p.append(panel(24, 70, 236, 214))
    p.append(text(142, 98, "hello.c", 17, AMBER_LIGHT, weight="bold"))
    src = ["#include <stdio.h>", "", "int main(void) {", '  printf("hello,', '     world\\n");', "  return 0;", "}"]
    for i, line in enumerate(src):
        p.append(code(42, 128 + i * 21, line, TEXT if line else MUTED, 13, anchor="start"))
    p.append(text(142, 306, "source code (text)", 13, MUTED))

    # --- compiler ----------------------------------------------------------
    p += box3d(318, 214, 150, 46, 86, "#b7791f")
    p.append(code(393, 172, "gcc", "#1a202c", 22, weight="bold"))
    p.append(text(410, 242, "-std=c23 -Wall", 12, MUTED))
    p.append(text(410, 258, "-Wextra -pedantic", 12, MUTED))
    p.append(arrow(262, 172, 312, 172))

    # failure branch: header missing
    p.append(curve("M393,262 C393,300 393,318 393,334", RED, dash="6 5"))
    p.append(card(250, 340, 300, 70, RED, fill_op=0.12))
    p.append(text(400, 362, "no #include <stdio.h>", 14, RED, weight="bold"))
    p.append(code(400, 382, "error: implicit declaration", RED, 12))
    p.append(code(400, 398, "of function ‘printf’  (no executable)", RED, 12))

    # --- executable --------------------------------------------------------
    p.append(arrow(508, 172, 556, 172))
    p += box3d(562, 214, 120, 40, 86, SLATE)
    p.append(code(622, 176, "hello", AMBER_LIGHT, 20, weight="bold"))
    p.append(text(640, 242, "native executable", 12, MUTED))
    p.append(text(532, 160, "builds", 12, GREEN))

    # --- run: two outputs --------------------------------------------------
    p.append(text(760, 64, "./hello", 15, AMBER_LIGHT, weight="bold"))
    p.append(curve("M712,150 C740,120 750,104 782,96", AMBER))
    p.append(curve("M712,200 C740,236 750,262 782,274", AMBER))
    # stdout
    p.append(panel(788, 66, 150, 76))
    p.append(text(863, 88, "standard output", 13, MUTED))
    p.append(code(863, 118, "hello, world", TEXT, 15, weight="bold"))
    p.append(text(863, 162, "on the terminal", 12, MUTED))
    # exit status
    p.append(panel(788, 244, 150, 76))
    p.append(text(863, 266, "exit status", 13, MUTED))
    p += pill(863, 297, "0", GREEN, wpx=56, size=16, h=32)
    p.append(code(863, 340, "echo $?", AMBER_LIGHT, 13))
    p.append(text(863, 360, "read by scripts,", 12, MUTED))
    p.append(text(863, 376, "make and CI", 12, MUTED))

    p.append(text(W / 2, 32, "From hello.c to a running program: one fork at compile time, two outputs at run time", 16, TEXT, weight="bold"))
    return svg(W, H, "\n".join(p), "Compiling and running hello.c: gcc builds the executable or stops with an error; running it prints text and returns an exit status")


FIGURES = {"compile_and_run.svg": run_fork}

if __name__ == "__main__":
    render_all(FIGURES, pathlib.Path(__file__).resolve().parent.parent / "docs" / "images" / "hello_world")
