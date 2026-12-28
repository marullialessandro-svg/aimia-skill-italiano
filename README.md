# aimia-modelli-3d – skill in italiano per creare modelli 3D con Aimia

Una skill per Claude che **usa Aimia al posto tuo**. Aimia è lo studio IA di [MakerWorld](https://makerworld.com) (Bambu Lab). Tu descrivi l'oggetto; Claude scrive il prompt e ti mostra quattro proposte; tu scegli la migliore e lui la trasforma in modello 3D, riduce i colori per l'AMS, esporta il file e lo controlla.

## ⚠️ Prima di usarla: le condizioni di MakerWorld

Le condizioni d'uso di MakerWorld, in vigore dal 2 novembre 2026, **vietano di accedere al sito con programmi automatici e servizi di intelligenza artificiale**, e gli account possono essere sospesi. Questa skill fa comandare il sito a Claude nel tuo browser: **la usi a tuo rischio**. Leggi le [condizioni](https://makerworld.com/it/user-agreement) e decidi tu.

La skill lavora su un modello alla volta, su tua richiesta, e non raccoglie dati o modelli altrui. Questo non elimina il rischio.

## Cosa è stato provato

Prove del 28 dicembre 2026, con Aimia in versione Beta, Windows 11, Claude Code e Claude in Chrome.

| Passaggio | Esito |
|---|---|
| Da testo a 4 immagini | riuscito, circa 1 minuto |
| Scelta della proposta da parte tua | **non ancora provata** (nella prova ha scelto Claude) |
| Da immagine a modello 3D (Tripo H3.5) | riuscito, circa 7 minuti |
| Riduzione a 4 colori | riuscita, circa 3 minuti |
| Esportazione 3MF per Bambu Lab X2D | riuscita |
| Controllo del file: misure, corpi, bordi aperti | riuscito, nessun problema trovato |
| Slicing nella finestra di Bambu Studio (X2D) | riuscito, dopo aver spostato la torre di spurgo dentro il piatto |
| Slicing da riga di comando | **non riuscito** (errore -102) |
| Partenza da una foto tua | **non provata**; la foto va trascinata a mano nella pagina |
| Stampa reale | **non ancora fatta** |

È stato provato un solo modello, un riccio con chiave inglese: esportato alto 100 mm, slicing fatto a 50 mm. Aimia cambia spesso: nomi, prezzi e pulsanti possono essere diversi.

## Requisiti

- Claude Code con l'estensione Claude in Chrome.
- Un account MakerWorld, con l'accesso già fatto in Chrome.
- Python 3 per il controllo del file (nessuna libreria da installare).
- Bambu Studio per preparare la stampa.

## Costi

La skill è gratuita. Aimia offre poche prove gratuite, poi usa i crediti di MakerLab. La skill legge il costo prima di ogni generazione, chiede conferma e **non compra mai crediti**. Le quattro proposte contano come una sola prova gratuita; a crediti si paga ogni immagine (5-10 l'una, il 28 dicembre 2026).

## Installazione

Copia `SKILL.md` e la cartella `scripts` in:

```
%USERPROFILE%\.claude\skills\aimia-modelli-3d\
```

Su macOS e Linux: `~/.claude/skills/aimia-modelli-3d/` (non provato). Poi apri una nuova sessione di Claude Code.

## Esempio d'uso

> Creami con Aimia un gufo cicciottello che legge un libro, alto 8 cm, 4 colori.

Claude riassume cosa farà e quanto costa e aspetta il tuo ok. Poi ti mostra quattro proposte: ne scegli una e lui lavora fino al file controllato.

## Il controllo del file, anche da solo

```
python -I scripts/controlla_modello.py "modello.3mf"
```

Legge 3MF e STL senza modificarli e riporta misure, triangoli, corpi separati, bordi aperti, volume e colori.

## Cosa non fa

Pezzi tecnici con misure precise, incastri e fori: per quelli serve un CAD.

## Diritti

Non usarla per copiare personaggi, marchi o opere altrui: la responsabilità di ciò che crei e vendi resta tua.

## Licenza

MIT. Vedi il file `LICENSE`.

Aimia, MakerWorld e Bambu Lab appartengono ai rispettivi titolari; questa skill è indipendente e non è affiliata.

## Sostieni il progetto

Se la skill ti è utile puoi sostenere il lavoro su [GitHub Sponsors](https://github.com/sponsors/marullialessandro-svg).
