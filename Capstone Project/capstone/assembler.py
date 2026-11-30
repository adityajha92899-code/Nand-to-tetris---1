#!/usr/bin/env python3
"""
Hack Assembler for Nand to Tetris Capstone Project
Roll No: 2501010062 (K = 62, K mod 3 = 2)
Extra feature: Prints a warning if the same label is declared more than once.
"""

import os
import sys


class HackAssembler:
    DEST_CODES = {
        "": "000",
        "M": "001",
        "D": "010",
        "MD": "011",
        "A": "100",
        "AM": "101",
        "AD": "110",
        "AMD": "111",
    }

    JUMP_CODES = {
        "": "000",
        "JGT": "001",
        "JEQ": "010",
        "JGE": "011",
        "JLT": "100",
        "JNE": "101",
        "JLE": "110",
        "JMP": "111",
    }

    COMP_CODES = {
        "0": "0101010",
        "1": "0111111",
        "-1": "0111010",
        "D": "0001100",
        "A": "0110000",
        "!D": "0001101",
        "!A": "0110001",
        "-D": "0001111",
        "-A": "0110011",
        "D+1": "0011111",
        "A+1": "0110111",
        "D-1": "0001110",
        "A-1": "0110010",
        "D+A": "0000010",
        "D-A": "0010011",
        "A-D": "0000111",
        "D&A": "0000000",
        "D|A": "0010101",
        "M": "1110000",
        "!M": "1110001",
        "-M": "1110011",
        "M+1": "1110111",
        "M-1": "1110010",
        "D+M": "1000010",
        "D-M": "1010011",
        "M-D": "1000111",
        "D&M": "1000000",
        "D|M": "1010101",
    }

    def __init__(self):
        self.symbols = {
            "SP": 0,
            "LCL": 1,
            "ARG": 2,
            "THIS": 3,
            "THAT": 4,
            "SCREEN": 16384,
            "KBD": 24576,
        }
        for idx in range(16):
            self.symbols[f"R{idx}"] = idx

        self.labels_seen = set()
        self.next_ram_addr = 16

    @staticmethod
    def strip_line(raw_line: str) -> str:
        """Remove comments and surrounding whitespace."""
        no_comment = raw_line.split("//", 1)[0]
        return "".join(no_comment.split())

    def first_pass(self, raw_lines: list[str]) -> list[str]:
        """Collect ROM label addresses and warn on duplicate label declarations."""
        instructions = []
        rom_pc = 0

        for line_no, raw_line in enumerate(raw_lines, start=1):
            cleaned = self.strip_line(raw_line)
            if not cleaned:
                continue

            if cleaned.startswith("(") and cleaned.endswith(")"):
                label_name = cleaned[1:-1]
                if label_name in self.labels_seen:
                    print(
                        f"Warning (line {line_no}): Duplicate label '({label_name})' "
                        f"ignored; keeping original ROM address {self.symbols[label_name]}."
                    )
                else:
                    self.labels_seen.add(label_name)
                    self.symbols[label_name] = rom_pc
            else:
                instructions.append(cleaned)
                rom_pc += 1

        return instructions

    def encode_a(self, token: str) -> str:
        """Translate an A-instruction (@value or @symbol) into 16-bit binary."""
        operand = token[1:]
        if operand.isdigit():
            value = int(operand)
        elif operand in self.symbols:
            value = self.symbols[operand]
        else:
            value = self.next_ram_addr
            self.symbols[operand] = value
            self.next_ram_addr += 1
        return f"{value:016b}"

    def encode_c(self, token: str) -> str:
        """Translate a C-instruction (dest=comp;jump) into 16-bit binary."""
        dest = ""
        jump = ""
        body = token

        if "=" in body:
            dest, body = body.split("=", 1)
        if ";" in body:
            body, jump = body.split(";", 1)

        comp_bits = self.COMP_CODES[body]
        dest_bits = self.DEST_CODES[dest]
        jump_bits = self.JUMP_CODES[jump]
        return f"111{comp_bits}{dest_bits}{jump_bits}"

    def second_pass(self, instructions: list[str]) -> list[str]:
        """Translate cleaned instructions into 16-bit Hack machine code."""
        binary_lines = []
        for instr in instructions:
            if instr.startswith("@"):
                binary_lines.append(self.encode_a(instr))
            else:
                binary_lines.append(self.encode_c(instr))
        return binary_lines

    def assemble(self, input_path: str, output_path: str | None = None) -> str:
        with open(input_path, "r", encoding="utf-8") as src:
            raw_lines = src.readlines()

        instructions = self.first_pass(raw_lines)
        machine_code = self.second_pass(instructions)

        if output_path is None:
            stem, _ = os.path.splitext(input_path)
            output_path = f"{stem}.hack"

        with open(output_path, "w", encoding="utf-8") as dst:
            dst.write("\n".join(machine_code) + "\n")

        return output_path


def main() -> None:
    if len(sys.argv) not in (2, 3):
        print("Usage: python3 assembler.py <program.asm> [output.hack]")
        sys.exit(1)

    asm_path = sys.argv[1]
    hack_path = sys.argv[2] if len(sys.argv) == 3 else None

    assembler = HackAssembler()
    out_file = assembler.assemble(asm_path, hack_path)
    print(f"Assembled '{asm_path}' -> '{out_file}'")


if __name__ == "__main__":
    main()
