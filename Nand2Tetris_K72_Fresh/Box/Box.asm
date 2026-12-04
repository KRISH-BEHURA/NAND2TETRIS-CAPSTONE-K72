// Nand2Tetris Capstone: Make the Computer Draw a Box
// Roll number suffix: 72, therefore K = 72
// Starts at screen row 72, draws 20 rows, width 16 pixels.
// Screen address = SCREEN + (32 * 72) = 18688.
// Hold any key to draw the box; release the key to clear it.

(LOOP)
@KBD
D=M
@DRAW
D;JGT
@CLEAR
0;JMP

(DRAW)
@18688
D=A
@ROWPTR
M=D
@20
D=A
@COUNT
M=D

(DRAW_LOOP)
@ROWPTR
A=M
M=-1
@32
D=A
@ROWPTR
M=D+M
@COUNT
MD=M-1
@DRAW_LOOP
D;JGT
@LOOP
0;JMP

(CLEAR)
@18688
D=A
@ROWPTR
M=D
@20
D=A
@COUNT
M=D

(CLEAR_LOOP)
@ROWPTR
A=M
M=0
@32
D=A
@ROWPTR
M=D+M
@COUNT
MD=M-1
@CLEAR_LOOP
D;JGT
@LOOP
0;JMP
