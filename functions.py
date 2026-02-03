# ----- КАПЧА -----
from PIL import Image
from io import BytesIO
from pathlib import Path
from captcha.image import ImageCaptcha
import asyncio
import uuid
import os


async def captcha_test():
    file_name = uuid.uuid4()
    if os.path.exists('/mnt/d'):
        base_path = Path('/mnt/d/.../images')
    else:
        base_path = Path('D:/.../images')
    save_path = base_path / f'{file_name}.png'
    save_path.parent.mkdir(parents=True, exist_ok=True) 
    
    value_captcha = str(uuid.uuid4()).replace('-', '')[:5]

    captcha = ImageCaptcha()
    data: BytesIO = captcha.generate(value_captcha)
    data.seek(0)

    def sync_save():
        img = Image.open(data)
        img.save(str(save_path), 'PNG')
        img.close()
    await asyncio.to_thread(sync_save)
    
    data.close()

    return (save_path, value_captcha)


path, value = asyncio.run(captcha_test())
#path, value = await captcha_test()
    
path.unlink()
