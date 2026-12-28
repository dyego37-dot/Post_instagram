import torch,sys,time,json,os
from diffusers import StableDiffusionPipeline, DDIMScheduler, AutoencoderKL
from huggingface_hub import hf_hub_download
torch.set_num_threads(2)
vae=AutoencoderKL.from_pretrained('stabilityai/sd-vae-ft-mse',torch_dtype=torch.float32)
p=StableDiffusionPipeline.from_pretrained('SG161222/Realistic_Vision_V5.1_noVAE',vae=vae,torch_dtype=torch.float32,safety_checker=None,requires_safety_checker=False)
p.load_lora_weights(hf_hub_download('ByteDance/Hyper-SD','Hyper-SD15-8steps-CFG-lora.safetensors')); p.fuse_lora(lora_scale=0.125 if False else 1.0)
p.scheduler=DDIMScheduler.from_config(p.scheduler.config,timestep_spacing='trailing')
p.enable_attention_slicing(); p.set_progress_bar_config(disable=True)
NEG='printed shirt, letters on clothes, cartoon, 3d, render, illustration, painting, deformed, bad hands, extra fingers, extra limbs, bad teeth, text, watermark, logo, blurry face, cropped head, nsfw'
for l in json.load(open(sys.argv[1])):
  for s in l['seeds']:
    f=f"{l['nome']}_{s}.png"
    if os.path.exists(f): continue
    t=time.time()
    p(l['p']+', candid professional photo, natural window light, realistic skin texture, 50mm lens, shallow depth of field, head and shoulders portrait',negative_prompt=NEG,width=576,height=704,num_inference_steps=8,guidance_scale=5,generator=torch.Generator().manual_seed(s)).images[0].save(f)
    print(f,round(time.time()-t),flush=True)
