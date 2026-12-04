# Nand2Tetris-I Capstone Report
**Student:** Krish Behura | **Roll:** 2501420072 | **K:** 72

## Box calculation
Start row=72; height=20 rows; width=16×((72 mod 4)+1)=16 pixels. First screen word=16384+32×72=18688; box covers rows 72–91.

## Part A
CPU.hdl integrates registers, ALU, instruction decode, jump logic and PC. Memory.hdl maps RAM, screen and keyboard. Computer.hdl connects CPU, ROM32K and Memory. Insert genuine screenshots of CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst and ComputerRect.tst. Record actual pass/fail and built-in chips used.

## Part B
Two passes: pass 1 removes comments/blank lines and records labels at ROM addresses; pass 2 converts A/C instructions to 16-bit words. New variables start at RAM address 16. K mod 3=0, so symbols.txt exports predefined symbols, labels and variables with addresses. Insert assembler output screenshots.

## Part C
Box.asm checks KBD. If nonzero, it writes -1 to one word on each of 20 rows; -1 paints 16 pixels black. If no key is pressed, it writes 0 to clear. The pointer advances 32 words per row. Insert a genuine CPU Emulator screenshot with a key pressed.

## Testing
Assembler feature test generated six 16-bit instructions. Fill these only after running them: CPU.tst ___; Memory.tst ___; ComputerAdd.tst ___; ComputerMax.tst ___; ComputerRect.tst ___; CPU Emulator ___.

## Mistake fixed
A screen row has 32 words. To move down one row, add 32 to the address, not 1. The row pointer uses this increment.

## Conclusion
Complete after simulator verification. Do not claim unrun tests passed.
