from io import BytesIO
from PIL import Image, ImageOps

def compress_image(raw_bytes: bytes, max_size: int = 1280, quality: int = 85) -> bytes:
    image = Image.open(BytesIO(raw_bytes))
    image = ImageOps.exif_transpose(image)
    image.thumbnail((max_size, max_size))

    if image.mode != 'RGB':
        image = image.convert('RGB')

    output = BytesIO()
    image.save(output, format='JPEG', quality=quality, optimize=True)
    return output.getvalue()