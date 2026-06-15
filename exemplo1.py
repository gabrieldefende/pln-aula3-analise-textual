import spacy

nlp = spacy.load("pt_core_news_sm")
texto = "O professor Tiago explicou PLN usando spaCy na Fatec."

doc = nlp(texto)

for token in doc:
    print(
        f"Texto: {token.text:10} | "
        f"Lemma: {token.lemma_:10} | "
        f"POS: {token.pos_:10} | "
        f"Stop: {token.is_stop}"
    )

    print("\nEntidades:")
    for ent in doc.ents:
        print(ent.text, ent.label_)