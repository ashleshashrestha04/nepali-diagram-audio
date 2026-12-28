from PIL import Image, ImageDraw
import csv
import os
import math

dataset_path = "dataset/raw/ai2d-all/ai2d"
image_folder = os.path.join(dataset_path, "images")
csv_path = "dataset/food_chain_image_list.csv"

# Read the first 20 image filenames
with open(csv_path, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    filenames = [row["image"] for row in reader][:20]

# Contact sheet settings
thumb_width = 300
thumb_height = 220
label_height = 30
columns = 4
rows = math.ceil(len(filenames) / columns)

sheet = Image.new(
    "RGB",
    (columns * thumb_width, rows * (thumb_height + label_height)),
    "white"
)

draw = ImageDraw.Draw(sheet)

for index, filename in enumerate(filenames):
    image_path = os.path.join(image_folder, filename)

    if not os.path.exists(image_path):
        print(f"Missing image: {filename}")
        continue

    image = Image.open(image_path).convert("RGB")
    image.thumbnail((thumb_width - 10, thumb_height - 10))

    x = (index % columns) * thumb_width
    y = (index // columns) * (thumb_height + label_height)

    sheet.paste(image, (x + (thumb_width - image.width) // 2,
                        y + (thumb_height - image.height) // 2))

    draw.text((x + 10, y + thumb_height), filename, fill="black")

output_path = "dataset/food_chain_contact_sheet.png"
sheet.save(output_path)

print(f"Contact sheet saved: {output_path}")