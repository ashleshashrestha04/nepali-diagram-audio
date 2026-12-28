# AI2D Dataset Exploration

## 1. Dataset Overview

The AI2D (A Diagram Is Worth A Dozen Images) dataset was selected for initial exploration because it contains annotated educational diagrams. It provides images and corresponding JSON annotation files that can support the investigation of visual components and relationships within science diagrams.

The dataset contains:
- 4,903 diagram images.
- 4,903 corresponding JSON annotation files.
- A `categories.json` file containing diagram category information.
- Additional question and annotation data.

## 2. Identification of Food-Chain Diagrams

The `categories.json` file was examined to identify diagrams belonging to the `foodChainsWebs` category.

The initial filtering identified **689 food-chain and food-web diagrams** out of the 4,903 available images.

This reduced the dataset to a more relevant subset for the project's selected diagram family.

## 3. Initial Image Inspection

A Python script was created to generate a contact sheet of selected food-chain and food-web diagrams.

Eight candidate images were selected for preliminary annotation inspection:

- 14.png
- 16.png
- 17.png
- 1764.png
- 1765.png
- 1766.png
- 1772.png
- 1773.png

These images were selected for further investigation, not yet confirmed as the final dataset.

## 4. Annotation Structure Investigation

The JSON annotation files were examined to understand the available annotation information.

The following annotation fields were identified:

- `text`: Contains text labels and their bounding rectangles.
- `blobs`: Contains polygon coordinates representing diagram regions or objects.
- `arrows`: Contains arrow polygon coordinates.
- `arrowHeads`: Contains arrowhead information and orientation.
- `relationships`: Contains connections between annotated elements.

Three relationship categories were identified:

- `arrowHeadTail`: Associates an arrow with its arrowhead.
- `interObjectLinkage`: Represents a connection between diagram objects or text elements.
- `intraObjectLabel`: Associates a text label with an annotated object.

## 5. Preliminary Annotation Analysis

The eight candidate images were compared based on their annotation counts.

| Image | Text labels | Blobs | Arrows | Inter-object linkages | Label associations |
|---|---:|---:|---:|---:|---:|
| 14.png | 14 | 13 | 19 | 19 | 11 |
| 16.png | 16 | 10 | 9 | 6 | 13 |
| 17.png | 15 | 11 | 28 | 28 | 11 |
| 1764.png | 7 | 0 | 8 | 8 | 0 |
| 1765.png | 7 | 0 | 7 | 7 | 0 |
| 1766.png | 10 | 0 | 13 | 13 | 0 |
| 1772.png | 7 | 0 | 8 | 8 | 0 |
| 1773.png | 12 | 0 | 15 | 15 | 0 |

The analysis showed that the annotation structure differs between diagrams. Some images contain explicit text-to-object associations, while others do not.

## 6. Detailed Investigation of Image 17.png

Image `17.png` was examined in greater detail because it contains 28 inter-object linkages.

Its text annotations include labels such as Fox, Rat, Gull, Auklet, Kittiwake, Puffin, Salmon, Cephalopod, Sand lance, Zooplankton and Phytoplankton.

The investigation also identified:
- 28 arrowhead annotations.
- 28 arrow polygons.
- 28 inter-object linkages.
- 11 intra-object label associations.

The `intraObjectLabel` relationships provide explicit connections between text annotations and blob identifiers.

The `interObjectLinkage` relationships provide directed visual connections between annotated elements. However, these connections still require visual and biological validation before they can be interpreted as feeding relationships.

## 7. Initial Findings

The preliminary investigation established that:

1. AI2D contains a relevant subset of food-chain and food-web diagrams.
2. The JSON annotations provide information about text labels, diagram regions, arrows and visual relationships.
3. Annotation availability and structure vary between images.
4. Inter-object linkages may help investigate directional relationships between diagram elements.
5. The visual direction of arrows and their biological meaning must be validated before using them as semantic feeding relationships.

## 8. Next Steps

The next stage of dataset exploration will involve:

1. Inspecting additional candidate diagrams.
2. Understanding how arrow directions correspond to the connected objects.
3. Investigating how text labels can be associated with diagram objects.
4. Validating whether the extracted connections represent actual biological relationships.
