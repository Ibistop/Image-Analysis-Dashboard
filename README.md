# 🖼️ Image Analysis Dashboard

An intelligent image analysis application built with Streamlit and OpenGradient's distributed AI models.

## Features

- **Multiple Analysis Types**: Object detection, image description, scene analysis, and text extraction
- **Model Selection**: Choose between different vision models available through OpenGradient
- **Interactive UI**: Clean, intuitive interface for uploading and analyzing images
- **Export Results**: Download analysis reports as text files
- **Real-time Processing**: Fast inference powered by distributed computing

## Prerequisites

- Python 3.8+
- OpenGradient SDK installed and configured
- OpenGradient API key

## Installation

1. **Clone or navigate to this project directory**

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENGRADIENT_API_KEY
   ```

## Running the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

1. Upload an image (JPG, PNG, WebP, or BMP)
2. Select the analysis types you want (Object Detection, Description, Scene Analysis, Text Extraction)
3. Choose your preferred model
4. Click "Analyze Image"
5. View results and optionally export as a text report

## Deployment

### Deploy to Streamlit Cloud

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repository
4. Add your `OPENGRADIENT_API_KEY` in Secrets
5. Deploy!

### Environment Variables for Production

In Streamlit Cloud, add secrets in `.streamlit/secrets.toml`:
```toml
OPENGRADIENT_API_KEY = "your_api_key_here"
```

## Project Structure

```
.
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Example environment variables
├── .gitignore            # Git ignore rules
└── README.md             # This file
```

## Troubleshooting

- **API Key not found**: Make sure your `.env` file is in the root directory with `OPENGRADIENT_API_KEY` set
- **Connection errors**: Verify your internet connection and API key validity
- **Image upload issues**: Ensure your image is in a supported format (JPG, PNG, WebP, BMP)

## Next Steps

- Add batch image processing
- Implement caching for repeated analyses
- Add comparison between different models
- Integrate with cloud storage (S3, GCS)
- Add scheduling for automated analysis reports

## License

MIT

## Support

For issues or questions, refer to the OpenGradient documentation or Streamlit docs.
