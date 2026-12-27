"""Number base conversion for bases 2..36."""
DIGITS="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def to_base(n,base):
    if not 2<=base<=36: raise ValueError("base 2..36")
    if n==0: return "0"
    sign="-" if n<0 else ""; n=abs(n); out=""
    while n: out=DIGITS[n%base]+out; n//=base
    return sign+out
def from_base(s,base):
    return int(s,base)
def fraction_to_base(x,base,places=12):
    whole=int(x); frac=x-whole; out=to_base(whole,base)+"."
    for _ in range(places):
        frac*=base; d=int(frac); out+=DIGITS[d]; frac-=d
        if frac<1e-12: break
    return out.rstrip("0").rstrip(".") if "." in out else out
def twos_complement(n,bits):
    return to_base(n % (1<<bits),2).rjust(bits,"0")
def from_twos(s):
    v=int(s,2); return v-(1<<len(s)) if s[0]=="1" else v
def palindromic_bases(n,max_base=36):
    return [b for b in range(2,max_base+1) if (s:=to_base(n,b))==s[::-1] and len(s)>1]

if __name__=="__main__":
    n=2026
    for b in [2,8,10,16,36]: print(f"{n} in base {b}: {to_base(n,b)}")
    print("FF16 =",from_base("FF",16),"| 1011012 =",from_base("101101",2))
    print("0.1 decimal in binary:",fraction_to_base(0.1,2,16))
    print("3.14159 in hex:",fraction_to_base(3.14159,16,8))
    for v in [42,-42,-1]: s=twos_complement(v,8); print(f"{v} as 8-bit two's complement: {s} -> back {from_twos(s)}")
    a,b=0b1100,0b1010; print(f"{a:04b} AND {b:04b} = {a&b:04b}, OR = {a|b:04b}, XOR = {a^b:04b}")
    print("585 palindromic in bases:",palindromic_bases(585))
