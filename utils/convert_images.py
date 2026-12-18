
from pathlib import Path
from PIL import Image, ImageOps

IMAGE_DIR = Path(__file__).parent.parent / "images"
OUTPUT_DIR = IMAGE_DIR / "responsive"

QUALITY = 85
PRODUCT_WIDTHS = [320, 640, 960, 1280]
THUMBNAIL_SIZES = [96, 192]

image_files = list(IMAGE_DIR.glob("*.webp"))

if not image_files:
    print(f"No WebP images found in {IMAGE_DIR}")
    raise SystemExit(0)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

processed = 0

for source in image_files:
    try:
        with Image.open(source) as original:
            image = ImageOps.exif_transpose(original)
            image = image.convert("RGB")

            original_width, original_height = image.size

            # Generate responsive product images.
            for width in PRODUCT_WIDTHS:
                if width > original_width:
                    continue

                height = round(original_height * width / original_width)

                resized = image.resize(
                    (width, height),
                    Image.Resampling.LANCZOS
                )

                destination = OUTPUT_DIR / f"{source.stem}-{width}.webp"

                resized.save(
                    destination,
                    "WEBP",
                    quality=QUALITY,
                    method=6
                )

                print(f"Created: {destination.name}")

            # Generate square basket and checkout thumbnails.
            for size in THUMBNAIL_SIZES:
                thumbnail = ImageOps.fit(
                    image,
                    (size, size),
                    method=Image.Resampling.LANCZOS
                )

                destination = OUTPUT_DIR / f"{source.stem}-thumb-{size}.webp"

                thumbnail.save(
                    destination,
                    "WEBP",
                    quality=QUALITY,
                    method=6
                )

                print(f"Created: {destination.name}")

            processed += 1

    except Exception as error:
        print(f"Failed: {source.name} - {error}")

print(f"\nProcessed {processed} image(s).")
print(f"Responsive images saved to: {OUTPUT_DIR}")
