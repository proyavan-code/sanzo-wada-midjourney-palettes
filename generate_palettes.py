import json
from pathlib import Path
from PIL import Image, ImageDraw

palettes = json.loads(Path('palettes.json').read_text())
out = Path('palettes')
out.mkdir(exist_ok=True)
for filename, colors in palettes.items():
    image = Image.new('RGB', (1024, 256), 'white')
    draw = ImageDraw.Draw(image)
    for index, color in enumerate(colors):
        x0 = round(index * 1024 / len(colors))
        x1 = round((index + 1) * 1024 / len(colors))
        draw.rectangle((x0, 0, x1, 255), fill=color)
    image.save(out / filename)
print(f'Generated {len(palettes)} PNG palettes')
