#!/usr/bin/env python3
"""
Script to add an elegant low-light plant to the mirror image.
Low-light plants that would work well: Snake Plant, ZZ Plant, Pothos, Peace Lily, or Monstera.
"""

from PIL import Image, ImageDraw, ImageFont
import requests
from io import BytesIO

def download_plant_image(plant_type="snake-plant"):
    """
    Download a plant image. For demonstration, we'll create a simple plant silhouette.
    In practice, you would use actual plant images.
    """
    # URLs for elegant low-light plants (using placeholder service)
    plant_urls = {
        "snake-plant": "https://raw.githubusercontent.com/twitter/twemoji/master/assets/72x72/1f33f.png",  # Plant emoji
        "monstera": "https://raw.githubusercontent.com/twitter/twemoji/master/assets/72x72/1f33f.png",
        "pothos": "https://raw.githubusercontent.com/twitter/twemoji/master/assets/72x72/1f33f.png",
    }
    
    try:
        # Try to download a simple plant icon
        response = requests.get(plant_urls.get(plant_type, plant_urls["snake-plant"]))
        if response.status_code == 200:
            return Image.open(BytesIO(response.content))
    except:
        pass
    
    # Fallback: Create a simple elegant plant silhouette
    return create_plant_silhouette()

def create_plant_silhouette():
    """Create an elegant plant silhouette - Snake Plant or ZZ Plant style"""
    # Create a transparent image for the plant
    plant_img = Image.new('RGBA', (300, 400), (0, 0, 0, 0))
    draw = ImageDraw.Draw(plant_img)
    
    # Draw elegant upright leaves (like Snake Plant or ZZ Plant)
    # Dark green color for elegance
    leaf_color = (34, 87, 50, 255)  # Dark elegant green
    
    # Center leaves - tall and elegant
    leaves = [
        # (x1, y1, x2, y2) - leaf shapes
        [(140, 350), (145, 100), (155, 100), (160, 350)],  # Center tall leaf
        [(120, 350), (130, 150), (140, 150), (145, 350)],  # Left leaf
        [(155, 350), (160, 150), (170, 150), (180, 350)],  # Right leaf
        [(100, 350), (115, 200), (125, 200), (130, 350)],  # Far left
        [(170, 350), (175, 200), (185, 200), (200, 350)],  # Far right
    ]
    
    for leaf in leaves:
        draw.polygon(leaf, fill=leaf_color, outline=(20, 60, 35, 255))
    
    # Add a simple pot
    pot_color = (60, 60, 60, 255)  # Dark gray/black pot for modern look
    draw.rectangle([(90, 350), (210, 400)], fill=pot_color)
    draw.polygon([(80, 350), (90, 350), (210, 350), (220, 350)], fill=(50, 50, 50, 255))
    
    return plant_img

def add_plant_to_image(mirror_image_path, output_path, position="bottom-right"):
    """
    Add an elegant low-light plant to the mirror image.
    
    Args:
        mirror_image_path: Path to the original mirror image
        output_path: Path to save the modified image
        position: Where to place the plant ("bottom-right", "bottom-left", "bottom-center")
    """
    # Open the original image
    mirror_img = Image.open(mirror_image_path)
    
    # Create or download plant image
    plant_img = create_plant_silhouette()
    
    # Resize plant to appropriate size (adjust based on image dimensions)
    img_width, img_height = mirror_img.size
    plant_height = int(img_height * 0.25)  # Plant takes 25% of image height
    plant_width = int(plant_img.width * (plant_height / plant_img.height))
    plant_img = plant_img.resize((plant_width, plant_height), Image.Resampling.LANCZOS)
    
    # Calculate position
    margin = 20
    if position == "bottom-right":
        x = img_width - plant_width - margin
        y = img_height - plant_height - margin
    elif position == "bottom-left":
        x = margin
        y = img_height - plant_height - margin
    elif position == "bottom-center":
        x = (img_width - plant_width) // 2
        y = img_height - plant_height - margin
    else:
        x = img_width - plant_width - margin
        y = img_height - plant_height - margin
    
    # Convert mirror image to RGBA if needed
    if mirror_img.mode != 'RGBA':
        mirror_img = mirror_img.convert('RGBA')
    
    # Create a composite image
    mirror_img.paste(plant_img, (x, y), plant_img)
    
    # Convert back to RGB for saving as JPEG
    if output_path.lower().endswith('.jpg') or output_path.lower().endswith('.jpeg'):
        mirror_img = mirror_img.convert('RGB')
    
    # Save the result
    mirror_img.save(output_path, quality=95)
    print(f"✓ Plant added successfully!")
    print(f"✓ Output saved to: {output_path}")
    print(f"\n🪴 Best LOW-LIGHT plants for your space:")
    print("   • Snake Plant (Sansevieria) - Very elegant, modern, minimal water")
    print("   • ZZ Plant - Glossy leaves, extremely low maintenance")
    print("   • Pothos - Trailing option, very forgiving")
    print("   • Peace Lily - Elegant white flowers, loves shade")
    print("   • Monstera - Large dramatic leaves, statement piece")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python add_plant_to_mirror.py <input_image> [output_image] [position]")
        print("Position options: bottom-right (default), bottom-left, bottom-center")
        print("\nExample: python add_plant_to_mirror.py mirror.jpg mirror_with_plant.jpg bottom-right")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "mirror_with_plant.jpg"
    position = sys.argv[3] if len(sys.argv) > 3 else "bottom-right"
    
    add_plant_to_image(input_path, output_path, position)
