"""Gera icon-192.png, icon-512.png e app.ico a partir de frontend/app-icon.svg (símbolo Holy Insanity: corpo Osso e auréola Ouro sobre Preto Relíquia).

Requer Pillow e Playwright (Chromium) apenas na preparação da entrega:
    python tools/generate_icons.py
"""
from io import BytesIO
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1] / 'frontend'
svg = (root / 'app-icon.svg').read_text(encoding='utf-8').replace('<svg ', '<svg width="1024" height="1024" ', 1)
with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    page = browser.new_page(viewport={'width': 1024, 'height': 1024})
    page.set_content(f'<body style="margin:0;background:transparent">{svg}</body>')
    rounded = page.screenshot(omit_background=True)
    square_svg = svg.replace('rx="16"', 'rx="0"', 1)
    page.set_content(f'<body style="margin:0;background:#0E0D0D">{square_svg}</body>')
    square = page.screenshot()
    browser.close()

full = Image.open(BytesIO(square)).convert('RGB')
for size in (192, 512):
    full.resize((size, size), Image.Resampling.LANCZOS).save(root / f'icon-{size}.png')
Image.open(BytesIO(rounded)).convert('RGBA').save(root / 'app.ico', sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
