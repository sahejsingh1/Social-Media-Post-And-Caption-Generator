# 🖼️ Social Media Post & Caption Generator

This project uses **Google's Gemini API** to analyze an input image and generate an **AI-powered social media caption**, **relevant hashtags**, and **emojis** in JSON format — perfect for creating engaging posts for Instagram, Twitter, LinkedIn, and more!

---

## 🚀 Features

- Accepts any image (JPG/PNG).
- Uses **Google Generative AI (Gemini Pro Vision)** for deep image analysis.
- Generates:
  - Catchy **caption**
  - 5–7 **relevant hashtags**
  - 3–5 **matching emojis**
- Returns clean JSON (no markdown or formatting junk).
- Fully terminal-based with color-coded outputs for better readability.

---

## 📁 Project Structure

├── post_generator.py # Main script to run the generator
├── .env # Environment file to store your API key (you will create this)
└── README.md # This file


## 📥 How to Install & Run This Project

Follow these steps to clone and run the project locally:

### ✅ 1. Clone the Repository

```bash
git clone https://github.com/sahejsingh1/AI-Post-Generator.git
cd AI-Post-Generator
```

### ✅ 2. Install Dependencies

google-generativeai
pillow
python-dotenv

### ✅ 3. Get Your Google API Key

Visit the Google AI Studio.

Sign in with your Google account.

Go to API Keys > Create API key.

Copy the key.

### ✅ 4. Create a .env File
In the root of your project, create a file named .env:
```bash
GOOGLE_API_KEY=your_api_key_here

```
Replace your_api_key_here with the API key you copied in step 3.

### ✅ 5. Run the Script
Use the following command to generate a post caption for your image:

```bash
python post_generator.py path/to/your/image.jpg

```

---

## 🛠️ Technologies Used

- Python 3.8+
- [Google Generative AI Python SDK](https://pypi.org/project/google-generativeai/)
- Pillow (PIL)
- argparse
- dotenv

---

## 🧠 How It Works (Implementation Details)

1. **Image Loading**: Loads and verifies the image path using Pillow (PIL).
2. **Gemini Pro Vision**: Sends the image to Google's `gemini-1.5-flash` model.
3. **Prompt Engineering**: Enforces a strict JSON structure (caption, hashtags, emojis).
4. **Parsing**: Cleans any markdown wrappers and safely parses the response into JSON.
5. **Console Output**: Displays caption, hashtags, and emojis with color-coded clarity.

---


