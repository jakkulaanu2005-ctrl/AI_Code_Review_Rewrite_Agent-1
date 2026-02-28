from flask import Flask, request, jsonify, render_template_string
import os
from groq import Groq

app = Flask(__name__)

GROQ_API_KEY = "YOUR_GROQ_API_KEY_HERE"
client = Groq(api_key=GROQ_API_KEY)

html = """
<!DOCTYPE html>
<html>
<head>
<title>AI Code Review Agent</title>
</head>
<body>
<h2>AI Code Review & Rewrite Agent</h2>

<select id="language">
<option>Python</option>
<option>Java</option>
<option>C++</option>
<option>JavaScript</option>
</select>

<br><br>

<textarea id="code" rows="10" cols="60"></textarea>
<br><br>

<button onclick="review()">Review Code</button>

<pre id="output"></pre>

<script>
async function review() {
    const code = document.getElementById("code").value;
    const language = document.getElementById("language").value;

    const res = await fetch("/review", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({code, language})
    });

    const data = await res.json();
    document.getElementById("output").innerText = data.result;
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(html)

@app.route("/review", methods=["POST"])
def review():
    data = request.json
    code = data["code"]
    language = data["language"]

    prompt = f"Review this {language} code and suggest improvements:\\n{code}"

    response = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[{"role": "user", "content": prompt}],
    )

    return jsonify({"result": response.choices[0].message.content})

app.run(host="0.0.0.0", port=81)