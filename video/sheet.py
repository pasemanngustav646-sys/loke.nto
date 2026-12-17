import sys,glob
from PIL import Image,ImageDraw
fs=sys.argv[2:]; w,h=360,640; cols=min(5,len(fs)); rows=(len(fs)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*h),'white')
for i,f in enumerate(fs):
    im=Image.open(f).resize((w,h)); S.paste(im,((i%cols)*w,(i//cols)*h)); ImageDraw.Draw(S).text(((i%cols)*w+8,(i//cols)*h+8),f.split('_')[-1],fill='red')
S.save(sys.argv[1])
