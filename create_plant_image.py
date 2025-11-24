#!/usr/bin/env python3
"""
Create an elegant plant image for no-sunlight areas
"""

from PIL import Image, ImageDraw
import sys

def create_elegant_snake_plant(width=600, height=800):
    """Create an elegant Snake Plant (perfect for no sunlight)"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Elegant dark green color palette
    dark_green = (34, 87, 50, 255)
    light_green = (45, 106, 63, 255)
    edge_green = (20, 60, 35, 255)
    
    # Modern pot colors
    pot_dark = (40, 40, 40, 255)
    pot_light = (55, 55, 55, 255)
    
    # Calculate pot position
    pot_y = int(height * 0.75)
    pot_bottom = height - 50
    pot_left = int(width * 0.25)
    pot_right = int(width * 0.75)
    
    # Draw elegant Snake Plant leaves (tall and upright)
    leaves_data = [
        # Center - tallest
        {'x': width//2 - 15, 'width': 30, 'height': pot_y - 50, 'color': dark_green},
        {'x': width//2 + 20, 'width': 28, 'height': pot_y - 100, 'color': light_green},
        {'x': width//2 - 50, 'width': 28, 'height': pot_y - 120, 'color': light_green},
        {'x': width//2 + 55, 'width': 25, 'height': pot_y - 180, 'color': dark_green},
        {'x': width//2 - 80, 'width': 25, 'height': pot_y - 200, 'color': dark_green},
        {'x': width//2 - 110, 'width': 22, 'height': pot_y - 280, 'color': light_green},
        {'x': width//2 + 85, 'width': 22, 'height': pot_y - 260, 'color': light_green},
    ]
    
    # Draw leaves from back to front
    for leaf in reversed(leaves_data):
        x = leaf['x']
        w = leaf['width']
        h = leaf['height']
        
        # Create leaf shape (pointed at top)
        points = [
            (x, pot_y),  # Bottom left
            (x + w//4, h),  # Top left
            (x + w//2, h - 20),  # Peak
            (x + 3*w//4, h),  # Top right
            (x + w, pot_y),  # Bottom right
        ]
        
        # Draw leaf with outline
        draw.polygon(points, fill=leaf['color'], outline=edge_green, width=2)
        
        # Add texture lines
        for i in range(3, h + 50, 80):
            y_pos = pot_y - i
            if y_pos > h:
                draw.line([(x + 5, y_pos), (x + w - 5, y_pos)], 
                         fill=edge_green, width=1)
    
    # Draw modern ceramic pot
    # Top rim
    draw.ellipse([(pot_left, pot_y - 20), (pot_right, pot_y + 10)], 
                 fill=pot_light, outline=(30, 30, 30, 255), width=2)
    
    # Pot body
    draw.polygon([
        (pot_left + 15, pot_y),
        (pot_left, pot_bottom),
        (pot_right, pot_bottom),
        (pot_right - 15, pot_y),
    ], fill=pot_dark, outline=(25, 25, 25, 255), width=2)
    
    # Bottom rim
    draw.ellipse([(pot_left, pot_bottom - 15), (pot_right, pot_bottom + 5)], 
                 fill=(30, 30, 30, 255))
    
    return img

# Create the plant
plant_img = create_elegant_snake_plant(600, 900)
plant_img.save('/workspace/elegant_plant.png')
print("✓ Elegant Snake Plant created: elegant_plant.png")
print("  (Perfect for NO SUNLIGHT areas!)")
