from base64 import b64encode
from pathlib import Path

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
RECIPIENT_NAME = "HABOBA"
FINAL_QUESTION = "Did you wish for a Pepperoni Hot Honey Stracciatella? 🍕"

# Public placeholder assets (replace with local paths or your own URLs later)
GIFT_IMAGE_URL = "https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/svg/1f381.svg"
CAKE_SLICE_URL = "https://cdn.jsdelivr.net/gh/twitter/twemoji@14.0.2/assets/svg/1f370.svg"
COVER_IMAGE_PATH = Path(__file__).with_name("assets") / "haboba-cover.png"
PIZZA_IMAGE_PATH = Path(__file__).with_name("assets") / "pizza-slice.png"
AUDIO_URL = "https://actions.google.com/sounds/v1/crowds/battle_crowd_celebrate_stutter.ogg"

# Mic blow sensitivity (lower = easier to trigger, higher = requires louder blow)
MIC_THRESHOLD = 45
# ============================================================

st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .block-container {padding-top: 0.5rem; padding-bottom: 0.5rem; max-width: 480px;}
    </style>
    """,
    unsafe_allow_html=True,
)

cover_image = b64encode(COVER_IMAGE_PATH.read_bytes()).decode("ascii")
pizza_image = b64encode(PIZZA_IMAGE_PATH.read_bytes()).decode("ascii")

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
      background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
      min-height: 620px;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
      overflow: hidden;
      touch-action: manipulation;
    }}

    /* Floating Balloons */
    .balloon {{
      position: fixed;
      bottom: -80px;
      width: 36px;
      height: 44px;
      border-radius: 50% 50% 50% 50% / 45% 45% 55% 55%;
      opacity: 0.85;
      pointer-events: none;
      animation: floatUp linear forwards;
      z-index: 1;
    }}
    @keyframes floatUp {{
      to {{ transform: translateY(-750px) rotate(12deg); opacity: 0; }}
    }}

    /* 3D Card Container */
    .scene {{
      width: 100%;
      max-width: 360px;
      height: 540px;
      perspective: 1200px;
      z-index: 2;
    }}
    .card-3d {{
      width: 100%;
      height: 100%;
      position: relative;
      transform-style: preserve-3d;
      transition: transform 0.9s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .card-3d.is-open {{
      transform: rotateY(180deg);
    }}
    .face {{
      position: absolute;
      inset: 0;
      backface-visibility: hidden;
      -webkit-backface-visibility: hidden;
      border-radius: 24px;
      padding: 28px 20px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.4);
    }}
    .front {{
      background:
        linear-gradient(180deg, #291d26 0%, transparent 28%, transparent 58%, #291d26 81%),
        url("data:image/png;base64,{cover_image}") center 34% / 100% auto no-repeat,
        #291d26;
      justify-content: flex-end;
      color: #fff;
      cursor: pointer;
    }}
    .front .hero-img {{
      position: absolute;
      top: 24px;
      width: 54px;
      height: 54px;
    }}
    .back {{
      background: rgba(255, 255, 255, 0.97);
      color: #222;
      transform: rotateY(180deg);
      justify-content: space-between;
    }}

    .stage {{
      width: 100%;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      transition: opacity 0.5s ease, transform 0.5s ease;
    }}
    .hidden {{ display: none !important; }}

    .hero-img {{
      width: 120px;
      height: 120px;
      object-fit: contain;
      animation: bob 2.6s ease-in-out infinite;
    }}
    .pizza-slice {{ width: 164px; height: 140px; }}
    @keyframes bob {{
      0%, 100% {{ transform: translateY(0); }}
      50% {{ transform: translateY(-8px); }}
    }}

    h1 {{ font-size: 1.55rem; margin: 10px 0 6px; }}
    p {{ font-size: 1rem; line-height: 1.45; margin: 0 0 12px; color: inherit; }}
    .back p {{ color: #555; }}

    /* CSS Cake + Candle */
    .cake-wrap {{
      display: flex;
      flex-direction: column;
      align-items: center;
      margin: 12px 0;
      cursor: pointer;
    }}
    .candle-row {{
      display: flex;
      gap: 18px;
    }}
    .candle {{
      display: flex;
      flex-direction: column;
      align-items: center;
      margin-bottom: -2px;
      z-index: 2;
    }}
    .flame {{
      width: 16px;
      height: 24px;
      background: radial-gradient(circle at 50% 70%, #fff7b2, #ff9800 60%, #ff5722);
      border-radius: 50% 50% 50% 50% / 60% 60% 40% 40%;
      box-shadow: 0 0 16px #ff9800;
      animation: flicker 0.25s infinite alternate;
      transition: opacity 0.3s, transform 0.3s;
    }}
    .flame.out {{
      opacity: 0;
      transform: scale(0.2);
    }}
    .candle-body {{
      width: 12px;
      height: 30px;
      background: repeating-linear-gradient(45deg, #ff6b6b, #ff6b6b 5px, #fff 5px, #fff 10px);
      border-radius: 4px 4px 0 0;
    }}
    @keyframes flicker {{
      from {{ transform: scale(1) rotate(-2deg); }}
      to {{ transform: scale(1.06) rotate(2deg); }}
    }}
    .cake-top {{
      width: 130px;
      height: 22px;
      background: #ff9ebb;
      border-radius: 12px 12px 4px 4px;
      position: relative;
    }}
    .cake-body {{
      width: 130px;
      height: 54px;
      background: #f4a261;
      border-radius: 0 0 12px 12px;
      border-top: 6px solid #e76f51;
    }}
    .cake-plate {{
      width: 164px;
      height: 12px;
      background: #e0e0e0;
      border-radius: 999px;
      margin-top: 2px;
      box-shadow: 0 4px 8px rgba(0,0,0,0.12);
    }}

    .mic-status {{
      font-size: 0.85rem;
      color: #ff6b6b;
      font-weight: 600;
      margin-top: 8px;
    }}

    button {{
      touch-action: manipulation;
      background: linear-gradient(135deg, #ff6b6b, #ff8e53);
      color: #fff;
      border: none;
      border-radius: 999px;
      padding: 13px 24px;
      font-size: 1rem;
      font-weight: 600;
      width: 100%;
      cursor: pointer;
      box-shadow: 0 6px 16px rgba(255, 107, 107, 0.35);
    }}
    button:active {{ transform: scale(0.96); }}
    .front-btn {{
      background: #fff;
      color: #ff6b6b;
      margin-top: 16px;
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.18);
    }}
  </style>
</head>
<body>
  <div class="scene">
    <div id="card" class="card-3d">
      <!-- Front Cover -->
      <div class="face front" onclick="openCard()">
        <img class="hero-img" src="{GIFT_IMAGE_URL}" alt="Gift" />
        <h1>{RECIPIENT_NAME.title()}</h1>
        <p>You have a special birthday card waiting!</p>
        <button class="front-btn">Tap to Open</button>
      </div>

      <!-- Inside Card -->
      <div class="face back">
        <h1>Happy Birthday, {RECIPIENT_NAME}! 🎉</h1>

        <!-- Stage 1: Cake + Candle + Mic Blow -->
        <div id="stageCake" class="stage">
          <div class="cake-wrap" onclick="blowCandle()">
            <div class="candle-row">
              <div class="candle">
                <div class="flame"></div>
                <div class="candle-body"></div>
              </div>
              <div class="candle">
                <div class="flame"></div>
                <div class="candle-body"></div>
              </div>
              <div class="candle">
                <div class="flame"></div>
                <div class="candle-body"></div>
              </div>
            </div>
            <div class="cake-top"></div>
            <div class="cake-body"></div>
            <div class="cake-plate"></div>
          </div>
          <p><strong>Make a wish and blow into the mic! 🌬️</strong></p>
          <div id="micStatus" class="mic-status">Listening for your blow... 🎤</div>
        </div>

        <!-- Stage 2: One Cake Piece -->
        <div id="stageSlice" class="stage hidden">
          <img class="hero-img" src="{CAKE_SLICE_URL}" alt="Cake Slice" />
          <p><strong>Here's a slice for you! 🍰</strong></p>
        </div>

        <!-- Stage 3: Final Question -->
        <div id="stagePizza" class="stage hidden">
          <img class="hero-img pizza-slice" src="data:image/png;base64,{pizza_image}" alt="Pepperoni pizza slice" />
          <p><strong>{FINAL_QUESTION}</strong></p>
        </div>

        <button onclick="burst()">More Confetti! 🎊</button>
      </div>
    </div>
  </div>

  <audio id="bgm" src="{AUDIO_URL}" preload="auto"></audio>

  <script>
    let opened = false;
    let blown = false;
    let micStream = null;

    function burst() {{
      confetti({{ particleCount: 90, spread: 75, origin: {{ y: 0.6 }} }});
    }}

    function spawnBalloons() {{
      const colors = ['#ff6b6b', '#ffd93d', '#6bcb77', '#4d96ff', '#c77dff'];
      for (let i = 0; i < 10; i++) {{
        setTimeout(() => {{
          const b = document.createElement('div');
          b.className = 'balloon';
          b.style.left = Math.random() * 90 + 'vw';
          b.style.background = colors[i % colors.length];
          b.style.animationDuration = (3.5 + Math.random() * 2.5) + 's';
          document.body.appendChild(b);
          setTimeout(() => b.remove(), 6500);
        }}, i * 250);
      }}
    }}

    function startMic() {{
      if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {{
        document.getElementById('micStatus').innerText = 'Tap the cake to blow it out!';
        return;
      }}
      navigator.mediaDevices.getUserMedia({{ audio: true }}).then(stream => {{
        micStream = stream;
        const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
        const analyser = audioCtx.createAnalyser();
        const mic = audioCtx.createMediaStreamSource(stream);
        mic.connect(analyser);
        analyser.fftSize = 256;
        const data = new Uint8Array(analyser.frequencyBinCount);

        function checkVolume() {{
          if (blown) return;
          analyser.getByteFrequencyData(data);
          let sum = 0;
          for (let i = 0; i < data.length; i++) sum += data[i];
          const avg = sum / data.length;
          if (avg > {MIC_THRESHOLD}) {{
            blowCandle();
            return;
          }}
          requestAnimationFrame(checkVolume);
        }}
        checkVolume();
      }}).catch(() => {{
        document.getElementById('micStatus').innerText = 'Mic blocked — tap the cake to blow it out!';
      }});
    }}

    function openCard() {{
      if (opened) return;
      opened = true;
      document.getElementById('card').classList.add('is-open');
      const audio = document.getElementById('bgm');
      audio.play().catch(() => {{}});
      burst();
      spawnBalloons();
      startMic();
    }}

    function blowCandle() {{
      if (blown) return;
      blown = true;
      if (micStream) {{
        micStream.getTracks().forEach(t => t.stop());
      }}
      document.querySelectorAll('.candle-row .flame').forEach(flame => flame.classList.add('out'));
      document.getElementById('micStatus').innerText = 'Wish made! ✨';
      burst();

      // Transition 1: Cake -> One Cake Piece
      setTimeout(() => {{
        document.getElementById('stageCake').classList.add('hidden');
        document.getElementById('stageSlice').classList.remove('hidden');
        burst();
      }}, 900);

      // Transition 2: One Cake Piece -> Pepperoni Hot Honey Stracciatella
      setTimeout(() => {{
        document.getElementById('stageSlice').classList.add('hidden');
        document.getElementById('stagePizza').classList.remove('hidden');
        burst();
      }}, 3000);
    }}
  </script>
</body>
</html>
"""

components.html(html_code, height=640, scrolling=False)
