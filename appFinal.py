import os
from flask import Flask, render_template, request, jsonify
import openai

app = Flask(__name__)

# Configura tu API key de forma segura
openai.api_key = os.getenv("OPENAI_API_KEY")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    try:
        prompt = request.form['question']
        completion = openai.Completion.create(engine="gpt-3.5-turbo-instruct",
                                              prompt=prompt,
                                              n=1,
                                              max_tokens=500)
        response = completion.choices[0].text.strip()
        return jsonify({'response': response})
    except Exception as e:
        return jsonify({'response': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5001)
