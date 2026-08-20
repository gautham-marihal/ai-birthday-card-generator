# 🎨 AI Birthday Card Generator

A Streamlit web app that generates a custom birthday card by combining AI image generation with a personalized text overlay. Describe the scene you want, add your birthday message, and get a downloadable card in seconds.

## Features

- **AI-generated artwork** — describe any scene (e.g. "a cute bunny with balloons in a park") and the app generates a matching image using OpenAI's image generation API
- **Custom message overlay** — your birthday wish is automatically centered and rendered onto the card using Pillow
- **Instant preview** — see the finished card directly in the browser
- **One-click download** — save the final card as a PNG
- **Cross-platform font rendering** — bundles its own font file so text renders consistently on Windows, macOS, and Linux deployments

## How It Works

1. User enters an image prompt and a birthday message
2. On clicking Generate my Card, the app sends the prompt to OpenAI's image generation tool via the Responses API
3. The returned image is decoded from base64 and opened with Pillow
4. A white canvas strip is added below the image, and the birthday message is drawn onto it, centered horizontally using text bounding-box calculations
5. The final composited card is displayed in the app and offered as a PNG download

## Tech Stack

| Component | Purpose |
|---|---|
| Streamlit | Web app framework and UI |
| OpenAI API | AI image generation |
| Pillow (PIL) | Image composition and text rendering |
| python-dotenv | Loading API keys from environment variables |

## Installation

1. Clone the repository

```
git clone https://github.com/gautham-marihal/ai-birthday-card-generator.git
cd ai-birthday-card-generator
```

2. Install dependencies

```
pip install -r requirements.txt
```

3. Set up your API key

Create a `.env` file in the project root:

```
OPENAI_API_KEY=your_openai_api_key_here
```

4. Run the app

```
streamlit run code.py
```

The app will open automatically in your browser at `http://localhost:8501`

## Usage

1. Enter a description for the card's artwork (e.g. "a golden retriever wearing a party hat")
2. Enter your birthday message (e.g. "Happy Birthday!!!")
3. Click Generate my Card
4. Preview the generated card and click Download birthday card to save it as a PNG

## Project Structure

```
ai-birthday-card-generator/
├── code.py                 # Main Streamlit app
├── Poppins/
│   └── Poppins-Bold.ttf    # Bundled font used for card text overlay
├── requirements.txt        # Python dependencies
├── .env                     # API key (not committed — create this yourself)
└── README.md
```

## Requirements

- Python 3.8+
- An OpenAI API key with access to image generation

## Possible Future Improvements

- Support for multiple card templates or layout styles
- Font and text color customization from the UI
- Support for adding a recipient's name separately from the message
- Retry/timeout handling for API calls

## Author

Made by Gautham A Marihal
