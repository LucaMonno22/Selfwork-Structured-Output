# Progetto: Selfwork Structured Output con OpenAI e Pydantic

Questo progetto è stato realizzato nell'ambito del modulo di programmazione Python per l'intelligenza artificiale. L'obiettivo dell'esercizio è dimostrare l'utilizzo degli **Structured Outputs** (output strutturati) di OpenAI, utilizzando la libreria **Pydantic** per definire schemi di dati rigidi e garantire che le risposte dell'LLM siano precise, tipizzate e facili da elaborare.

## Funzionalità implementate
Il progetto contiene un'applicazione Python in grado di:
1.  **Definire modelli di dati**: Utilizzo di classi `BaseModel` di Pydantic per strutturare l'estrazione di informazioni da testo non strutturato.
2.  **Chiamata API strutturata**: Utilizzo del metodo `client.beta.chat.completions.parse` per forzare il modello (GPT-4o-mini) a restituire dati conformi agli schemi definiti.
3.  **Esempi inclusi**:
    * **Estrazione dati Libro**: Trasforma una frase su un libro in un oggetto strutturato (Titolo, Autore, Anno, Genere).
    * **Analisi Prodotto**: Trasforma una descrizione di un acquisto in un oggetto strutturato (Nome, Prezzo, Disponibilità).

## Tecnologie utilizzate
- **Python**: Linguaggio di programmazione principale.
- **OpenAI API**: Per l'interazione con i modelli linguistici (GPT-4o-mini).
- **Pydantic**: Per la validazione e la strutturazione dei dati.
- **python-dotenv**: Per la gestione sicura delle variabili d'ambiente.