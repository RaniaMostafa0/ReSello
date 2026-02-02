from pathlib import Path

project_name = Path.cwd().name

readme_content = f"""
# {project_name}

## Overview
This project implements a smart system for analyzing used electronic devices and generating
a pricing justification report based on multiple input signals.

## Problem Statement
Pricing used electronic devices is often subjective and inconsistent. Sellers and buyers
lack a transparent way to justify pricing decisions.

## Solution
The system performs multimodal analysis to assess device condition and generates a detailed
report explaining the recommended price.

## Key Features
- Multimodal device analysis
- Image-based quality and damage assessment
- Price recommendation with justification
- Bilingual report generation (Arabic & English)

## Technologies Used
- Python
- Computer Vision models
- Multimodal embedding models (e.g., CLIP)
- External pricing APIs

## Project Structure
"""

for path in sorted(Path.cwd().iterdir()):
    if path.is_dir() and not path.name.startswith("."):
        readme_content += f"- {path.name}/\n"

readme_content += """
## How to Run
```bash
pip install -r requirements.txt
python main.py
