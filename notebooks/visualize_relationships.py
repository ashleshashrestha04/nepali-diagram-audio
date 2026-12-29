
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATASET_DIR = PROJECT_ROOT / "dataset" / "raw" / "ai2d-all" / "ai2d"

IMAGE_PATH = DATASET_DIR / "images" / "17.png"
ANNOTATION_PATH = DATASET_DIR / "annotations" / "17.png.json"

OUTPUT_PATH = PROJECT_ROOT / "dataset" / "17_relationship_overlay.png"

# Load image and annotation
image = Image.open(IMAGE_PATH).convert("RGB")

with open(ANNOTATION_PATH, "r", encoding="utf-8") as file:
    annotation = json.load(file)

# Draw on a separate copy
overlay = image.copy()
draw = ImageDraw.Draw(overlay)

# Load font
try:
    font = ImageFont.truetype("arial.ttf", 12)
except OSError:
    font = ImageFont.load_default()

# Draw arrow polygons and connector labels
for relationship in annotation["relationships"].values():

    if relationship["category"] != "interObjectLinkage":
        continue

    connector = relationship["connector"]
    origin = relationship["origin"]
    destination = relationship["destination"]

    arrow = annotation["arrows"][connector]
    polygon = [tuple(point) for point in arrow["polygon"]]

    # Draw arrow polygon
    draw.polygon(
        polygon,
        outline="red",
        width=2
    )

    # Find polygon centre for label placement
    centre_x = sum(point[0] for point in polygon) / len(polygon)
    centre_y = sum(point[1] for point in polygon) / len(polygon)

    label = connector
    # Label background
    text_box = draw.textbbox((0, 0), label, font=font)
    text_width = text_box[2] - text_box[0]
    text_height = text_box[3] - text_box[1]

    x = centre_x
    y = centre_y

    draw.rectangle(
        (x, y, x + text_width + 6, y + text_height + 6),
        fill="yellow"
    )

    draw.text(
        (x + 3, y + 3),
        label,
        fill="black",
        font=font
    )

# Draw arrowhead bounding boxes
for relationship in annotation["relationships"].values():

    if relationship["category"] != "arrowHeadTail":
        continue

    arrowhead_id = relationship["destination"]
    rectangle = annotation["arrowHeads"][arrowhead_id]["rectangle"]

    x1, y1 = rectangle[0]
    x2, y2 = rectangle[1]

    draw.rectangle(
        (x1, y1, x2, y2),
        outline="blue",
        width=2
    )

    draw.text(
        (x1, y1 - 12),
        arrowhead_id,
        fill="blue",
        font=font
    )

# Save overlay
overlay.save(OUTPUT_PATH)

print(f"Overlay saved successfully: {OUTPUT_PATH}")
print("Original AI2D image remains unchanged.")
