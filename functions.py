# ----- КАПЧА -----
from PIL import Image
from io import BytesIO
from captcha.image import ImageCaptcha
import asyncio

async def captcha_test():
    captcha = ImageCaptcha()
    data: BytesIO = captcha.generate('AB54fddCD')

    loop = asyncio.get_event_loop()

    def sync_save():
        img = Image.open(data)
        img.save('captchae.png', 'PNG')
    await loop.run_in_executor(None, sync_save)

asyncio.run(captcha_test())
#await captcha_test()
