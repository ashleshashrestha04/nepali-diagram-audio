# DrishtiVaani

### Relationship-Aware Deep Learning for Generating Nepali Audio Descriptions of Selected School Science Diagrams for Students with Visual Impairments

## 1. About the Project

DrishtiVaani is a research project that aims to make diagram-based science learning more accessible to students with visual impairments through Nepali audio descriptions.

The project focuses on identifying components within school science diagrams and understanding the relationships between them. Rather than simply identifying individual objects, the proposed system aims to interpret how different components are connected and communicate this information through meaningful spoken Nepali descriptions.

The initial scope focuses on food-chain and food-web diagrams.

## 2. Project Aim

To develop a relationship-aware deep learning system that generates Nepali audio descriptions of selected school science diagrams to support students with visual impairments.

## 3. Project Objectives

- Explore and prepare a suitable dataset of school science diagrams.
- Identify and classify relevant components within selected diagrams.
- Investigate methods for extracting relationships between diagram components.
- Develop and evaluate a deep learning approach for relationship prediction.
- Generate meaningful Nepali descriptions based on identified components and relationships.
- Convert the generated Nepali descriptions into audio.
- Evaluate the effectiveness of the proposed system.

## 4. Current Project Status

**Status: Under Development**

The project is currently in the dataset exploration and annotation analysis stage.

Initial activities completed:

- Explored the AI2D diagram dataset.
- Examined dataset categories and annotation structures.
- Identified 689 diagrams under the `foodChainsWebs` category for further investigation.
- Generated a list of relevant image filenames.
- Inspected selected diagram images and their JSON annotations.
- Investigated text labels, blobs, arrows, arrowheads and relationship annotations.
- Developed Python scripts for relationship extraction and visualisation.

Further investigation is required to validate the direction and semantic meaning of the annotated relationships before finalising the dataset and model approach.

## 5. Dataset

### AI2D – A Diagram Is Worth A Dozen Images

The AI2D dataset is being used as the primary dataset for this project.

It contains educational diagram images and their corresponding JSON annotations.

The dataset includes:

- 4,903 diagram images.
- Corresponding JSON annotation files.
- Text labels.
- Blob annotations representing diagram regions.
- Arrow and arrowhead annotations.
- Relationship annotations.
- Diagram category information in `categories.json`.

During the initial exploration, 689 diagrams were identified under the `foodChainsWebs` category. These diagrams are being investigated for their suitability for component identification and relationship extraction.

**Dataset Reference:**

Kembhavi, A., et al. (2016). _A Diagram Is Worth A Dozen Images._ European Conference on Computer Vision (ECCV).

## 6. Project Methodology

The proposed system will follow these main development stages:

### 6.1 Dataset Exploration and Preparation

Explore the AI2D dataset, identify suitable food-chain and food-web diagrams, and investigate the available annotations. Prepare the selected data for subsequent model development.

### 6.2 Component Identification

Investigate deep learning approaches for identifying and classifying relevant components, such as organisms, within selected diagrams.

### 6.3 Relationship Extraction and Prediction

Analyse diagram connectors, arrows and annotations to identify relationships between components. Investigate suitable approaches for predicting meaningful directed relationships.

### 6.4 Nepali Description Generation

Generate meaningful Nepali descriptions based on the identified components and their predicted relationships.

### 6.5 Audio Generation

Convert the generated Nepali descriptions into spoken audio using a suitable text-to-speech approach.

### 6.6 System Evaluation

Evaluate the proposed system by assessing component identification, relationship prediction and the quality of generated Nepali audio descriptions.

## 7. Technologies and Tools

The following technologies and tools are being used or considered during project development.

| Category                | Technologies / Tools |
| ----------------------- | -------------------- |
| Programming Language    | Python               |
| Deep Learning Framework | TensorFlow / Keras   |
| Pre-trained Model       | EfficientNetB0       |
| Image Processing        | OpenCV, Pillow       |
| Data Processing         | NumPy, Pandas        |
| Data Visualisation      | Matplotlib           |
| Development Environment | Visual Studio Code   |
| Version Control         | Git and GitHub       |

_Final technologies and model configurations will be confirmed during implementation._

## 8. Project Setup and Installation

### Prerequisites

- Python 3.10 or a compatible version.
- Git.
- Visual Studio Code (recommended).

### Step 1: Clone the Repository

```powershell
git clone https://github.com/ashleshashrestha04/nepali-diagram-audio.git
```

### Step 2: Navigate to the Project Directory

```powershell
cd nepali-diagram-audio
```

### Step 3: Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Prepare the Dataset

Download the AI2D dataset separately and extract it into the following directory:

```text
dataset/raw/ai2d-all/ai2d/
```

Ensure that the extracted dataset contains:

```text
ai2d/
├── annotations/
├── images/
├── questions/
├── categories.json
└── README.txt
```
