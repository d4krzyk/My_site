import numpy as np; from PIL import Image
# czyste lustro: spokojne przejście od jasnej góry do ciemniejszego dołu, bez malowanych smug (odbicie dodaje podgląd)
y=np.linspace(0,1,128)[:,None,None]; a=np.array([206,216,214.]); b=np.array([150,164,166.]); Image.fromarray(np.broadcast_to((a*(1-y)+b*y),(128,128,3)).astype(np.uint8)).save('t/p-lustro.png')
