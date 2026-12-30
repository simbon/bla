# bla. — Meno bla bla. Più vita.

Prototipo PWA mobile-first in italiano, con identità Anti-Vocal Club. HTML/CSS/JavaScript nativi senza dipendenze npm: scelta intenzionale per ridurre complessità e supply chain. Motore TinyASR, API WASM 10, single thread, lingua `it`. Design pop (lime, nero, arancio, lilla); font di sistema senza richieste a CDN.

## Avvio locale

Requisiti: Python 3, Git, browser moderno. Non serve Node per l'avvio; Node serve per `npm run check`.

```sh
python3 scripts/prepare-engine.py
python3 scripts/serve.py
```

Apri http://localhost:8000. Clicca Inizia, attendi il download del modello nel browser e scegli un file. Il primo comando richiede Internet e scarica i binari upstream: NON sono inclusi nello ZIP. Risolve main a un commit unico, registra SHA-256 e revisione, conserva la licenza. Per riprodurre lo stesso build, usa `--revision SHA` con il valore del lock.json. Esamina upstream e verifica licenze/attribuzioni prima di redistribuire. Il download richiede circa 35 MB più WASM; se upstream cambia ABI o percorsi, lo script/worker fallisce in modo esplicito, non usa servizi cloud.

Senza preparazione del motore l'interfaccia si apre, ma il tasto Inizia segnala il motore mancante. Non vengono generati testi fittizi. Il riconoscimento reale e la preparazione dei binari non sono stati eseguiti nell'ambiente di creazione (rete diretta non disponibile).

## Pubblicazione / telefono

Pubblicare **solo `public/`** dopo la preparazione su un host HTTPS statico (es. GitHub Pages; Cloudflare Pages ha un limite per singolo asset che il modello può superare: non usare senza adattare gli asset). Nessuna API, nessuna funzione server, nessun form di upload. Configurare il server per rifiutare POST su `share-inbox`, senza leggere o registrare il corpo. Non usare fallback SPA per POST. Non esporre un server di sviluppo su Internet.

Android Chrome: aprire il sito HTTPS, preparare il modello, installare la PWA, verificare che sia controllata dal service worker, attivare modalità aereo, selezionare un vocale in WhatsApp e scegliere Condividi > bla. La voce potrebbe non comparire su tutti i dispositivi/versioni. Il POST generato dal sistema è intercettato dal service worker; il file viene posto in una coda IndexedDB locale con ID casuale e rimosso atomicamente quando letto. I file non reclamati scadono dopo 5 minuti e vengono eliminati al successivo avvio/uso della coda (non esiste una cancellazione automatica garantita quando il browser è chiuso). Nessuna persistenza dei risultati. In caso di worker assente il sistema può tentare il POST verso l'origine: il server deve rifiutarlo, ma ciò non garantisce che nessun byte sia trasmesso. **Per la garanzia più forte usare la condivisione in modalità aereo o l'importazione manuale**. Prima della release occorre validare il flusso reale su Android con proxy di rete. iOS: importazione manuale; ricezione da menu Condividi richiede una futura Share Extension nativa. L'installazione da localhost è per lo sviluppo desktop, non per il telefono remoto.

## Privacy e limiti

- Nessun tracking, account, CDN, backend o chiamata a API AI. Il modello si scarica dallo stesso origin; worker di inferenza riceve buffer trasferibili e non effettua richieste di rete. CSP limita la rete alla stessa origine.
- Cache di app e modello separate; hash degli asset verificati all'installazione e prima del caricamento. Hash generati al download, non firme di autenticità upstream. Non loggare file, nomi o testi. Statistica locale: solo totale secondi dei vocali trascritti, azzerabile. Testo in RAM fino a eliminazione/nuova sessione. Non promettere cancellazione forense della RAM o di IndexedDB.
- Decodifica Web Audio locale, resampling PCM mono 16 kHz. OGG/Opus dipende dal browser. Nessun fallback remoto; su browser incompatibili importare WAV/MP3. Limiti: 64 MB a file, 30 min, 10 file per batch; la decodifica completa può richiedere molta RAM.
- Il contatore indica la durata degli audio trascritti, non il tempo netto risparmiato. Copia/condivisione invia il testo solo su azione dell'utente; il destinatario può usare servizi cloud.
- Questo è un prototipo, non una release privacy auditata. Nome e marchio da verificare. Tipografia di sistema; Bricolage Grotesque da includere localmente con relativa licenza nella versione finale. Licenza app da definire, dipendenze upstream Apache 2.0 secondo la repository consultata.

## Test di accettazione prima della release

1. Download asset, riconoscimento WAV italiano noto e confronto con trascrizione di riferimento; ripetere su OGG/Opus WhatsApp e su vocali rumorosi.
2. Dopo setup: disconnettere Internet, riaprire l'app e trascrivere; controllare console e traffico di rete (zero upload).
3. Android reale: installare, condividere uno e più vocali, verificare avvio automatico; testare worker assente, cache rimossa, file eccessivi, annullamento, coda scaduta, assenza di rete.
4. iPhone Safari: importazione M4A e OGG, memoria e durata; mostrare errori comprensibili quando il codec non è supportato.
5. Verificare cancellazione risultato, cache modello e coda, contatore, accessibilità, aggiornamento PWA. Non pubblicizzare supporto o privacy assoluta prima dei test.

## Fonti

- https://github.com/dkaraush/tinyasr
- https://github.com/dkaraush/tinyasr/blob/main/include/tinyasr.h
- https://github.com/dkaraush/tinyasr/blob/main/web/index.html
- https://huggingface.co/TelegramMessenger/TinyASR
- https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/share_target
