// Nand to Tetris Capstone - Part C: Interactive Box
// Roll No: 2501010062 | K = 62
// Box spec:
//   - Top row: K = 62 (address = SCREEN + 32 * 62 = 16384 + 1984 = 18368)
//   - Height : 20 rows (rows 62 to 81)
//   - Width  : 16 * ((62 mod 4) + 1) = 48 pixels = 3 words from left edge

(MAIN_LOOP)
    @KBD
    D=M
    @KEY_DOWN
    D;JNE               // If any key is pressed (KBD != 0), draw black box

    @color
    M=0                 // Key released: fill value = 0 (white)
    @PREPARE_DRAW
    0;JMP

(KEY_DOWN)
    @color
    M=-1                // Key pressed: fill value = -1 (16 black pixels)

(PREPARE_DRAW)
    @18368              // SCREEN (16384) + 32 * 62
    D=A
    @rowBase
    M=D

    @20                 // Box height = 20 rows
    D=A
    @rowsLeft
    M=D

(ROW_LOOP)
    @rowBase
    D=M
    @pixelPtr
    M=D

    @3                  // Box width = 3 words (48 pixels)
    D=A
    @wordsLeft
    M=D

(COL_LOOP)
    @color
    D=M
    @pixelPtr
    A=M
    M=D                 // Write 16 pixels to screen word

    @pixelPtr
    M=M+1               // Advance to next word in current row

    @wordsLeft
    MD=M-1
    @COL_LOOP
    D;JGT               // Repeat for remaining words in this row

    @rowBase
    D=M
    @32                 // Move down 1 row (+32 words)
    D=D+A
    @rowBase
    M=D

    @rowsLeft
    MD=M-1
    @ROW_LOOP
    D;JGT               // Repeat for remaining rows

    @MAIN_LOOP
    0;JMP               // Poll keyboard again
