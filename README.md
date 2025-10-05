<!DOCTYPE html>
<html>
<head>
</head>
<body>
  
<h1 align="center">LinkedIn Post Generator 🤖</h1>

<p align="center">
  <i>A Python script that generates professional LinkedIn posts using AI</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/AI-Powered-orange.svg" alt="AI Powered">
</p>

<hr>

<h2>🚀 Features</h2>

<ul>
  <li><strong>AI-Powered Content</strong>: Generates professional LinkedIn posts using Llama model</li>
  <li><strong>Business-Focused</strong>: Tailored for professional and business content</li>
  <li><strong>Simple Interface</strong>: Easy-to-use command-line interface</li>
  <li><strong>Modular Design</strong>: Built with reusable components</li>
</ul>

<h2>📦 Installation</h2>

<h3>1. Clone the repository</h3>
<pre><code>git clone https://github.com/corvuscodex/linkedin-post-generator.git
cd linkedin-post-generator</code></pre>

<h3>2. Install dependencies</h3>
<pre><code>pip install -r requirements.txt</code></pre>

<h2>📋 Prerequisites</h2>

<ul>
  <li>Python 3.7+</li>
  <li>Access to Llama model (via <code>utils.run_llama</code>)</li>
  <li>Required dependencies (specified in <code>requirements.txt</code>)</li>
</ul>

<h2>💻 Usage</h2>

<h3>Basic Usage</h3>
<pre><code>python linkedin_post_generator.py</code></pre>
<p>Then enter your business topic when prompted.</p>

<h3>Example</h3>
<pre><code>python linkedin_post_generator.py
Business topic: artificial intelligence in healthcare</code></pre>

<h3>Function Usage</h3>
<p>You can also import and use the function directly:</p>
<pre><code>from linkedin_post_generator import linkedin_post

# Generate a post
post = linkedin_post("digital transformation")
print(post)</code></pre>

<h2>📁 Project Structure</h2>
<pre><code>linkedin-post-generator/
├── linkedin_post_generator.py  # Main script
├── utils.py                   # Utility functions (including run_llama)
├── requirements.txt           # Python dependencies
└── README.md                  # This file</code></pre>

<h2>🔧 Code Overview</h2>

<h3>Main Function</h3>
<pre><code>def linkedin_post(topic):
    prompt = f"Write a professional LinkedIn post about:\n{topic}"
    return run_llama(prompt)</code></pre>

<h3>Key Components</h3>
<ul>
  <li><code>linkedin_post()</code>: Main function that generates LinkedIn posts</li>
  <li><code>run_llama()</code>: AI model interface (from utils module)</li>
  <li>Interactive command-line interface</li>
</ul>

<h2>🤝 Contributing</h2>

<p>We welcome contributions! Please feel free to submit pull requests or open issues for:</p>
<ul>
  <li>Improving post quality</li>
  <li>Adding new features</li>
  <li>Enhancing the prompt engineering</li>
  <li>Bug fixes</li>
</ul>

<h2>📄 License</h2>

<p>This project is licensed under the MIT License - see the LICENSE file for details.</p>

<h2>⚠️ Disclaimer</h2>

<p>This tool generates AI-powered content. Please review and customize the generated posts before publishing to ensure they align with your personal brand and professional standards.</p>

<hr>

<p align="center">
  <strong>Note:</strong> Make sure you have proper access to the Llama model and comply with any usage terms and conditions of the AI service you're using.
</p>

</body>
</html>
