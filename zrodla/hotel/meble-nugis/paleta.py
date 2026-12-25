# próbnik barw 8x8: rzędy 0-2 jak w holu, 3-5 nowe (świat Nugis). Numer = rząd*8+kolumna
from PIL import Image
i=Image.open('/tmp/claude-0/s/111232509825/scratchpad/hol2/t/kolory.png').convert('RGB'); s=i.width//8
N='f7f1e4 e4d6bc cdb48a 96523c b87050 3a4668 6d86ac a9bcd2 d9a955 b98a3c 8a9a78 5f7560 b9c4a8 d8c9b8 c98242 3a2a26 f3efe8 c9c4bd 8f8c92 5a5666 6b2430 a24048 f1ebdc b9d3dc'.split()
for k,h in enumerate(N):
    c=tuple(int(h[j:j+2],16) for j in (0,2,4)); k+=24; i.paste(c,((k%8)*s,(k//8)*s,(k%8+1)*s,(k//8+1)*s))
i.save('t/kolory.png')
