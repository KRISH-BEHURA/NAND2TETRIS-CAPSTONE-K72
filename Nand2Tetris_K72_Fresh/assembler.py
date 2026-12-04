#!/usr/bin/env python3
"""Two-pass Hack assembler for the Nand2Tetris Hack platform."""
from pathlib import Path
import argparse
import sys

DEST = {"": "000", "M": "001", "D": "010", "MD": "011", "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011", "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}
COMP = {
    "0":"0101010", "1":"0111111", "-1":"0111010",
    "D":"0001100", "A":"0110000", "M":"1110000",
    "!D":"0001101", "!A":"0110001", "!M":"1110001",
    "-D":"0001111", "-A":"0110011", "-M":"1110011",
    "D+1":"0011111", "A+1":"0110111", "M+1":"1110111",
    "D-1":"0001110", "A-1":"0110010", "M-1":"1110010",
    "D+A":"0000010", "D+M":"1000010", "D-A":"0010011", "D-M":"1010011",
    "A-D":"0000111", "M-D":"1000111", "D&A":"0000000", "D&M":"1000000",
    "D|A":"0010101", "D|M":"1010101",
}
PREDEFINED = {"SP":0,"LCL":1,"ARG":2,"THIS":3,"THAT":4,"SCREEN":16384,"KBD":24576}
PREDEFINED.update({f"R{i}":i for i in range(16)})

class AssemblyError(Exception):
    pass

def clean_lines(path):
    result = []
    for lineno, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        if line:
            result.append((lineno, line))
    return result

def valid_symbol(token):
    return bool(token) and (token[0].isalpha() or token[0] in "_.$:") and all(
        c.isalnum() or c in "_.$:" for c in token
    )

def assemble(path):
    lines = clean_lines(path)
    symbols = dict(PREDEFINED)
    rom = 0

    # Pass 1: resolve labels.
    for lineno, line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1].strip()
            if not valid_symbol(label):
                raise AssemblyError(f"{path}:{lineno}: invalid label {label!r}")
            if label in symbols:
                raise AssemblyError(f"{path}:{lineno}: duplicate/predefined label {label}")
            symbols[label] = rom
        else:
            rom += 1
            if rom > 32768:
                raise AssemblyError(f"{path}: program exceeds 32K instructions")

    # Pass 2: translate instructions and allocate variables from RAM[16].
    next_var = 16
    machine = []
    for lineno, line in lines:
        if line.startswith("(") and line.endswith(")"):
            continue
        if line.startswith("@"):
            token = line[1:].strip()
            if not token:
                raise AssemblyError(f"{path}:{lineno}: empty A-instruction")
            if token.isdecimal():
                value = int(token)
            else:
                if not valid_symbol(token):
                    raise AssemblyError(f"{path}:{lineno}: invalid symbol {token!r}")
                if token not in symbols:
                    if next_var > 16383:
                        raise AssemblyError(f"{path}:{lineno}: variable RAM space exhausted")
                    symbols[token] = next_var
                    next_var += 1
                value = symbols[token]
            if not 0 <= value <= 32767:
                raise AssemblyError(f"{path}:{lineno}: A-instruction value out of range: {value}")
            machine.append(f"{value:016b}")
            continue

        if line.count("=") > 1 or line.count(";") > 1:
            raise AssemblyError(f"{path}:{lineno}: malformed C-instruction {line!r}")
        if ";" in line:
            left, jump = line.split(";", 1)
            jump = jump.strip()
        else:
            left, jump = line, ""
        if "=" in left:
            dest, comp = left.split("=", 1)
            dest, comp = dest.strip(), comp.strip()
        else:
            dest, comp = "", left.strip()

        if any(ch not in "ADM" for ch in dest) or len(set(dest)) != len(dest):
            raise AssemblyError(f"{path}:{lineno}: invalid dest {dest!r}")
        if comp not in COMP:
            raise AssemblyError(f"{path}:{lineno}: invalid comp {comp!r}")
        if jump not in JUMP:
            raise AssemblyError(f"{path}:{lineno}: invalid jump {jump!r}")
        dest_bits = f"{(4 if 'A' in dest else 0) + (2 if 'D' in dest else 0) + (1 if 'M' in dest else 0):03b}"
        machine.append("111" + COMP[comp] + dest_bits + JUMP[jump])

    return machine, symbols

def main():
    parser = argparse.ArgumentParser(description="Assemble Hack .asm files into .hack machine code.")
    parser.add_argument("files", nargs="+", help="one or more .asm files")
    parser.add_argument("--symbols", help="optional symbol-table output path (use with one input file)")
    args = parser.parse_args()

    if args.symbols and len(args.files) != 1:
        parser.error("--symbols can only be used with one input file")

    failed = False
    for filename in args.files:
        source = Path(filename)
        if not source.is_file():
            print(f"ERROR: file not found: {source}", file=sys.stderr)
            failed = True
            continue
        try:
            code, symbols = assemble(source)
            hack_path = source.with_suffix(".hack")
            symbols_path = Path(args.symbols) if args.symbols else source.with_name("symbols.txt")
            hack_path.write_text("\n".join(code) + "\n", encoding="ascii")
            symbols_path.write_text(
                "\n".join(f"{name} = {address}" for name, address in
                          sorted(symbols.items(), key=lambda item: (item[1], item[0]))) + "\n",
                encoding="utf-8"
            )
            print(f"OK: {source} -> {hack_path} ({len(code)} instructions); symbols -> {symbols_path}")
        except (AssemblyError, OSError) as error:
            print(f"ERROR: {error}", file=sys.stderr)
            failed = True
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
