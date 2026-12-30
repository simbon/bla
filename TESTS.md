# Verifiche v0.1.0

Eseguite: `npm run check` (sintassi dei cinque moduli JS), compilazione sintattica Python, risposta HTTP 200 da server locale via curl, render statico del layout mobile e desktop in Chromium. Il render è ottenuto dal vero HTML/CSS con JS disattivato, non è un mockup del risultato di trascrizione.

Non eseguite: download e caricamento del motore upstream (DNS/rete diretta bloccati), inferenza reale, test PWA/Service Worker in browser (Chromium restituisce ERR_BLOCKED_BY_ADMINISTRATOR su localhost), condivisione WhatsApp su Android reale, Safari iOS. `tests/smoke.py` è uno smoke test da eseguire su una macchina con Chromium e Playwright, dopo `python3 scripts/serve.py --port 8765` e prima di preparare il motore; assume asset non ancora installati. Il test non ha superato la navigazione iniziale nell'ambiente di creazione. Non dichiarare pronto per la produzione.
