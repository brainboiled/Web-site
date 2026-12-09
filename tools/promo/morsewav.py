import sys, wave, struct, math
C={'A':'.-','B':'-...','C':'-.-.','D':'-..','E':'.','F':'..-.','G':'--.','H':'....','I':'..','J':'.---','K':'-.-','L':'.-..','M':'--','N':'-.','O':'---','P':'.--.','Q':'--.-','R':'.-.','S':'...','T':'-','U':'..-','V':'...-','W':'.--','X':'-..-','Y':'-.--','Z':'--..','0':'-----','1':'.----','2':'..---','3':'...--','4':'....-','5':'.....','6':'-....','7':'--...','8':'---..','9':'----.'}
text, wpm, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
lead=float(sys.argv[4]) if len(sys.argv)>4 else 2.0
sr=48000; u=1.2/wpm; f=float(sys.argv[5]) if len(sys.argv)>5 else 700
smp=[]
def tone(d):
    n=int(d*sr); r=int(0.005*sr*max(1,1))
    for i in range(n):
        a=min(1,i/r,(n-i)/r)*0.6
        smp.append(a*math.sin(2*math.pi*f*i/sr))
def sil(d): smp.extend([0.0]*int(d*sr))
sil(lead)
for wi,w in enumerate(text.split()):
    if wi: sil(7*u)
    for li,ch in enumerate(w):
        if li: sil(3*u)
        for si,s in enumerate(C[ch]):
            if si: sil(u)
            tone(u if s=='.' else 3*u)
sil(30)
with wave.open(out,'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(b''.join(struct.pack('<h',int(x*32767)) for x in smp))
print(len(smp)/sr)
