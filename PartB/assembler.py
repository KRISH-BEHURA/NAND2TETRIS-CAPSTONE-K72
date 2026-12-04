#!/usr/bin/env python3
"""Two-pass Hack assembler. K=72 extra feature: export symbols.txt."""
import argparse,re
from pathlib import Path
DEST={"":"000","M":"001","D":"010","MD":"011","A":"100","AM":"101","AD":"110","AMD":"111"}
JUMP={"":"000","JGT":"001","JEQ":"010","JGE":"011","JLT":"100","JNE":"101","JLE":"110","JMP":"111"}
COMP={"0":"0101010","1":"0111111","-1":"0111010","D":"0001100","A":"0110000","M":"1110000","!D":"0001101","!A":"0110001","!M":"1110001","-D":"0001111","-A":"0110011","-M":"1110011","D+1":"0011111","A+1":"0110111","M+1":"1110111","D-1":"0001110","A-1":"0110010","M-1":"1110010","D+A":"0000010","D+M":"1000010","D-A":"0010011","D-M":"1010011","A-D":"0000111","M-D":"1000111","D&A":"0000000","D&M":"1000000","D|A":"0010101","D|M":"1010101"}
PRE={"SP":0,"LCL":1,"ARG":2,"THIS":3,"THAT":4,"SCREEN":16384,"KBD":24576}; PRE.update({f"R{i}":i for i in range(16)})
SYM=re.compile(r"^[A-Za-z_.$:][\w.$:]*$")
def assemble(src):
    lines=[(n,re.sub(r"\s+","",s.split("//")[0].strip())) for n,s in enumerate(src.splitlines(),1) if s.split("//")[0].strip()]
    symbols=dict(PRE); inst=[]; warnings=[]; pc=0
    for n,line in lines:
        if line.startswith("(") and line.endswith(")"):
            label=line[1:-1]
            if not SYM.fullmatch(label): raise ValueError(f"Line {n}: invalid label")
            if label in symbols: warnings.append(f"Line {n}: duplicate label {label} ignored")
            else: symbols[label]=pc
        else: inst.append((n,line)); pc+=1
    var=16; machine=[]
    for n,line in inst:
        if line.startswith("@"):
            s=line[1:]
            if not s: raise ValueError(f"Line {n}: empty A-instruction")
            if s.isdigit(): value=int(s)
            else:
                if not SYM.fullmatch(s): raise ValueError(f"Line {n}: invalid symbol {s}")
                if s not in symbols: symbols[s]=var; var+=1
                value=symbols[s]
            if not 0<=value<=32767: raise ValueError(f"Line {n}: A-value out of range")
            machine.append(f"0{value:015b}")
        else:
            if line.count("=")>1 or line.count(";")>1: raise ValueError(f"Line {n}: invalid C-instruction")
            dest,rest=line.split("=",1) if "=" in line else ("",line)
            comp,jump=rest.split(";",1) if ";" in rest else (rest,"")
            if dest not in DEST: raise ValueError(f"Line {n}: invalid dest {dest}")
            if comp not in COMP: raise ValueError(f"Line {n}: invalid comp {comp}")
            if jump not in JUMP: raise ValueError(f"Line {n}: invalid jump {jump}")
            machine.append("111"+COMP[comp]+DEST[dest]+JUMP[jump])
    return machine,symbols,warnings
def save_symbols(symbols,path):
    Path(path).write_text("symbol,address\n"+"".join(f"{k},{v}\n" for k,v in sorted(symbols.items())))
def main():
    p=argparse.ArgumentParser(); p.add_argument("input"); p.add_argument("-o","--output"); p.add_argument("--symbols",default="symbols.txt"); a=p.parse_args()
    src=Path(a.input); dst=Path(a.output) if a.output else src.with_suffix(".hack")
    code,syms,warns=assemble(src.read_text()); dst.write_text("\n".join(code)+"\n"); save_symbols(syms,a.symbols)
    print(f"SUCCESS: {len(code)} instructions assembled"); print(f"Machine code: {dst}"); print(f"Symbol table: {a.symbols}")
    for w in warns: print("WARNING:",w)
if __name__=="__main__": main()
