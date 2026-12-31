from PIL import Image
D='reviews/v5/'; O='reviews/scratch_H/'
im=Image.open(D+'lemma4.png'); print(im.size, im.mode)
im2=Image.open(D+'prop5.png'); print(im2.size, im2.mode)
im=im.convert('RGB')
im.crop((60,120,460,420)).resize((1600,1200),Image.LANCZOS).save(O+'fig2a_p.png')
im.crop((540,120,900,420)).resize((1440,1200),Image.LANCZOS).save(O+'fig2a_q.png')
im.crop((980,120,1360,420)).resize((1520,1200),Image.LANCZOS).save(O+'fig2b_p.png')
im.crop((1480,120,1880,420)).resize((1600,1200),Image.LANCZOS).save(O+'fig2b_q.png')
