import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Happy Birthday!",
    page_icon="🎂",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ============================================================
# CUSTOMIZE HERE (swap these with your Gemini assets & text)
# ============================================================
RECIPIENT_NAME = "Friend"
BIRTHDAY_MESSAGE = "Wishing you a day full of joy, laughter, and cake!"

# Public placeholder assets (replace with local paths or your own URLs later)
CAKE_IMAGE_URL = "https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/svg/1f382.svg"
GIFT_IMAGE_URL = "https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/svg/1f381.svg"
PHOTO_PLACEHOLDER_URL = "https://picsum.photos/400/300"
AUDIO_URL = "https://actions.google.com/sounds/v1/crowds/battle_crowd_celebrate_stutter.ogg"
# ============================================================

# Hide default Streamlit chrome for a clean mobile single-page look
st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container {padding-top: 1rem; padding-bottom: 1rem; max-width: 480px;}
    </style>
    """,
    unsafe_allow_html=True,
)

html_code = f"""
<!DOCTYPE html>
<html>
<head>
  <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no">
  <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.9.3/dist/confetti.browser.min.js"></script>
  <style>
    * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: linear-gradient(135deg, #fff1eb 0%, #ace0f9 100%);
      min-height: 580px;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
      touch-action: manipulation;
    }}
    .card {{
      background: rgba(255, 255, 255, 0.95);
      border-radius: 24px;
      padding: 28px 20px;
      width: 100%;
      max-width: 380px;
      text-align: center;
      box-shadow: 0 12px 32px rgba(0, 0, 0, 0.12);
    }}
    .hidden {{ display: none; }}
    .hero-img {{
      width: 120px;
      height: 120px;
      object-fit: contain;
      margin: 8px auto 16px;
      animation: float 2.8s ease-in-out infinite;
    }}
    .photo {{
      width: 100%;
      max-height: 180px;
      object-fit: cover;
      border-radius: 16px;
      margin: 12px 0;
    }}
    h1 {{
      font-size: 1.75rem;
      margin: 8px 0;
      color: #222;
    }}
    p {{
      font-size: 1rem;
      line-height: 1.5;
      color: #555;
      margin: 0 0 20px;
    }}
    button {{
      touch-action: manipulation;
      background: linear-gradient(135deg, #ff6b6b, #ff8e53);
      color: white;
      border: none;
      border-radius: 999px;
      padding: 14px 28px;
      font-size: 1.05rem;
      font-weight: 600;
      cursor: pointer;
      width: 100%;
      box-shadow: 0 6px 16px rgba(255, 107, 107, 0.35);
      transition: transform 0.1s ease;
    }}
    button:active {{ transform: scale(0.96); }}
    .secondary-btn {{
      background: linear-gradient(135deg, #667eea, #764ba2);
      box-shadow: 0 6px 16px rgba(102, 126, 234, 0.35);
      margin-top: 10px;
    }}
    @keyframes float {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-8px); }}
    }}
  </style>
</head>
<body>
  <div id="intro" class="card">
    <img class="hero-img" src="{GIFT_IMAGE_URL}" alt="Gift" />
    <h1>A Surprise for {RECIPIENT_NAME}!</h1>
    <p>Tap below to open your birthday card.</p>
    <button onclick="openCard()">Tap to Open 🎁</button>
  </div>

  <div id="main" class="card hidden">
    <img class="hero-img" src="{CAKE_IMAGE_URL}" alt="Cake" />
    <h1>Happy Birthday, {RECIPIENT_NAME}! 🎉</h1>
    <img class="photo" src="{PHOTO_PLACEHOLDER_URL}" alt="Memory" />
    <p>{BIRTHDAY_MESSAGE}</p>
    <button onclick="burst()">More Confetti! 🎊</button>
    <button class="secondary-btn" onclick="playAudio()">Play Sound 🔊</button>
  </div>

  <audio id="bgm" src="{AUDIO_URL}" preload="auto"></audio>

  <script>
    function burst() {{
      confetti({{ particleCount: 90, spread: 70, origin: {{ y: 0.6 }} }});
    }}
    function playAudio() {{
      const audio = document.getElementById("bgm");
      audio.currentTime = 0;
      audio.play().catch(() => {{}});
    }}
    function openCard() {{
      document.getElementById("intro").classList.add("hidden");
      document.getElementById("main").classList.remove("hidden");
      playAudio();
      burst();
    }}
  </script>
</body>
</html>
"""

components.html(html_code, height=620, scrolling=False)
