---
name: aimia-modelli-3d
description: Crea modelli 3D stampabili usando Aimia, lo studio IA di MakerWorld/MakerLab (Bambu Lab), comandandolo dal Chrome dell'utente - scrive il prompt, genera l'immagine, la trasforma in modello 3D, riduce i colori per l'AMS, regola la misura, esporta e controlla il file 3MF o STL. Usala quando l'utente nomina Aimia (anche trascritto male, "Aima", "Aimìa") o chiede di creare con l'IA una statuina, un personaggio, un animale, un soprammobile o un altro oggetto dalla forma organica, partendo da un'idea o da una foto. Non serve per pezzi tecnici con misure precise, incastri o fori (per quelli Fusion o un altro CAD), né per preparare la stampa di un file che esiste già.
---

# Creare modelli 3D con Aimia

L'utente dice cosa vuole; Claude usa Aimia al posto suo e consegna un file controllato.
Procedura provata il 2026-12-28 su un riccio con chiave inglese: da testo a 3MF per X2D.
Aimia è in Beta: nomi, prezzi e posizioni cambiano. Se una schermata è diversa, guardarla
con uno screenshot e ragionare, non cliccare alla cieca.

## Prima di cominciare

- **È lo strumento giusto?** Aimia fa forme organiche, non quote precise. Per staffe,
  scatole su misura, fori e incastri proporre un CAD.
- **Browser**: Claude in Chrome, con l'accesso a MakerWorld già fatto dall'utente. Se
  compare un accesso, un codice o un CAPTCHA: fermarsi e chiedere all'utente.
- **Stampante**: chiedere modello, ugello e numero di colori disponibili, se non si sanno già.
- **Condizioni d'uso**: quelle di MakerWorld (in vigore dal 2026-11-02) vietano l'accesso
  con programmi automatici e servizi di IA, e l'account può essere sospeso. **La prima volta
  dirlo all'utente e procedere solo se accetta il rischio.** In ogni caso: un modello alla
  volta e su richiesta, niente lavori in serie o programmati, niente raccolta di dati o di
  modelli altrui.
- **Diritti**: Aimia non limita l'uso commerciale, ma la responsabilità su marchi e diritti
  altrui è dell'utente. Per personaggi noti e loghi proporre una versione originale, e
  avvisare se il pezzo è da vendere.

## Un ok all'inizio, poi la scelta dell'immagine

Leggere sul sito prove gratuite e crediti rimasti, poi riassumere in poche righe e chiedere
**una** conferma che copra tutto:

- cosa verrà creato, altezza in mm, numero di colori, stampante;
- generatore scelto e costo: "prova gratuita" oppure il massimo di crediti, contando
  anche le 4 immagini;
- il download del file (nome proposto da Aimia, da makerworld.com, nella cartella dei download).

Se manca un dato, usare: 100 mm di altezza, 4 colori, ugello 0.4, 3MF; e dirlo.

Dopo l'ok fermarsi una volta sola, per far scegliere all'utente una delle 4 immagini
(punto 1); poi procedere senza altre domande. Tornare a chiedere solo se il costo supera quello
approvato o se il risultato è da rifare: **ogni rigenerazione si paga di nuovo**.
**Mai comprare crediti né convertire Punti**: lo fa l'utente.

## 1. Immagine

Se l'utente ha già una foto adatta, passare al punto 2. Altrimenti:

1. Aprire `https://makerworld.com/it/makerlab/aimia/generate` e scegliere **Image**.
2. Scrivere il prompt in inglese, in questa forma:
   `[soggetto e posa], standing on a round flat base, full body, front three-quarter view,
   thick solid shapes, no thin parts, no floating parts, 4 flat solid colors, plain light background`
   La base piatta aiuta l'adesione; forme spesse e niente parti sospese evitano rotture.
3. Lasciare acceso **Optimize for 3D generation** (icona dei cursori).
4. Lasciare **Multiple** con 4 modelli, **sempre**: l'utente deve vedere 4 proposte. Con la
   prova gratuita contano come **una** prova; a crediti si paga ogni immagine (5-10 l'una,
   quindi circa 20-40 in tutto): dirlo nell'ok iniziale.
5. Rileggere il numero su **Generate**, poi premere. Pronte in circa un minuto.

**L'immagine la sceglie sempre l'utente.** Mostrargli in chat tutte e 4 le proposte, numerate
da 1 a 4, e dire in una riga quale si consiglia per la stampa: soggetto intero, non tagliato
ai bordi, parti spesse e ben staccate dallo sfondo. Poi fermarsi e aspettare la risposta: non
avviare il modello 3D prima. Se nessuna gli piace, dire quanto costa rigenerarle e rifarle
solo con il suo ok.

## 2. Modello 3D

- **Da un'immagine di Aimia**: passarci sopra col mouse → **3D model**.
- **Da una foto dell'utente**: aprire `https://makerworld.com/it/makerlab/aimia/generate?generationType=toModel`
  e chiedere all'utente di **trascinare la foto** nel riquadro (JPG, PNG o WebP fino a 10 MB),
  poi proseguire da soli. È l'unico passo manuale: la pagina non ha un campo file raggiungibile
  e `file_upload` viene rifiutato (provato il 2026-12-28). Non cliccare il riquadro: apre la
  finestra di Windows, che non si può comandare. Non aggirarlo con codice nella pagina.
  Se nella foto c'è una persona, accertarsi che l'utente abbia il suo consenso.

Generatori visti il 2026-12-28 (crediti e minuti "a partire da"; il costo vero è sul pulsante):

| Generatore | Crediti | Minuti | Prova gratuita |
|---|---|---|---|
| Tripo H3.5 (**provato**, buono) | 12 | 2 | sì |
| Hi3D 3.0 Flash (il più economico) | 3 | 1 | sì |
| Rodin Gen-2.5 | 8 | 2 | sì |
| Tripo 3.1 | 14 | 3 | sì |
| Meshy 7.5 / 7.1 | 16 | 1 | sì |
| Hi3D 3.0 | 20 | 4 | sì |
| Hy3D 3.6 | 25 | 4 | no |

Scelta normale: Tripo H3.5 con le impostazioni proposte (Ultra, 4K, Adaptive).
**Textured** per più colori, **Mesh** per un colore solo. La texture 8K usa sempre i crediti.
**Compare models** mostra esempi, tempi e costi affiancati, senza spendere.

Rileggere il costo su **Generate**, premere e aspettare: ha stimato 7 minuti e così è stato.
Attendere con un comando in background, non con una serie di screenshot.
Alla fine guardare il modello mentre gira, **anche da dietro**: parti staccate, arti fusi,
retro inventato male. Se non va, dirlo all'utente prima di rigenerare.

## 3. Colori

Sotto il modello, terzo pallino (**Multi-color**) → **Color count** (4 per un AMS) →
**Confirm**. Resta su "Loading" circa 3 minuti: è normale, non ricliccare.

## 4. Misura e ritocchi (gratis)

Il riccio è uscito alto 100 mm. Per un'altra misura o per modificarlo: **Edit model**, che
apre una **scheda nuova** (cercarla con `tabs_context_mcp`), poi **Skip**.

- **Altezza**: a destra, riga Size, campo Z, con **Uniform scale** acceso.
- **Poi abbassarlo sul piatto**: dopo il ridimensionamento il modello resta **sospeso**.
  Impostare Position Z a **metà dell'altezza** (60 mm → 30).
- Altri strumenti, visti ma **non provati**: Plane cut (taglio con perni e fori per magneti),
  taglio del fondo per appiattirlo, Geometric split (separa lungo i bordi naturali), Curve split, booleane, secchiello e pennello,
  pulizia dei colori sparsi, cerniere pronte.

## 5. Esportare

**Export** → **3MF** (più colori), **STL** (un colore) o **GLB** (solo da guardare).
Nella finestra controllare sempre **Printer**: la prima volta propone A1. Scegliere **la stampante
dell'utente** e il suo ugello, poi **Export**. Dall'editor: **Export** → formato → stampante → **Export 3MF**.
Il file arriva nella cartella dei download dopo pochi secondi; un 3MF può superare 70 MB.

## 6. Controllare il file

```
python -I "<cartella della skill>/scripts/controlla_modello.py" "<file>"
```

Legge 3MF e STL senza modificarli: misure, corpi separati, bordi aperti, volume, filamenti.
Con milioni di triangoli impiega circa un minuto. Verificare che:

- le misure siano quelle chieste;
- i bordi aperti siano 0;
- i corpi separati siano quelli attesi: più di 1 può voler dire un pezzo sospeso;
- i filamenti siano tanti quanti i colori scelti.

I colori sono PLA Basic generici con tinte calcolate da Aimia: l'utente li abbina alle sue
bobine in Bambu Studio. Il 3MF ha già i supporti ad albero attivi. Per orientamento, supporti,
AMS e slicing usare una skill dedicata a Bambu Studio, se installata.

**Lo slicing va fatto nella finestra di Bambu Studio.** Sulle stampanti a due ugelli (X2D)
guardare subito la **torre di spurgo**: nel file di Aimia può finire fuori dalla zona che
entrambi gli ugelli raggiungono, e lo slicing dà l'errore -102 ("G-code in unprintable area").
Rimedio provato il 2026-12-28: trascinarla dentro il piatto, lontano dalla fascia "Left nozzle
only area", e rifare lo slicing. Il riccio a 50 mm è venuto 7 h 49 min e 118 g, torre e supporti
compresi. Da riga di comando l'errore è rimasto anche spostando la torre: non usarla.
Bambu Studio avvisa che il modello ha più di un milione di triangoli: lo slicing riesce lo
stesso, "Semplifica modello" serve solo se è troppo lento.

## Alla fine riferire

Percorso completo del file, misure, colori, esito del controllo, prove gratuite o crediti
usati e rimasti (riletti sul sito) e difetti visti. Mostrare un'immagine del modello.
Non dire "pronto per la stampa" se il controllo non è stato fatto. Chiudere le schede aperte.

## Problemi già visti

| Cosa succede | Rimedio |
|---|---|
| Il prompt non viene scritto | C'è un pannello aperto: clic a vuoto (Esc non lo chiude), poi clic nel campo e controllare |
| `get_page_text` non trova niente | Usare screenshot, `find` e `read_page` |
| "Edit model" sembra non fare niente | Si è aperta un'altra scheda |
| Modello sospeso dopo il ridimensionamento | Position Z = metà altezza |
| Errore -102 nello slicing (X2D) | Torre di spurgo fuori zona: spostarla dentro il piatto |
| Generazione fallita | Secondo MakerWorld prova o crediti tornano indietro: verificarlo prima di riprovare |
| Crediti insufficienti | Proporre un generatore più economico, oppure fermarsi: li compra l'utente |

Regole dei crediti: `https://makerworld.com/it/makerlab-credit-full-guide` (i costi di quella
pagina riguardano i vecchi strumenti; per Aimia vale il numero su Generate).
