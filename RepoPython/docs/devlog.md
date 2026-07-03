# Devlog

## 04/07/2026 — Allineamento iniziale e impostazione del progetto

Oggi abbiamo iniziato il lavoro sul progetto **Automated Incident Response Ban Engine**.

La prima attività è stata chiarire il perimetro del progetto e l’ordine di priorità dei materiali. Abbiamo deciso di usare le lezioni Python come riferimento principale per lo stile del codice, così da evitare soluzioni troppo complesse.

Abbiamo poi verificato i file fondamentali del progetto: la proposta, la consegna, la checklist operativa e il riferimento al repository GitHub. Questo ci ha permesso di avere una roadmap più chiara e di capire da dove partire senza andare subito a scrivere codice in modo disordinato.

Un punto importante della giornata è stato l’allineamento sul metodo di lavoro: procederemo per piccoli blocchi, completando un modulo alla volta. L’obiettivo è avere codice semplice e leggibile.

Abbiamo iniziato anche a compilare `docs/uso-ia.md`, dichiarando in modo trasparente come stiamo usando l’IA. Per ora l’abbiamo usata soprattutto come supporto alla pianificazione, alla lettura dei requisiti e alla preparazione della documentazione iniziale.

Successivamente abbiamo preparato i comandi Git per configurare correttamente gli utenti collegati al repository.

Infine abbiamo individuato il primo blocco tecnico da sviluppare: i modelli dati del dominio, in particolare `LoginAttempt` e `BanDecision`. Questi oggetti serviranno come base per parser, engine, persistenza JSON e test.

Non abbiamo ancora completato tutto il codice operativo del progetto, ma oggi abbiamo costruito una base organizzativa solida. Il prossimo step sarà implementare e testare i modelli dati, poi passare al parser dei log SSH.