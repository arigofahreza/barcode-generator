#!/usr/bin/env python3
"""
QR Code Generator with Custom Logo
Generates a QR code with a centered logo/image overlay
"""

import qrcode
from PIL import Image, ImageDraw, ImageFont
import os


def create_qr_with_logo(data, logo_path=None, output_path="custom_qr.png"):
    """
    Create a QR code with an optional logo in the center

    Parameters:
    - data: The text/URL to encode in the QR code
    - logo_path: Path to the logo image (optional)
    - output_path: Where to save the generated QR code
    """

    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,  # Controls the size (1-40)
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction for logo overlay
        box_size=10,  # Size of each box in pixels
        border=3,  # Border size in boxes
    )

    # Add data to the QR code
    qr.add_data(data)
    qr.make(fit=True)

    # Create the QR code image with blue and white colors
    qr_img = qr.make_image(fill_color="#0D5EAD", back_color="white")
    qr_img = qr_img.convert('RGB')

    # If logo is provided, add it to the center
    if logo_path and os.path.exists(logo_path):
        logo = Image.open(logo_path)

        # Calculate logo size (should be about 1/5 of QR code size)
        qr_width, qr_height = qr_img.size
        logo_size = qr_width // 5

        # Resize logo
        logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

        # Create a white background circle for the logo
        logo_bg = Image.new('RGB', (logo_size + 20, logo_size + 20), 'white')

        # Paste logo onto the background
        if logo.mode == 'RGBA':
            logo_bg.paste(logo, (10, 10), logo)
        else:
            logo_bg.paste(logo, (10, 10))

        # Calculate position to center the logo
        logo_pos = ((qr_width - logo_bg.size[0]) // 2,
                    (qr_height - logo_bg.size[1]) // 2)

        # Paste the logo with background onto QR code
        qr_img.paste(logo_bg, logo_pos)

    # Add text at the bottom (like "00001" in your image)
    draw = ImageDraw.Draw(qr_img)
    text = "00001"

    # Try to use a font, fallback to default if not available
    try:
        font = ImageFont.truetype("C:\\Windows\\Fonts\\arialbd.ttf", 40)
    except:
        font = ImageFont.load_default(size=40)

    # Get text size and position it at the bottom center
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    text_position = ((qr_img.size[0] - text_width) // 2,
                     qr_img.size[1] - text_height - 8)

    draw.text(text_position, text, fill="#0D5EAD", font=font)

    # Save the QR code
    qr_img.save(output_path)
    print(f"QR code saved to: {output_path}")

    return output_path


def main():
    # Example usage
    print("QR Code Generator with Custom Logo")
    print("=" * 50)

    data = "https://pelita-api.kemenkeu.go.id/api/VerifikasiLai?code=64804690-8bb3-4e8c-a93b-84deb4fefb91"

    logo_path = 'logo.png'

    output_name = "custom_qr.png"

    # Generate QR code
    print("\nGenerating QR code...")
    create_qr_with_logo(data, logo_path, output_name)
    print("Done!")


if __name__ == "__main__":
    main()