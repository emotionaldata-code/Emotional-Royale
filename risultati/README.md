# Serie, presunti bot e pause nel Cammino dei trofei

**Dopo almeno due sconfitte aumenta la frequenza dei presunti bot.** I dati non bastano per stabilire se l’IA giochi peggio. Dopo una pausa si osserva un recupero rispetto all’ultima partita prima della pausa, ma il vantaggio si riduce quando si considera un periodo più lungo.

Rianalisi dei [dati pubblici](https://ayoships.com/breakdowns/clash-royale/evidence.zip) di [Ayo Omolewa](https://ayoships.com/breakdowns/clash-royale), dicembre 2026. La relazione fra serie e frequenza dei bot era già presente nel suo studio. Qui distinguiamo la scelta dell’avversario dalla probabilità di batterlo e analizziamo le pause. Le 215.657 osservazioni utilizzabili riguardano il Cammino dei trofei di 11.522 giocatori. Sono osservazioni dal punto di vista del giocatore campionato.

## 1. I presunti bot diventano più facili?

Confrontiamo la partita **successiva** ad almeno due vittorie con quella successiva ad almeno due sconfitte. Teniamo fissi giocatore, otto carte con le varianti registrate, livello medio del mazzo e fascia di 200 trofei iniziali. Ogni riga richiede che entrambe le situazioni siano osservabili e ha quindi un campione proprio.

| Cosa misuriamo | Giocatori | Partite | Dopo vittorie | Dopo sconfitte | Differenza e IC 95% |
| --- | ---: | ---: | ---: | ---: | ---: |
| Presunti bot fra gli avversari | 6.350 | 46.796 | 37,4% | 59,1% | +21,7 punti [20,7 a 22,6] |
| Vittorie contro presunti bot | 3.434 | 18.161 | 67,7% | 75,7% | +8,0 punti [6,5 a 9,4] |
| Stesso livello medio del mazzo avversario | 1.330 | 4.075 | 64,5% | 65,5% | +0,9 punti [−2,2 a 4,1] |
| Stesse carte avversarie | 266 | 587 | 63,8% | 60,7% | −3,1 punti [−10,5 a 4,3] |
| Stesse carte e stesso livello medio avversario | 42 | 84 | 66,7% | 59,5% | −7,1 punti [−25,3 a 11,0] |

Le differenze sono calcolate prima dell’arrotondamento. Nei 18.161 incontri con presunti bot, dopo le sconfitte il giocatore parte in media 46,5 trofei più in basso e il livello medio delle carte avversarie è inferiore di 0,051. Il confronto a parità di livello cambia anche il gruppo di giocatori. Non possiamo attribuire al livello tutti gli otto punti di differenza.

![Con fasce da 200, 100 e 50 trofei aumenta sempre la frequenza dei presunti bot. La differenza nelle vittorie cambia segno.](serie.png)

**Perché dubitare degli otto punti?** Per essere incluso, un giocatore deve trovarsi nella stessa fascia sia dopo una serie positiva sia dopo una negativa. Vincere o perdere determina quando rientrerà nella fascia. Quindi anche l’esito che vogliamo misurare può influire sulla selezione delle partite confrontabili.

Abbiamo simulato 25.000 giocatori con 25 partite ciascuno, esiti indipendenti, probabilità di vittoria fissa al 72% e variazione di ±30 trofei, senza soglie. Anche qui lo stesso filtro produce **+11,3 punti** con fasce da 200 trofei e **−2,9** con fasce da 50. La simulazione mostra che il metodo può generare differenze da solo. Non misura quanta parte del divario reale dipenda da questo problema. Le barre nel grafico indicano gli intervalli al 95%.

**Conclusione.** L’associazione fra sconfitte e frequenza dei presunti bot si vede con tutte e tre le ampiezze considerate. La differenza nelle vittorie cambia perfino segno. Per misurare il comportamento dell’IA servirebbero replay abbinati agli incontri e misure delle mosse, oltre a un’identificazione affidabile dei bot.

## 2. Cosa succede dopo una pausa di almeno 72 ore?

Una pausa è l’intervallo tra gli inizi di due partite consecutive **del Cammino nello stesso registro**. Un giocatore può aver usato altre modalità. Contiamo 7.094 pause di almeno 72 ore per 3.698 giocatori, di cui 1.498 pause di 1.335 giocatori con cinque partite valide da entrambi i lati e nessun’altra pausa di 72 ore all’interno.

![La percentuale di vittorie scende al 56,8% prima della pausa e ritorna al 65,6% al rientro.](pause.png)

| Confronto sulle stesse 1.498 pause | Prima | Dopo | Differenza in punti e IC 95% |
| --- | ---: | ---: | ---: |
| Vittorie, ultima partita e prima al rientro | 56,8% | 65,6% | +8,8 [5,2 a 12,4] |
| Vittorie, cinque contro cinque | 62,9% | 64,0% | +1,1 [−0,5 a 2,8] |
| Vittorie, escludendo l’ultima prima della pausa | 64,4% | 64,0% | −0,4 [−2,1 a 1,3] |
| Presunti bot, cinque contro cinque | 49,1% | 49,4% | +0,2 [−1,2 a 1,7] |

**La scelta di quando fermarsi conta.** Tra 9.879 giocatori con entrambe le situazioni osservate, una pausa di almeno 72 ore segue il 5,46% delle sconfitte e il 4,31% delle vittorie. Consideriamo solo partite con un incontro successivo visibile. Chi smette del tutto non è osservabile. Il calo prima della pausa è compatibile con giocatori che si fermano dopo aver perso.

### Il primo incontro al rientro rispetto a una pausa breve

Separatamente, confrontiamo il rientro con una partita iniziata a meno di un’ora dalla precedente. Oltre agli stessi vincoli di mazzo e trofei, abbiniamo le serie precedenti in quattro gruppi (una vittoria, almeno due vittorie, una sconfitta, almeno due sconfitte). Le soglie temporali sono cumulative.

| Durata minima | Giocatori | Vittorie dopo meno di 1 ora | Vittorie al rientro | Differenza in punti e IC 95% | Differenza nei presunti bot |
| --- | ---: | ---: | ---: | ---: | ---: |
| 24 ore | 4.782 | 63,5% | 64,7% | +1,2 [−0,3 a 2,7] | +0,1 |
| 72 ore | 2.031 | 63,7% | 66,7% | +3,0 [0,5 a 5,4] | +1,6 |
| 7 giorni | 777 | 65,3% | 70,1% | +4,8 [0,7 a 8,9] | +2,2 |

A 72 ore il divario nei presunti bot è incerto (da −0,4 a +3,5 punti). Se richiediamo la stessa lunghezza esatta della serie osservata, il vantaggio nelle vittorie è ancora di 3,0 punti, ma l’intervallo si allarga da −0,5 a +6,6. Con il solo vincolo dello stesso giocatore è +0,3 punti. Le stime dipendono da chi entra nel confronto. Un piccolo vantaggio nella prima partita resta un’ipotesi da verificare su dati indipendenti.

## Il bilancio di 25 partite

Omolewa ha misurato la quota dei trofei netti complessivi guadagnata contro presunti bot. Noi contiamo **quante persone salgono pur perdendo coppe contro il resto degli avversari**. Usiamo le ultime 25 partite del Cammino per giocatore nei registri iniziali A0 o B0. Escludiamo l’intera finestra se contiene pareggi, profili mancanti o discontinuità nei trofei. Le sconfitte alla soglia con variazione assente valgono zero.

Su 4.560 giocatori, 3.753 guadagnano coppe. Fra questi **1.736 (46,3%)** hanno saldo strettamente negativo contro gli avversari non segnalati dal criterio di Omolewa. Il risultato è 500 su 1.037 nel campione A e 1.236 su 2.716 nel B. Tra chi parte da almeno 10.000 trofei e sale, sono 377 su 957 (39,4%).

Un esempio scelto per illustrare il calcolo è il profilo anonimo `5b46077f5e73` nel registro B0. Passa da 13.524 a 13.672 trofei.

| Avversari | Vittorie | Sconfitte | Saldo coppe |
| --- | ---: | ---: | ---: |
| Presunti bot | 10 | 1 | +267 |
| Altri | 5 | 9 | −119 |
| Totale | 15 | 10 | +148 |

Il dato dipende dalla finestra e da chi ha abbastanza partite osservabili. Su 10 partite troviamo 2.356 su 6.656 (35,4%), su 20 troviamo 2.208 su 4.930 (44,8%) e su 30 troviamo 1.058 su 2.064 (51,3%). I gruppi cambiano. Separare i saldi descrive le partite giocate. Senza bot sarebbero cambiati anche avversari e percorso.

Per riprodurre il conto con [bilanci.py](../bilanci.py), esegui `python3 bilanci.py /percorso/evidence.zip 25` e varia l’ultimo numero per le altre finestre.

## Metodo e riproducibilità

- Riprendiamo il criterio di Omolewa per i presunti bot (almeno 1.000 battaglie e nessun punto stella registrato). Entrambe le classificazioni possono contenere errori. Escludiamo pareggi e avversari senza profilo dai confronti.
- Non colleghiamo registri distinti. Verifichiamo la continuità dei trofei e interrompiamo le serie se manca la corrispondenza. Le serie sono lunghezze osservate, talvolta troncate all’inizio del registro.
- In 3.012 passaggi dopo una sconfitta manca la variazione dei trofei e il conteggio successivo coincide con la stessa soglia d’arena. Trattiamo la variazione come zero. Interrompendo anche questi passaggi, come in [campioni.py](../campioni.py), ritroviamo 17.025 partite contro presunti bot e 6.991 pause. Le differenze nella frequenza dei presunti bot dopo le sconfitte e nelle vittorie al rientro diventano rispettivamente +21,1 e +3,1 punti.
- Calcoliamo le medie per condizione in ogni gruppo abbinato, poi diamo lo stesso peso ai gruppi dello stesso giocatore e infine lo stesso peso a ciascun giocatore. Per il grafico delle pause mediamo prima le finestre di ciascun giocatore. Gli intervalli approssimati al 95% usano 1,96 volte l’errore standard delle differenze individuali. Sono esplorativi, senza correzione per confronti multipli. Non coprono errori di classificazione, selezione o fattori non osservati.

Dalla radice del progetto, con Python 3.10+ e l’archivio originale. Solo per rigenerare i grafici serve Matplotlib.

```bash
python3 analisi.py /percorso/evidence.zip > confronto.csv
diff -u risultati/risultati.csv confronto.csv
python3 risultati/grafici.py
```

[Codice](../analisi.py) · [Risultati completi](risultati.csv) · [Grafici](grafici.py). Nel CSV le probabilità sono frazioni, le differenze sono `test − base`. Per le righe `finestra_±N` la base è la media delle partite da −5 a −2. Il codice verifica l’impronta SHA-256 dell’archivio.
