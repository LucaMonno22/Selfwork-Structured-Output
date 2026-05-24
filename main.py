from openai import OpenAI
from pydantic import BaseModel
from dotenv import load_dotenv

# 1. Carichiamo la chiave dal file .env
load_dotenv()
client = OpenAI()

# 2. Definiamo le strutture (i "modelli") che l'IA deve compilare
# Esempio 1: Estrazione di informazioni su un libro
class Libro(BaseModel):
    titolo: str     # Stringa di testo
    autore: str
    anno: int       # Numero intero
    genere: str

# Esempio 2: Analisi di un prodotto
class Prodotto(BaseModel):
    nome: str
    prezzo: float       # Numero decimale
    disponibile: bool   # Valore booleano

# 3. Funzione per ottenere l'output strutturato
def analizza_testo(testo, modello_da_usare):
    completion = client.beta.chat.completions.parse(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Sei un assistente che estrae dati strutturati."},
            {"role": "user", "content": testo},
        ],
        response_format=modello_da_usare,
    )
    return completion.choices[0].message.parsed

# 4. Eseguiamo i test
if __name__ == "__main__": # assicura che il codice dei test venga eseguito solo quando lo script è avviato direttamente..
    # Test 1
    print("--- Risultato Libro ---")
    risultato_libro = analizza_testo("Il Signore degli Anelli è un capolavoro di Tolkien del 1954, genere fantasy.", Libro)
    print(risultato_libro)

    # Test 2
    print("\n--- Risultato Prodotto ---")
    risultato_prodotto = analizza_testo("Ho comprato un Laptop a 999.99 euro ed è in magazzino.", Prodotto)
    print(risultato_prodotto)

    #COMANDO PER AVVIARE L'ESERCIZIO: python main.py