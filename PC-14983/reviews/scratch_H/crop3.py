from PIL import Image
D='reviews/v5/'; O='reviews/scratch_H/'
im=Image.open(D+'prop5.png').convert('RGB')
im.crop((190,130,720,560)).resize((1590,1290),Image.LANCZOS).save(O+'fig3_tl.png')
im.crop((190,500,720,900)).resize((1590,1200),Image.LANCZOS).save(O+'fig3_bl.png')
im.crop((640,430,1200,840)).resize((1680,1230),Image.LANCZOS).save(O+'fig3_br.png')
im.crop((900,130,1520,520)).resize((1550,975),Image.LANCZOS).save(O+'fig3_tr.png')
