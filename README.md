# Nand2Tetris-I Capstone
## Make the Computer Draw a Box

**Student:** Krish Behura  
**Roll Number:** 2501420072  
**Personal Number:** K = 72  
**Instructor:** Dr. Nainsi Soni

## Project Overview

This project implements the Hack computer architecture, develops a two-pass assembler in Python, and creates a Hack Assembly program that displays a keyboard-controlled black box on the screen.

## Personalised Box Specification

The dimensions and position are calculated using the assignment rules:

| Property | Calculation | Result |
|---|---:|---:|
| Starting row | K | 72 |
| Height | Fixed by assignment | 20 rows |
| Width | 16 × ((K mod 4) + 1) | 16 pixels |
| Starting screen word | 16,384 + (32 × K) | 18,688 |
| Assembler extension | K mod 3 | 0: export symbol table |

The box occupies screen rows 72 through 91. The assembler exports predefined symbols, labels, and variables with their addresses to `symbols.txt`.

## Repository Structure

```text
capstone/
├── PartA/
│   ├── CPU.hdl
│   ├── Memory.hdl
│   └── Computer.hdl
├── PartB/
│   └── assembler.py
├── PartC/
│   ├── Box.asm
│   ├── Box.hack
│   └── symbols.txt
├── tests/
│   ├── AssemblerFeatureTest.asm
│   ├── AssemblerFeatureTest.hack
│   └── AssemblerFeatureTest_symbols.txt
├── screenshots/
│   ├── hardware_tests/
│   ├── assembler_output/
│   └── box_emulator/
├── Report.md
└── Report.pdf
```

## Part A: Hack Computer Implementation

The hardware implementation is organised into three chips:

- **CPU:** instruction decoding, ALU operations, register control, jump logic, and program-counter control.
- **Memory:** memory-mapped RAM, screen, and keyboard interfaces.
- **Computer:** integration of the CPU, ROM32K, and Memory components.

### Hardware Verification

Run the supplied test scripts in the official Nand2Tetris Hardware Simulator.

| Test script | Result |
|---|---|
| `CPU.tst` | To be recorded |
| `Memory.tst` | To be recorded |
| `ComputerAdd.tst` | To be recorded |
| `ComputerMax.tst` | To be recorded |
| `ComputerRect.tst` | To be recorded |

Test output images are organised in `screenshots/hardware_tests/`.

## Part B: Python Assembler

The assembler translates Hack Assembly (`.asm`) instructions into 16-bit Hack machine code (`.hack`) using two passes:

1. **First pass:** removes comments and blank lines, counts ROM instructions, and records label addresses.
2. **Second pass:** translates A-instructions and C-instructions. New variables are assigned RAM addresses beginning at 16.

For this project, the assembler also writes the symbol table to `symbols.txt`, including predefined symbols, labels, and variables.

### Run the Assembler

From the repository root:

```bash
python capstone/PartB/assembler.py capstone/PartC/Box.asm --symbols capstone/PartC/symbols.txt
```

Or from inside the `capstone` directory:

```bash
python PartB/assembler.py PartC/Box.asm --symbols PartC/symbols.txt
```

The generated machine-code file is `PartC/Box.hack`.

## Part C: Keyboard-Controlled Box

`Box.asm` continuously checks the memory-mapped keyboard register (`KBD`).

- When a key is pressed, the program writes `-1` to the selected screen word on each of 20 rows, setting the 16 pixels in that word to black.
- When no key is pressed, the program writes `0` to those screen words, clearing the box.
- The screen pointer advances by 32 words to move to the next row.

Run `PartC/Box.hack` in the official Nand2Tetris CPU Emulator.

## Execution Evidence

Place the corresponding simulator captures in the folders below:

- `screenshots/hardware_tests/`: CPU, Memory, and Computer test results.
- `screenshots/assembler_output/`: assembler execution, generated machine code, and symbol table.
- `screenshots/box_emulator/`: emulator output with the key pressed and, if available, after key release.

The report includes corresponding evidence sections.

## Tools and References

- Nand2Tetris Hardware Simulator
- Nand2Tetris CPU Emulator
- Python 3
- Hack computer architecture and instruction-set specification
