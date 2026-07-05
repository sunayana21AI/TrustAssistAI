# TrustAssist AI Lite  
## AI Powered Scam Detection and Accessibility Assistant

---

# Project Overview

TrustAssist AI Lite is an AI-based cybersecurity assistant designed to detect scam and fraud messages from both text and images.

The project combines **OCR, Natural Language Processing, Deep Learning, and Text-to-Speech** technologies to analyze suspicious content and provide users with scam risk assessment along with accessibility support.

The main objective of this system is to help users identify phishing, fraud, and scam attempts before sharing sensitive information such as:

- OTP
- Banking details
- KYC information
- Personal data
- Login credentials

---

# Project Objectives

The main objectives of this project are:

- Detect scam messages from text and images
- Extract text from scam screenshots using OCR
- Build an AI-based fraud classification model
- Generate scam risk probability
- Provide accessibility support using voice output
- Create an interactive web application
- Improve awareness against online fraud attacks

---

# Project Workflow
User Input (Text/Image)

      |
      ↓

  OCR Module
  (EasyOCR)

      |
      ↓

Text Processing

      |
      ↓

DistilBERT AI Model

      |
      ↓

Scam Classification

      |
      ↓

Risk Score + Warning

      |
      ↓

Text To Speech Output


---

# Folder Structure


TRUST_AI_LITE/

│
├── app.py
│
├── train_model.py
│
├── prepare_dataset.py
│
├── requirements.txt
│
├── README.md
│
├── dataset/
│
│ ├── fraud_email.csv
│ ├── fraud_text.csv
│ └── scam_messages.csv
│
├── models/
│
│ └── scam_detector/
│ ├── config.json
│ ├── model.safetensors
│ ├── tokenizer.json
│ └── tokenizer_config.json
│
└── modules/
│
├── ocr.py
├── scam.py
├── speech.py
└── deep_model.py


---

# Technologies Used

## Programming Language

- Python


## Frontend

- Streamlit


## Artificial Intelligence / Machine Learning

- Hugging Face Transformers
- PyTorch
- DistilBERT


## Natural Language Processing

- Text Classification
- Transformer-based NLP


## Computer Vision

- EasyOCR


## Speech Technology

- pyttsx3


## Development Environment

- VS Code
- Python Virtual Environment (.venv)

---

# Dataset Description

The model was trained using combined fraud-related datasets.

Datasets used:

| Dataset | Description |
|---|---|
| Fraud Email Dataset | Contains fraud and phishing email messages |
| Fraud Text Dataset | Contains scam text messages |

---

# Dataset Preparation

The datasets were cleaned and combined into a single format for model training.

Final Dataset Structure:

| Column | Description |
|---|---|
| text | Message content |
| label | Scam or Safe category |

---

# Label Classification


1 = Scam/Fraud

0 = Safe


---

# Dataset Statistics

Total Samples:


39179


Class Distribution:


Scam Messages : 21867

Safe Messages : 17312


---

# Deep Learning Model

A custom NLP-based scam detection model was developed using:

## Model


DistilBERT Transformer Model


The model learns patterns from fraudulent messages and classifies new messages as scam or safe.

---

# Model Training Details

## Environment

Python:


3.11.2


---

## Framework

- PyTorch
- Hugging Face Transformers

---

## Hardware

Laptop:


ASUS TUF F15


GPU:


NVIDIA RTX 3050


---

## Training Configuration

- GPU acceleration enabled
- CUDA support used


Training:


Epochs: 2


Training Loss:


0.02216


---

# Saved Model Structure


models/

└── scam_detector/

  ├── config.json

  ├── model.safetensors

  ├── tokenizer.json

  └── tokenizer_config.json

---

# Image Scam Detection

The system can analyze scam messages present in screenshots or images.

## Workflow


Image Upload

  ↓

OCR Text Extraction

  ↓

AI Scam Analysis

  ↓

Risk Score Generation

  ↓

Warning Output


---

## Example

Input:


Your KYC expired.
Share OTP immediately.


Output:


🚨 Scam Detected

Risk Probability: XX%


---

# Text Scam Detection

Users can directly enter suspicious messages.

Example:

Input:


Your bank account will be blocked.
Send OTP now.


AI Output:

- Scam/Safe classification
- Risk probability percentage
- Risk warning

---

# OCR Module

## Purpose

Convert image-based scam messages into readable text.

Implementation:


EasyOCR


Input:


Screenshot / Image


Output:


Extracted Text


---

# Accessibility Module

## Feature

Text-to-Speech Support


## Purpose

Allows users to listen to AI-generated results.


Implementation:


pyttsx3


User Control:


🔊 Listen Result Button


Voice output is generated only when the user clicks the button.

---

# Streamlit Web Application

The project provides an interactive web interface.

Application Features:

- Image scanner
- Text scanner
- AI scam analysis
- Risk score prediction
- Voice accessibility

---

# System Architecture

          User

            |

            ↓

    Image / Text Input

            |

            ↓

      OCR Module

      (EasyOCR)

            |

            ↓

    Text Processing

            |

            ↓

   DistilBERT Model

            |

            ↓

    Scam Prediction

            |

            ↓

  Risk Score + Warning

            |

            ↓

    Text To Speech

---

# How to Run the Project

## Step 1: Create Virtual Environment


python -m venv .venv


Activate:

Windows:


.venv\Scripts\activate


---

## Step 2: Install Dependencies


pip install -r requirements.txt


---

## Step 3: Run Application


streamlit run app.py


---

# Demo Flow

1. Open Streamlit application

2. Upload suspicious screenshot

3. OCR extracts text from image

4. AI model analyzes the message

5. Risk score is displayed

6. User clicks:


🔊 Listen Result


7. System provides voice warning

---

# Future Enhancements

Possible improvements:

- Real-time voice scam detection
- Better multilingual support
- Larger fraud datasets
- Mobile application
- Cloud deployment
- Explainable AI
- Real-time phishing URL checking

---

# Important Notes

- Dataset preparation pipeline is automated
- Model files are stored separately
- OCR and AI modules are independent
- Application supports both image and text inputs
- GPU acceleration was used for training

---

# Conclusion

TrustAssist AI Lite provides an AI-powered solution for detecting online scams and fraud attempts.

The project combines cybersecurity, artificial intelligence, NLP, computer vision, and accessibility features to create a simple and effective scam detection assistant.

It demonstrates how AI-based systems can help users identify digital threats and make safer decisions onl