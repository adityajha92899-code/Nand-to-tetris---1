# Nand to Tetris Capstone Project (Roll No. 2501010062, K = 62)

- **Roll Number:** `2501010062`
- **Personal Number (K):** `62`
- **Assembler Extra Feature (`62 mod 3 = 2`):** Prints a warning if the same label is declared more than once.
- **Box Dimensions:** Starts at row `62` (`SCREEN + 32 * 62 = 18368`), `20` rows tall, `48` pixels (`3` words) wide from the left edge.

## Folder Contents

- `CPU.hdl`, `Memory.hdl`, `Computer.hdl` — Hack computer hardware modules (Part A)
- `assembler.py` — Two-pass Hack assembler in Python with duplicate-label warning (Part B)
- `Box.asm`, `Box.hack` — Interactive box program for `K = 62` and its assembled binary (Part C)
- `Add.asm`, `Max.asm`, `Rect.asm`, `Pong.asm`, `DuplicateTest.asm` — Test programs for Part B

## How to Run & Take Screenshots

### Part A — Hardware Simulator Tests
1. Open the Nand2Tetris **Hardware Simulator**.
2. Load `CPU.hdl` and run the official `CPU.tst` script (from your Nand2Tetris `projects/5` folder), then take a screenshot.
3. Load `Memory.hdl` and run the official `Memory.tst` script, then take a screenshot.
4. Load `Computer.hdl` and run `ComputerAdd.tst`, `ComputerMax.tst`, and `ComputerRect.tst`, taking a screenshot of each passing result.

### Part B — Python Assembler
Run the assembler from inside this `capstone/` folder:

```bash
python3 assembler.py Add.asm
python3 assembler.py Max.asm
python3 assembler.py Rect.asm
python3 assembler.py Pong.asm
python3 assembler.py DuplicateTest.asm
```

Running `DuplicateTest.asm` will print a duplicate-label warning for `(LOOP)`.

### Part C — Box Program in CPU Emulator
1. Assemble `Box.asm` using your own assembler:
   ```bash
   python3 assembler.py Box.asm
   ```
2. Open the Nand2Tetris **CPU Emulator**.
3. Load `Box.hack` (`File -> Load Program`).
4. Set **Animate** to `No animation` and **Speed** to `Fast`, then click **Run**.
5. Hold any key on your keyboard (or click the virtual keyboard) — a **48×20 black box** appears at row `62` on the left edge. Take a screenshot while the key is pressed and another after releasing the key.
