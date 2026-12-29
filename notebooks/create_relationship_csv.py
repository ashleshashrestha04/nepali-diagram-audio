
import json
import csv
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

ANNOTATION_PATH = (
    PROJECT_ROOT
    / "dataset"
    / "raw"
    / "ai2d-all"
    / "ai2d"
    / "annotations"
    / "17.png.json"
)

OUTPUT_PATH = PROJECT_ROOT / "dataset" / "17_relationships.csv"

# Load original AI2D annotation
with open(ANNOTATION_PATH, "r", encoding="utf-8") as file:
    annotation = json.load(file)

# Map text labels to blob IDs using intraObjectLabel
blob_names = {}

for relationship in annotation["relationships"].values():
    if relationship["category"] == "intraObjectLabel":
        text_id = relationship["origin"]
        blob_id = relationship["destination"]

        text_value = annotation["text"][text_id]["value"]
        blob_names[blob_id] = text_value


# Get readable names for text and blob IDs
def get_component_name(component_id):

    if component_id in annotation["text"]:
        return annotation["text"][component_id]["value"]

    if component_id in annotation["blobs"]:
        return blob_names.get(
            component_id,
            f"Unlabelled blob ({component_id})"
        )

    return f"Unknown component ({component_id})"


# Map arrow connectors to arrowhead IDs
arrowheads = {}

for relationship in annotation["relationships"].values():
    if relationship["category"] == "arrowHeadTail":
        arrowheads[relationship["origin"]] = relationship["destination"]


# Extract inter-object relationships
rows = []

for relationship in annotation["relationships"].values():

    if relationship["category"] != "interObjectLinkage":
        continue

    connector = relationship["connector"]
    origin = relationship["origin"]
    destination = relationship["destination"]

    rows.append({
        "image": "17.png",
        "connector_id": connector,
        "origin_id": origin,
        "origin_name": get_component_name(origin),
        "destination_id": destination,
        "destination_name": get_component_name(destination),
        "arrowhead_id": arrowheads.get(connector, ""),
        "visual_direction_status": "Not yet independently verified",
        "semantic_relationship_label": "",
        "semantic_verification_status": "Not verified"
    })


# Sort connectors numerically
rows.sort(key=lambda row: int(row["connector_id"][1:]))

# Save CSV
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

with open(OUTPUT_PATH, "w", newline="", encoding="utf-8-sig") as file:

    fieldnames = rows[0].keys()
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(rows)


print(f"CSV created successfully: {OUTPUT_PATH}")
print(f"Total relationships extracted: {len(rows)}")
print("\nFirst five relationships:")

for row in rows[:5]:
    print(
        row["connector_id"],
        "|",
        row["origin_name"],
        "->",
        row["destination_name"]
    )
