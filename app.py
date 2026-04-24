from flask import Flask, render_template, request
from rake_nltk import Rake

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/procesar', methods=['POST'])
def procesar():
    texto = request.form['texto']

    r = Rake(language='spanish')
    r.extract_keywords_from_text(texto)

    keywords = r.get_ranked_phrases()

    return render_template('index.html', keywords=keywords)

if __name__ == '__main__':
    app.run(debug=True)