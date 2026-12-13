<div align="center">

# 🌾 AgriCare
### AI-Powered Crop Disease Detection & Farmer Assistance System

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-orange?logo=tensorflow)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Groq%20API-7C3AED)
![License](https://img.shields.io/badge/License-Academic-lightgrey)

*Upload a leaf photo. Get a diagnosis, a treatment plan, and a farming assistant
that speaks your language — Hindi, English, or Hinglish.*

</div>

---

## 📑 Table of Contents

- [Problem Statement](#-problem-statement)
- [What Makes This Different](#-what-makes-this-different)
- [Features](#-features)
- [Architecture](#-architecture)
- [Crops & Diseases Covered](#-crops--diseases-covered)
- [Tech Stack](#️-tech-stack)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Model Details](#-model-details)
- [Limitations & Disclaimer](#️-limitations--disclaimer)
- [Future Scope](#-future-scope)
- [Acknowledgments](#-acknowledgments)

---

## 🧩 Problem Statement

Millions of Indian farmers, especially small and marginal landholders, don't
have timely access to agricultural experts who can accurately diagnose a crop
disease from its visual symptoms. Misdiagnosis or delayed diagnosis leads to
incorrect or excessive pesticide use, reduced yield, and real financial loss —
a decision that gets made in the field, every single season.

**AgriCare puts a first-opinion diagnostic expert in every farmer's pocket.**

## 🎯 What Makes This Different

Most open plant-disease projects are trained on **PlantVillage** — a dataset
dominated by tomato, potato, apple, and grape. That's a great benchmark, but
it has almost nothing for **rice and wheat**, the two crops that matter most
to Indian agriculture.

AgriCare is trained on a **15-crop, 45-class dataset** that explicitly
includes rice, wheat, cotton, sugarcane, groundnut, and other staples that
are usually missing from the standard benchmarks — and pairs that diagnosis
with a treatment plan and a conversational assistant, not just a label.

---

## ✨ Features

| | |
|---|---|
| 📸 **Photo-based diagnosis** | Upload a leaf photo, get an instant disease prediction with a confidence score |
| 🌾 **Crop-aware prediction** | Optionally tell the app which crop it is — this narrows the search space and fixes "wrong crop" mispredictions |
| 💊 **Treatment recommendations** | Practical, farmer-readable guidance mapped to each diagnosed disease |
| 🤖 **Conversational AI assistant** | Ask follow-up questions via Groq-powered LLM — "How long will this take to heal?", "Is there an organic treatment?" |
| 🗣️ **Full bilingual support** | Hindi (Devanagari) and English, including LLM-generated explanations — not just UI labels |
| ⚠️ **Confidence-aware UX** | Flags low-confidence predictions instead of confidently guessing wrong |
| 🎨 **Farmer-friendly design** | Clean, card-based UI designed to be usable by non-technical users |

---

## 🏗️ Architecture

```
┌──────────────┐     ┌────────────────────┐     ┌──────────────────┐
│  Leaf Photo   │ --> │  MobileNetV2 CNN    │ --> │  Predicted Class  │
│  + Crop (opt) │     │  (Transfer Learning)│     │  (1 of 45)        │
└──────────────┘     └────────────────────┘     └─────────┬─────────┘
                                                            │
                     ┌──────────────────────────────────────┼───────────────────┐
                     ▼                                      ▼                   ▼
          ┌────────────────────┐              ┌──────────────────────┐  ┌───────────────┐
          │ Treatment Database  │              │   Groq LLM API         │  │  Confidence    │
          │ (static lookup)     │              │  (detailed Hindi/Eng   │  │  Threshold     │
          │                     │              │   explanation + chat)  │  │  Warning       │
          └────────────────────┘              └──────────────────────┘  └───────────────┘
                     │                                      │
                     └──────────────────┬───────────────────┘
                                        ▼
                             ┌─────────────────────┐
                             │   Streamlit Web UI    │
                             └─────────────────────┘
```

---

## 🌱 Crops & Diseases Covered

15 crops, 45 disease/healthy classes:

`Rice` · `Wheat` · `Maize / Corn` · `Potato` · `Tomato` · `Cotton` ·
`Sugarcane` · `Soybean` · `Groundnut` · `Chilli` · `Papaya` · `Cassava` ·
`Grape` · `Citrus` · `Cashew`

Each crop has 2-4 disease classes plus a healthy class (e.g. Rice → Brown
Spot, Leaf Blast, Healthy).

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Model training | TensorFlow / Keras — MobileNetV2 (transfer learning + fine-tuning) |
| Training environment | Google Colab (T4 GPU) |
| Dataset | [15 Crop and 45 Disease and Healthy Leaf Dataset (FC45DHLPD)](https://data.mendeley.com/datasets/ph9g2cfxwm/1) — Mendeley Data |
| Conversational assistant | Groq API (`openai/gpt-oss-120b`) |
| Web app | Streamlit |
| Language | Python 3.10 |

---

## 📂 Project Structure

```
AgroAI/
├── app/
│   ├── app.py                          # Main Streamlit application
│   └── assets/
│       └── farmer_bg.jpg               # Background image
├── model/
│   ├── crop_disease_model.weights.h5   # Trained model weights
│   ├── class_names.json                # Ordered list of the 45 class names
│   └── treatment_data.py               # Disease -> treatment mapping
├── notebooks/
│   └── AgriCare_Training.ipynb         # Colab training notebook
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python **3.10** (TensorFlow compatibility — newer versions like 3.13+ are not yet supported)
- A free [Groq API key](https://console.groq.com)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/agricare.git
cd agricare

# 2. Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure your API key
cp .env.example .env
# then edit .env and add: GROQ_API_KEY=your_key_here

# 5. Run the app
streamlit run app/app.py
```

The app opens at `http://localhost:8501`.

---

## 🧠 Model Details

| | |
|---|---|
| **Base architecture** | MobileNetV2 (pretrained on ImageNet) |
| **Head** | GlobalAveragePooling2D → Dropout(0.2) → Dense(45, softmax) |
| **Training strategy** | Phase 1: base frozen (10 epochs) → Phase 2: fine-tune last 30 layers at a lower LR (5 epochs) |
| **Input size** | 224 × 224 × 3 |
| **Final validation accuracy** | **~89.6%** |
| **Final validation loss** | ~0.29 |

The crop-selector feature further improves real-world accuracy by restricting
prediction to the diseases of the farmer-specified crop, rather than
searching across all 45 classes from 15 unrelated crops.

---

## ⚠️ Limitations & Disclaimer

- Trained on curated dataset images; accuracy on blurry/poorly-lit real field
  photos may be lower than the validation accuracy reported above.
- Treatment information is based on general agricultural knowledge, not a
  licensed agronomist's review.
- **AgriCare's predictions and treatment suggestions are AI-generated
  estimates intended for guidance only.** Farmers should confirm diagnosis,
  treatment, and pesticide dosage with a local agricultural expert or Krishi
  Vigyan Kendra before taking action.

---

## 🔮 Future Scope

- Reverse-image verification for recycled/out-of-context photos
- Broader crop and regional disease-variant coverage
- Offline/low-connectivity mode for rural areas
- Native mobile app with camera-first UX

---

## 🙏 Acknowledgments

- **Dataset:** Jain, A. K., Jain, A., & Nain, N. (2026). *15 Crop and 45
  Disease and Healthy Leaf Plant Disease Dataset (FC45DHLPD)*. Mendeley Data,
  V1. [doi:10.17632/ph9g2cfxwm.1](https://data.mendeley.com/datasets/ph9g2cfxwm/1)
- **Architecture:** Sandler et al., *MobileNetV2: Inverted Residuals and
  Linear Bottlenecks*, CVPR 2018
- **LLM inference:** [Groq](https://groq.com)

---

<div align="center">

Built as a B.Sc. Data Science 2nd-year project · 2026

</div>