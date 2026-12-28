import cv2,numpy as np,torch,glob,re,shutil,os
from huggingface_hub import hf_hub_download
from spandrel import ModelLoader
B='/home/claude/post_instagram/fotos_autozap/'
torch.set_num_threads(2)
m=ModelLoader().load_from_file(hf_hub_download('ai-forever/Real-ESRGAN','RealESRGAN_x2.pth')).eval()
def up(im):
    t=torch.from_numpy(im[:,:,::-1].copy()).permute(2,0,1)[None].float()/255
    with torch.no_grad(): o=m.model(t)
    return (o[0].permute(1,2,0).clamp(0,1).numpy()*255).round().astype(np.uint8)[:,:,::-1].copy()
box={'podologo':[(312,350,424,396)],'fisioterapeuta':[(326,404,360,442)],'nutricionista-esportivo':[(336,366,366,402)],'nutricionista-clinico':[(290,366,380,396)]}
for f in sorted(glob.glob('*_*.png')):
    n,s=re.match(r'(.+)_(\d+)\.png',f).groups()
    if (n,s) in [('personal-trainer','7'),('maquiador','7'),('dentista','2')]: continue
    out=B+{'dentista-mulher':'dentista-2'}.get(n,n)+'.jpg'
    im=cv2.imread(f)
    for x0,y0,x1,y1 in box.get(n,[]):
        mk=np.zeros(im.shape[:2],np.uint8); mk[y0:y1,x0:x1]=255; im=cv2.inpaint(im,mk,5,cv2.INPAINT_TELEA)
    if n=='pet-shop': im=im[0:470,66:462]
    o=up(im)
    if n=='pet-shop': o=up(o)
    h,w=o.shape[:2]
    if w>1200: o=cv2.resize(o,(1152,round(h*1152/w)),interpolation=cv2.INTER_AREA)
    cv2.imwrite(out,o,[cv2.IMWRITE_JPEG_QUALITY,92]); print(out,o.shape,flush=True)
