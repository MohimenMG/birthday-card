# Birthday Card 🎂

An interactive, mobile-friendly Happy Birthday web app built with Streamlit.

## Features
- 3D card-opening animation with floating balloons and confetti
- Microphone blow detection to blow out the birthday candle (with tap fallback)
- Cake slice and custom birthday wish reveal

## Run Locally
```powershell
uv venv --python 3.12
uv pip install -r requirements.txt
uv run --no-project streamlit run app.py
```

## Customize
Edit the `CUSTOMIZE HERE` section at the top of `app.py` to change the recipient name, text, or asset URLs.
