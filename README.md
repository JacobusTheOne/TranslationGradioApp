---
title: English → Portuguese SRT Translator
emoji: "🎯"
colorFrom: "blue"
colorTo: "green"
sdk: gradio
app_file: app.py
pinned: false
---

<h1 align="center">🎯 English → Portuguese SRT Translator</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Framework-Gradio-blue?style=flat-square" alt="Gradio Badge"/>
  <img src="https://img.shields.io/badge/Model-MarianMT-green?style=flat-square" alt="Model Badge"/>
</p>

<p align="center">
  A lightweight web app that <b>translates subtitle files (.srt)</b> from <b>English to Portuguese</b> using 
  <a href="https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt">Helsinki-NLP MarianMT</a>.
</p>


<h2>✨ Features</h2>
<ul>
  <li>📂 <b>Upload</b> your .srt subtitle file.</li>
  <li>⚡ The app automatically <b>translates all dialogue lines</b> while keeping numbers and timestamps intact.</li>
  <li>📊 Shows a <b>real-time progress bar</b> during translation.</li>
  <li>⬇️ Provides a <b>download button</b> with the translated file (<code>_PT.srt</code>).</li>
</ul>

<hr/>

<h2>🚀 How It Works</h2>
<ol>
  <li>The app loads the pretrained <b>MarianMT English→Portuguese</b> model.</li>
  <li>Text is translated in <b>batches</b> for speed and efficiency.</li>
  <li>Numbers and timing lines are <b>preserved exactly</b>.</li>
</ol>

<hr/>

<h2>💡 Tips</h2>
<ul>
  <li>The first run may take a bit longer while the model downloads (~300 MB).</li>
  <li>Large subtitle files translate faster if the Space is running on a GPU (optional upgrade).</li>
</ul>

<hr/>

<h2>🛠️ Local Development</h2>
<pre>
git clone &lt;this repo&gt;
cd srt_translator
pip install -r requirements.txt
python app.py
</pre>

<p>
Then open <code>http://127.0.0.1:7860</code> in your browser.
</p>

<hr/>

<p align="center">Made with ❤️ using <a href="https://www.gradio.app/">Gradio</a> and <a href="https://huggingface.co/">Hugging Face</a>.</p>
