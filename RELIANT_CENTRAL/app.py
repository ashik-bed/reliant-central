import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Reliant Central", layout="wide")

html_code = """
<!DOCTYPE html>
<html>
<head>
<style>
:root {
  --maroon: #7b1e2b;
  --light: #ffffff;
  --soft: #f6f6f6;
  --text: #444;
}

body {
  margin: 0;
  font-family: "Segoe UI", Arial, sans-serif;
  background: var(--soft);
  padding: 30px 20px;
}

.header {
  text-align: center;
  margin-bottom: 25px;
}

.header h1 {
  margin: 0;
  color: var(--maroon);
  font-size: 28px;
  font-weight: 700;
}

.header p {
  margin-top: 6px;
  font-size: 14px;
  color: #666;
}

.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 18px;
  max-width: 900px;
  margin: auto;
}

.card {
  background: var(--light);
  border-radius: 14px;
  padding: 25px 10px;
  text-align: center;
  cursor: pointer;
  border: 2px solid var(--maroon);
  min-height: 120px;
  transition: all 0.25s ease;
}

.card:hover {
  background: var(--maroon);
  transform: translateY(-3px);
  box-shadow: 0 6px 16px rgba(123,30,43,0.35);
}

.icon {
  font-size: 30px;
  margin-bottom: 10px;
  color: var(--maroon);
  transition: 0.25s;
}

.title {
  font-size: 16px;
  font-weight: 600;
  color: var(--maroon);
  transition: 0.25s;
}

.card:hover .icon,
.card:hover .title {
  color: #ffffff;
}

footer {
  text-align: center;
  margin-top: 35px;
  font-size: 12px;
  color: #888;
}
</style>

<script>
function openLink(url){
    window.open(url,"_blank")
}
</script>
</head>

<body>

<div class="header">
<h1>Reliant Central</h1>
<p>Select your workspace</p>
</div>

<div class="grid">

<div class="card" onclick="openLink('https://lookerstudio.google.com/reporting/c9cd18b7-5705-44a2-95a0-21268c71d08b')">
<div class="icon">📊</div>
<div class="title">Dashboard</div>
</div>

<div class="card" onclick="openLink('https://script.google.com/macros/s/AKfycbzIuHKK0AZUE811WDtrUOHfQYrytaCBhzJyJ9fcvolMZTMK19reXvpE56KaVpV3ZaqP/exec')">
<div class="icon">📋</div>
<div class="title">Marketing Data</div>
</div>

<div class="card" onclick="openLink('https://script.google.com/macros/s/AKfycbz3FHlRUGgyEKmwvxYnJ_kc5DMm0WCbFUX4hpW4KV800qZNXc_3_DSyBFhpJoK3CwDt/exec')">
<div class="icon">📣</div>
<div class="title">Marketing Entry</div>
</div>

<div class="card" onclick="openLink('https://script.google.com/macros/s/AKfycbwl9zzxA6OaIqfYypiIMLxrV3ZCrbjnfccEwZJI5luLwElxY09ji42Pk_wec0O19wsQ4w/exec')">
<div class="icon">📥</div>
<div class="title">TA Entry</div>
</div>

<div class="card" onclick="openLink('https://script.google.com/macros/s/AKfycbyvnOUSpKfuiYZTDWDlxZkHySbuGofVX3OrtfcBeHYK-00AeB_kKkAh26AiB3r4rH6b6A/exec')">
<div class="icon">🧳</div>
<div class="title">Travel Log</div>
</div>

<div class="card" onclick="openLink('https://growthtrackerv3-ashik-rcil.streamlit.app/')">
<div class="icon">📈</div>
<div class="title">Growth Analyzer</div>
</div>

<div class="card" onclick="openLink('https://script.google.com/macros/s/AKfycbz5gHWccICUuXMoMHTl5vBjlv5lMksD7GCkHXcHtTKTp1pi2pIU9hgSOSZMUsaDYy8jOQ/exec')">
<div class="icon">💰</div>
<div class="title">P2P</div>
</div>

</div>

<footer>© Reliant Central</footer>

</body>
</html>
"""

components.html(html_code, height=650, scrolling=False)
