from rake_nltk import Rake
texto = "RAKE es un algoritmo que extrae palabras clave de un texto en español."
r = Rake(language='spanish')
r.extract_keywords_from_text(texto)
print(r.get_ranked_phrases())