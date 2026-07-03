# Dichiarazione sull'uso dell'Intelligenza Artificiale

## Obiettivo del documento

Questo documento descrive in modo trasparente come è stata usata l'Intelligenza Artificiale durante lo sviluppo del progetto **Automated Incident Response Ban Engine**.

L'IA è stata usata come supporto alla progettazione, all'organizzazione del lavoro e alla revisione ragionata delle scelte tecniche. Non viene considerata un sostituto del lavoro del gruppo: ogni parte accettata deve essere compresa, verificata e adattata dagli autori del progetto.

---

## Strumento utilizzato

- **ChatGPT**
- Ruolo assegnato: tutor esperto di Python e assistente allo sviluppo software.
- Scopo: supportare il gruppo nella lettura dei requisiti, nella pianificazione del progetto e nella preparazione di codice e documentazione coerenti con il livello del corso.

---

## Sessione 1 — 03/07/2026

### Contesto della richiesta

All'inizio del lavoro è stato chiesto all'IA di analizzare i materiali del progetto e di seguire una gerarchia precisa tra i file forniti:

1. `Lezioni python da Notion`
2. `Proposta_aggiornata`
3. `Consegna py`
4. `checklist_progetto_ban_engine`
5. riferimento al repository GitHub del progetto

L'obiettivo era impostare un metodo di lavoro coerente con l'esame orale, evitando codice troppo complesso o non difendibile.

---

### Cosa è stato chiesto all'IA

È stato chiesto di:

- agire come tutor Python e assistente allo sviluppo software;
- usare il materiale delle lezioni come riferimento principale per il livello del codice;
- rispettare l'idea progettuale dell'Automated Incident Response Ban Engine;
- tenere conto dei requisiti ufficiali della consegna;
- usare la checklist come piano operativo di sviluppo;
- evitare over-engineering e soluzioni troppo avanzate rispetto al corso;
- procedere in modo iterativo, modulo per modulo;
- verificare la presenza dei file necessari e del riferimento al repository GitHub;
- iniziare la compilazione del file `docs/uso-ia.md`.

---

### Output ricevuto dall'IA

L'IA ha confermato l'approccio di lavoro e ha proposto una strategia di sviluppo basata su:

- lettura dei file in ordine di priorità;
- allineamento del codice al livello delle lezioni;
- sviluppo progressivo del progetto;
- attenzione alla difendibilità orale;
- uso della checklist come piano di delivery;
- tracciamento trasparente dell'uso dell'IA in questo documento.

---

### Cosa è stato accettato

Il gruppo ha accettato:

- l'idea di usare `Lezioni python da Notion` come riferimento principale per lo stile e la complessità del codice;
- l'approccio incrementale, cioè sviluppare il progetto un modulo alla volta;
- l'attenzione a funzioni semplici, codice leggibile e scelte spiegabili;
- la necessità di compilare `docs/uso-ia.md` durante tutto il progetto, non solo alla fine;
- la struttura iniziale di questa dichiarazione sull'uso dell'IA.

---

### Cosa è stato modificato o adattato dal gruppo

In questa fase non è stato ancora modificato codice sorgente.

La documentazione proposta dall'IA verrà riletta e adattata dal gruppo prima del commit, in modo che rifletta realmente il lavoro svolto e le decisioni prese dagli autori.

---

### Cosa è stato rifiutato o non applicato

In questa fase sono state escluse:

- la generazione completa del progetto in un'unica risposta;
- l'adozione di architetture troppo complesse;
- l'uso di librerie non necessarie;
- la scrittura di codice non ancora discusso o non compreso;
- l'inserimento automatico di funzionalità avanzate non richieste dall'MVP.

---

### Impatto sul progetto

L'uso dell'IA in questa sessione ha avuto impatto solo sulla fase di impostazione e pianificazione.

Non sono state implementate funzionalità operative, non sono stati eseguiti test e non sono stati generati comandi firewall o codice di produzione.

L'impatto principale è stato chiarire il metodo di lavoro:

- prima architettura e requisiti;
- poi modelli dati;
- poi parser SSH;
- poi backend firewall;
- poi engine;
- poi persistenza, CLI, test e documentazione.

---

### Verifica umana

Il gruppo si impegna a:

- leggere e comprendere ogni parte proposta dall'IA;
- modificare il testo quando non rappresenta esattamente il lavoro svolto;
- non consegnare codice o documentazione non compresi;
- aggiornare questo file a ogni uso significativo dell'IA durante il progetto.