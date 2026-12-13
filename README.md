# pokemon-type-predictor
Un piccolo gioco da terminale in Python che prova a indovinare il tipo di un Pokémon (`FIRE`, `WATER` o `GRASS`) a partire dai valori di **HP**, **Attacco** e **Difesa** inseriti dall'utente.

## Come funziona
Il programma usa `DecisionTreeClassifier` della libreria `scikit-learn` addestrato su un piccolo insieme di statistiche base di Pokémon di esempio per classificare i nuovi valori inseriti.

## Stato del progetto
Primo esperimento di *machine learning* applicato ai Pokémon: il dataset di addestramento è volutamente ridotto (solo pochi esempi per tipo), quindi le previsioni sono imperfette.

## Possibili miglioramenti futuri
- Aggiungere più Pokémon e più tipi al dataset di addestramento
- Stampare o mostrare l'accuratezza del modello
- Gestire meglio eventuali errori se l'utente inserisce testo al posto di un numero intero

*Progetto sviluppato interamente senza l'uso di strumenti di intelligenza artificiale.*
