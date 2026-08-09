import base64

img_files = ['input_file_0.png', 'input_file_1.png', 'input_file_2.png', 'input_file_3.png']

b64_list = []
for fpath in img_files:
    with open(fpath, 'rb') as f:
        b64_list.append("data:image/png;base64," + base64.b64encode(f.read()).decode('utf-8'))

html_content = """<!DOCTYPE html>
<html lang="so">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Birthday Gift - For My Special One</title>
  <link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@600;700&family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-gradient: linear-gradient(135deg, #fdfbfb 0%, #ebedee 100%);
      --card-bg: #ffffff;
      --primary: #e63946;
      --primary-hover: #d62828;
      --accent: #ffb703;
      --text: #2b2d42;
      --text-muted: #6c757d;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background: #f0e6df;
      background-image: radial-gradient(#e2d2c3 1px, transparent 1px);
      background-size: 20px 20px;
      color: var(--text);
      font-family: 'Poppins', sans-serif;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
      padding: 20px;
    }

    .container {
      background: var(--card-bg);
      border-radius: 24px;
      padding: 35px 25px;
      max-width: 480px;
      width: 100%;
      text-align: center;
      box-shadow: 0 20px 40px rgba(0,0,0,0.08);
      border: 1px solid rgba(255, 255, 255, 0.8);
      position: relative;
      overflow: hidden;
    }

    .screen {
      display: none;
      animation: fadeIn 0.4s ease-in-out forwards;
    }

    .screen.active {
      display: block;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(10px); }
      to { opacity: 1; transform: translateY(0); }
    }

    h1 {
      font-family: 'Dancing Script', cursive;
      font-size: 2.5rem;
      margin-bottom: 12px;
      color: var(--primary);
    }

    h2 {
      font-family: 'Dancing Script', cursive;
      font-size: 2rem;
      color: #b71c1c;
      margin-bottom: 15px;
    }

    p {
      font-size: 1rem;
      margin-bottom: 20px;
      color: var(--text-muted);
      line-height: 1.6;
    }

    .btn-group {
      display: flex;
      gap: 15px;
      justify-content: center;
      margin-top: 20px;
    }

    button {
      background: linear-gradient(45deg, #e63946, #ff6b6b);
      color: white;
      border: none;
      padding: 14px 28px;
      border-radius: 30px;
      font-size: 1rem;
      font-weight: 600;
      cursor: pointer;
      box-shadow: 0 4px 15px rgba(230, 57, 70, 0.3);
      transition: all 0.3s ease;
    }

    button:hover {
      transform: translateY(-3px);
      box-shadow: 0 6px 20px rgba(230, 57, 70, 0.4);
    }

    button.secondary {
      background: #e9ecef;
      color: #495057;
      box-shadow: none;
    }

    button.secondary:hover {
      background: #dee2e6;
    }

    .grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 18px;
      margin-top: 25px;
    }

    .grid-item {
      background: #fff8f8;
      border: 2px solid #ffe3e3;
      border-radius: 20px;
      padding: 25px 15px;
      font-size: 2.2rem;
      cursor: pointer;
      transition: all 0.3s ease;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 8px;
    }

    .grid-item span {
      font-size: 0.85rem;
      font-weight: 600;
      color: #555;
      font-family: 'Poppins', sans-serif;
    }

    .grid-item:hover {
      transform: translateY(-5px);
      border-color: var(--primary);
      box-shadow: 0 8px 20px rgba(230, 57, 70, 0.15);
    }

    .home-btn {
      margin-top: 25px;
      background: #fff0f0;
      color: var(--primary);
      font-size: 1.2rem;
      padding: 10px 20px;
      border-radius: 50px;
      box-shadow: none;
    }

    .home-btn:hover {
      background: var(--primary);
      color: white;
    }

    /* Real Photo Gallery Frame Styles */
    .photo-gallery {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 12px;
      margin: 15px 0;
    }

    .photo-frame {
      background: #fff;
      padding: 8px 8px 20px 8px;
      border-radius: 8px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.12);
      transform: rotate(-2deg);
      transition: transform 0.3s ease;
    }

    .photo-frame:nth-child(even) {
      transform: rotate(2deg);
    }

    .photo-frame:hover {
      transform: scale(1.05) rotate(0deg);
      z-index: 10;
    }

    .photo-frame img {
      width: 100%;
      height: 140px;
      object-fit: cover;
      border-radius: 4px;
    }

    .photo-caption {
      font-family: 'Dancing Script', cursive;
      font-size: 1rem;
      color: #444;
      margin-top: 6px;
    }

    /* Love Letter Styles */
    .letter-box {
      background: #fffdf9;
      border: 1px solid #f3e5d8;
      border-left: 4px solid var(--primary);
      border-radius: 12px;
      padding: 20px;
      text-align: left;
      box-shadow: inset 0 0 10px rgba(0,0,0,0.02);
      margin-bottom: 15px;
    }

    .poem-somali {
      font-style: italic;
      color: #8b0000;
      border-bottom: 1px dashed #e0e0e0;
      padding-bottom: 15px;
      margin-bottom: 15px;
      line-height: 1.8;
      font-size: 0.95rem;
    }

    .letter-english {
      font-size: 0.95rem;
      color: #333;
      line-height: 1.7;
    }

    /* Future Plans Cards */
    .cards-row {
      display: flex;
      flex-direction: column;
      gap: 12px;
      margin-top: 15px;
    }

    .mini-card {
      background: #ffffff;
      border: 1px solid #ffe0e0;
      border-left: 4px solid #e63946;
      border-radius: 12px;
      padding: 12px 16px;
      text-align: left;
      box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    .mini-card h4 {
      color: var(--primary);
      font-size: 0.95rem;
      margin-bottom: 3px;
    }

    .mini-card p {
      font-size: 0.85rem;
      margin: 0;
      color: #666;
    }

    input[type="date"] {
      padding: 12px 18px;
      border-radius: 12px;
      border: 2px solid #ffd3d3;
      font-size: 1rem;
      outline: none;
      margin-bottom: 15px;
      width: 80%;
      text-align: center;
    }

    input[type="date"]:focus {
      border-color: var(--primary);
    }
  </style>
</head>
<body>

  <div class="container">
    
    <!-- Screen 1: Welcome -->
    <div id="screen-welcome" class="screen active">
      <div style="font-size: 3.5rem; margin-bottom: 10px;">👑</div>
      <h1>Hello My Love!</h1>
      <p>A special surprise created just for you. Are you ready to see your birthday gift?</p>
      <div class="btn-group">
        <button onclick="goTo('screen-menu')">YES PLEASE ❤️</button>
        <button class="secondary" onclick="alert('You can\'t say no to love! 😊 Click YES!')">NO THANKS 🙈</button>
      </div>
    </div>

    <!-- Screen 2: Main Menu -->
    <div id="screen-menu" class="screen">
      <h1>THESE ARE FOR YOU!</h1>
      <p>Explore your gifts below, my queen!</p>
      <div class="grid">
        <div class="grid-item" onclick="goTo('screen-photos')">
          📸
          <span>Memories</span>
        </div>
        <div class="grid-item" onclick="goTo('screen-letter')">
          💌
          <span>Love Letter</span>
        </div>
        <div class="grid-item" onclick="goTo('screen-lock')">
          🔒
          <span>Surprise</span>
        </div>
        <div class="grid-item" onclick="goTo('screen-flowers')">
          🌹
          <span>Flowers</span>
        </div>
      </div>
    </div>

    <!-- Screen 3: Flowers -->
    <div id="screen-flowers" class="screen">
      <h1>THIS IS FOR YOU</h1>
      <div style="margin: 20px 0;">
        <img src="https://images.unsplash.com/photo-1518709268805-4e9042af9f23?auto=format&fit=crop&w=600&q=80" alt="Red Roses" style="width:100%; height:220px; object-fit:cover; border-radius:16px; box-shadow:0 8px 20px rgba(0,0,0,0.15);">
      </div>
      <h2>Your Favorite Bouquet</h2>
      <p style="font-style: italic; color: #444;">"Soft, beautiful, and rare—just like your heart and your smile."</p>
      <button class="home-btn" onclick="goTo('screen-menu')">🏠 Back to Home</button>
    </div>

    <!-- Screen 4: Real Photo Memories -->
    <div id="screen-photos" class="screen">
      <h1>Captured Memories</h1>
      <p>Real beautiful moments of the most precious person ✨</p>
      
      <div class="photo-gallery">
        <div class="photo-frame">
          <img src="{IMG_0}" alt="Memory 1">
          <div class="photo-caption">My Heart 💖</div>
        </div>
        <div class="photo-frame">
          <img src="{IMG_1}" alt="Memory 2">
          <div class="photo-caption">Pure Beauty 🌸</div>
        </div>
        <div class="photo-frame">
          <img src="{IMG_2}" alt="Memory 3">
          <div class="photo-caption">Sweet Smile 😊</div>
        </div>
        <div class="photo-frame">
          <img src="{IMG_3}" alt="Memory 4">
          <div class="photo-caption">My Queen 👑</div>
        </div>
      </div>

      <button class="home-btn" onclick="goTo('screen-menu')">🏠 Back to Home</button>
    </div>

    <!-- Screen 5: Love Letter & Poem -->
    <div id="screen-letter" class="screen">
      <h1>Happiest Birthday My Love!</h1>
      
      <div class="letter-box">
        <!-- Somali Poem -->
        <div class="poem-somali">
          <strong>🌹 Gabay Jacayl Ah:</strong><br>
          "Muuqaalkaagu waa nuur,<br>
          Manka iyo naftaydaay,<br>
          Adaa bogayga buuxsho,<br>
          Biyo dhaca naftaayiyow,<br>
          Birthday-kaaga maanta ah,<br>
          Koor keenay ubaxiyo,<br>
          Baqshiish jacayl oo dhab ah!"
        </div>

        <!-- Sweet English Message -->
        <div class="letter-english">
          <strong>Dearest Love,</strong><br>
          I feel so truly blessed to walk through life with you by my side. Even the smallest moments feel magical when I'm with you. You make ordinary days feel deeply meaningful and bright.<br><br>
          I hope this new year of your life brings you endless peace, boundless joy, and everything your beautiful heart desires. You deserve the world and so much more.<br><br>
          <em>With all my heart and eternal love,<br>Forever Yours ❤️</em>
        </div>
      </div>

      <button class="home-btn" onclick="goTo('screen-menu')">🏠 Back to Home</button>
    </div>

    <!-- Screen 6: Lock & Future Plans -->
    <div id="screen-lock" class="screen">
      <h1>One Last Surprise...</h1>
      <p>Enter your birth date to unlock what awaits us! 🎁</p>
      
      <input type="date" id="bdayInput"><br>
      <button onclick="unlockSurprise()">UNLOCK SURPRISE 🔑</button>

      <div id="future-plans" style="display: none; margin-top: 25px;">
        <h2>Our Future Plans</h2>
        <div class="cards-row">
          <div class="mini-card">
            <h4>❤️ The First Hug</h4>
            <p>No more screens separating us. Just you and me together.</p>
          </div>
          <div class="mini-card">
            <h4>🏡 Our Little Dream House</h4>
            <p>Peaceful mornings, warm tea, and late-night talks together.</p>
          </div>
          <div class="mini-card">
            <h4>✈️ Side by Side Always</h4>
            <p>New places to explore, new memories to build, forever loving you.</p>
          </div>
        </div>
      </div>

      <br>
      <button class="home-btn" onclick="goTo('screen-menu')">🏠 Back to Home</button>
    </div>

  </div>

  <script>
    function goTo(screenId) {
      document.querySelectorAll('.screen').forEach(function(s) {
        s.classList.remove('active');
      });
      document.getElementById(screenId).classList.add('active');
    }

    function unlockSurprise() {
      var dateVal = document.getElementById('bdayInput').value;
      if (dateVal) {
        document.getElementById('future-plans').style.display = 'block';
      } else {
        alert('Fadlan dooro taariikhda dhalashadaada! ❤️');
      }
    }
  </script>
</body>
</html>
""".replace("{IMG_0}", b64_list[0]).replace("{IMG_1}", b64_list[1]).replace("{IMG_2}", b64_list[2]).replace("{IMG_3}", b64_list[3])

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("index.html successfully generated!")