NAND2TETRIS K=72 ASSEMBLY PACKAGE

Contents:
- assembler.py: two-pass Hack assembler
- Add/Add.asm: computes RAM[0] = 2 + 3
- Max/Max.asm: stores max(R0, R1) in R2
- Rect/Rect.asm: draws a 16-pixel-wide rectangle at the top-left; height is R0
- Box/Box.asm: K=72 capstone box; starts at row 72, 20 rows high, 16 pixels wide; key press draws, release clears
- Pong/Pong.asm: full Pong assembly source

Run in VS Code:
1. Extract this ZIP.
2. Open the extracted Nand2Tetris_K72_Fresh folder in VS Code.
3. Open Terminal > New Terminal.
4. Run these commands from the package root:

   python assembler.py Add/Add.asm
   python assembler.py Max/Max.asm
   python assembler.py Rect/Rect.asm
   python assembler.py Box/Box.asm
   python assembler.py Pong/Pong.asm

If Windows uses the Python launcher, replace python with py.

Each command creates a matching .hack file and a symbols.txt file in that program's folder.
For the Box program, the first screen word is address 18688 = 16384 + 32*72.

Important:
- Add.asm needs no input.
- Max.asm expects values already placed in RAM[0] and RAM[1].
- Rect.asm expects the desired height in RAM[0].
- Pong.asm is a full game program and should be run in the Nand2Tetris CPU Emulator.
- Successful assembly does not by itself prove correct CPU-emulator execution.
