import os
import math
from PIL import Image, ImageDraw, ImageFilter

def create_backgrounds(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    width, height = 1920, 1080

    # 1. Title Slide Background
    img_title = Image.new("RGB", (width, height), (10, 15, 29))
    draw_t = ImageDraw.Draw(img_title)

    # Vertical gradient from (12, 18, 34) to (6, 9, 18)
    for y in range(height):
        factor = y / height
        r = int(14 * (1 - factor) + 7 * factor)
        g = int(22 * (1 - factor) + 11 * factor)
        b = int(40 * (1 - factor) + 20 * factor)
        draw_t.line([(0, y), (width, y)], fill=(r, g, b))

    # Ambient radial glow in top right
    glow_overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw_glow = ImageDraw.Draw(glow_overlay)
    
    # Gold ambient glow top right (1500, 200)
    center_x, center_y = 1550, 150
    max_radius = 650
    for r in range(max_radius, 0, -10):
        alpha = int(32 * (1 - r / max_radius)**2)
        # Gold #D6A85F -> (214, 168, 95)
        draw_glow.ellipse(
            [center_x - r, center_y - r, center_x + r, center_y + r],
            fill=(214, 168, 95, alpha)
        )
    
    # Secondary subtle blue glow bottom left (200, 900)
    center_x2, center_y2 = 200, 950
    max_radius2 = 500
    for r in range(max_radius2, 0, -10):
        alpha = int(24 * (1 - r / max_radius2)**2)
        draw_glow.ellipse(
            [center_x2 - r, center_y2 - r, center_x2 + r, center_y2 + r],
            fill=(56, 189, 248, alpha)
        )

    # Subtle tech grid lines
    grid_overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw_grid = ImageDraw.Draw(grid_overlay)
    grid_spacing = 60
    for x in range(0, width, grid_spacing):
        draw_grid.line([(x, 0), (x, height)], fill=(255, 255, 255, 6), width=1)
    for y in range(0, height, grid_spacing):
        draw_grid.line([(0, y), (width, y)], fill=(255, 255, 255, 6), width=1)

    # Tiny grid intersection dots
    for x in range(0, width, grid_spacing * 2):
        for y in range(0, height, grid_spacing * 2):
            draw_grid.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(214, 168, 95, 30))

    # Composite title
    img_title = Image.alpha_composite(img_title.convert("RGBA"), glow_overlay)
    img_title = Image.alpha_composite(img_title, grid_overlay)

    # Decorative bottom gold glow line
    draw_final_t = ImageDraw.Draw(img_title)
    draw_final_t.line([(0, height - 6), (width, height - 6)], fill=(214, 168, 95, 180), width=4)

    title_path = os.path.join(output_dir, "bg_title.png")
    img_title.convert("RGB").save(title_path, quality=95)
    print("Saved:", title_path)

    # 2. Content Slide Background
    img_content = Image.new("RGB", (width, height), (13, 19, 33))
    draw_c = ImageDraw.Draw(img_content)

    # Smooth subtle vertical gradient
    for y in range(height):
        factor = y / height
        r = int(16 * (1 - factor) + 9 * factor)
        g = int(24 * (1 - factor) + 14 * factor)
        b = int(42 * (1 - factor) + 24 * factor)
        draw_c.line([(0, y), (width, y)], fill=(r, g, b))

    # Subtle header area backdrop (0 to 180px)
    header_overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw_h = ImageDraw.Draw(header_overlay)
    draw_h.rectangle([0, 0, width, 160], fill=(21, 31, 53, 120))
    # Soft header separator line
    draw_h.line([(80, 160), (width - 80, 160)], fill=(51, 65, 85, 140), width=2)
    # Gold accent line on left of separator
    draw_h.line([(80, 160), (320, 160)], fill=(214, 168, 95, 240), width=3)

    # Very subtle top-right ambient gold glow
    for r in range(400, 0, -10):
        alpha = int(14 * (1 - r / 400)**2)
        draw_h.ellipse(
            [1750 - r, 80 - r, 1750 + r, 80 + r],
            fill=(214, 168, 95, alpha)
        )

    # Subtle footer separator
    draw_h.line([(80, height - 70), (width - 80, height - 70)], fill=(51, 65, 85, 90), width=1)
    
    # Subtle dot matrix in right corner
    for dx in range(8):
        for dy in range(4):
            px = width - 180 + dx * 12
            py = 50 + dy * 12
            draw_h.ellipse([px, py, px + 2, py + 2], fill=(214, 168, 95, 45))

    img_content = Image.alpha_composite(img_content.convert("RGBA"), header_overlay)
    content_path = os.path.join(output_dir, "bg_content.png")
    img_content.convert("RGB").save(content_path, quality=95)
    print("Saved:", content_path)

if __name__ == "__main__":
    create_backgrounds(r"c:\Users\paulm\Desktop\SOA-p\logistra\ppt_assets")
