# Emotional Royale

Raccogliamo fonti e dati per verificare come Clash Royale sceglie gli avversari, quanto sono equilibrate le partite e quando si gioca contro un bot.

## Dati e crediti

Abbiamo rianalizzato i dati raccolti da **[Ayo Omolewa (@ayoships)][ayo]** per la sua indagine sul Cammino dei Trofei. Ayo ha pubblicato il campione, il criterio per identificare i possibili bot e la relazione tra serie di sconfitte e avversari incontrati. Qui approfondiamo il confronto a parità di giocatore e mazzo, le pause, i saldi individuali e la distanza dal cambio di arena.

[Crediti e fonti](CREDITS.md) · [Studio originale][ayo] · [Dati e codice di Ayo][dati] · [Risultati e grafici](risultati/README.md)

## Riprodurre le analisi

Scarica [evidence.zip][dati] nella radice del progetto e lascialo compresso. Gli script leggono i dati offline con Python 3.10 o successivo. Non servono account o chiavi API.

| Comando | Risultato |
| --- | --- |
| `python3 analisi.py evidence.zip > confronto.csv` | Serie e pause con intervalli di confidenza. Confronta il file con [il CSV pubblicato](risultati/risultati.csv). |
| `python3 campioni.py evidence.zip` | Numero di confronti disponibili con criteri di continuità più restrittivi |
| `python3 bilanci.py evidence.zip 25` | Saldo individuale sulle ultime 25 partite |
| `python3 arene.py evidence.zip` | Vittorie e frequenza dei presunti bot vicino alla soglia dell’arena |
| `python3 risultati/grafici.py` | Rigenera i grafici dal CSV pubblicato. Solo questo comando richiede Matplotlib. |

## Matchmaking e trofei · 13 dicembre 2026

Supercell descrive i criteri di abbinamento. Nelle fonti consultate non abbiamo trovato l'algoritmo completo né uno studio ufficiale che misuri l'equità delle partite.

| Modalità | Progressione | Come viene scelto l'avversario |
| --- | --- | --- |
| [Cammino dei trofei][arene] | 32 arene permanenti. L'arena 32 inizia a 13.500 trofei, il Cammino termina a 14.000. | [Nel 1v1][duelli] contano i trofei. Supercell esclude dal calcolo le carte del mazzo e i loro livelli. |
| [Cammino stagionale][stagionale] | A 14.000 si aprono 2 arene da 500 trofei ciascuna. A fine stagione si azzerano solo i trofei stagionali. | Conta il numero di trofei, come nel Cammino normale. |
| [Classificata][leghe] | 7 leghe. Si sale e si scende di gradino, con protezione sui gradini dorati. In Campione definitivo conta la posizione in classifica. | Contano la lega attuale e il numero di vittorie. |

**Accesso alla Classificata.** Servono [13.500 trofei nella stagione di dicembre][dicembre] oppure la lega Campione raggiunta nella stagione precedente. La guida generale riporta ancora la vecchia soglia di 13.000.

**Quanto vale una partita?** A parità di trofei iniziali, le variazioni più frequenti nei [dati di dicembre][dati] sono **+30 per una vittoria e −30 per una sconfitta**. [Supercell][calcolo] conferma che la variazione dipende dal divario iniziale. Battere chi ha più trofei in genere rende di più. Una sconfitta non può farti scendere sotto la soglia dell'arena raggiunta.

**Il gioco cerca un mazzo che contrasti il tuo?** Un'[analisi indipendente su un milione di partite][studio] con [codice pubblico][codice] non ha rilevato un abbinamento sistematico in base alle singole carte. Il test non misura l'equilibrio dei livelli né la presenza di bot.

## Come riconoscere un bot?

- **Conferma storica.** La FAQ *Did I play a bot?* [circolava già l’11 novembre 2019][faq2019]. La [copia del 14 novembre 2020][faq] riporta «Last Updated: 450d», quindi un aggiornamento intorno al 22 agosto 2019. La prima pubblicazione resta da datare. Supercell spiegava di aver introdotto bot per prolungare l’apprendimento verso le leghe. Scriveva «Players will encounter them infrequently» e diceva che imitavano un giocatore di abilità simile. Non indicava percentuali né soglie di sconfitte.
- **Bot di terzi.** Dal 16 dicembre 2026 la [campagna di Supercell][snitch] premia le segnalazioni confermate di account che usano automazione non autorizzata. I nostri dati sul matchmaking non identificano chi bara.
- **Prova ripetibile oggi.** Dal registro battaglie, scegli una partita e tocca [Allenamento][allenamento]. Affronterai un bot con il mazzo e i livelli di quell'avversario. Questo conferma solo chi gioca la rivincita.
- **Limite dei dati.** L'API pubblica non espone un campo `isBot` per l'avversario. [RoyaleAPI spiega][bot] che assegna autonomamente l'etichetta *Possible bot*. Da sola non identifica con certezza chi ha giocato una partita.

### L'indagine di Ayo Omolewa (@ayoships)

Il 20 ottobre 2026 [Royal Rank][royalrank] aveva già stimato la presenza di bot su 5.351.582 partite. Il suo criterio include più sconfitte che vittorie nel profilo dell'avversario. Questo può influenzare la stima di quanto sia facile batterlo. Omolewa ha raccolto un altro campione dall'API il 7 e l'11 dicembre e usa un criterio diverso.

Il 10 dicembre 2026 Omolewa ha pubblicato lo stesso video su [Instagram][reel] e [YouTube Shorts][short]. Nell'[analisi completa][ayo] classifica come possibili bot gli avversari con almeno 1.000 battaglie e zero punti stella.

Abbiamo ricalcolato i risultati dai [CSV pubblicati dall'autore][dati]. Su 215.657 partite del Cammino dei trofei di 11.522 giocatori, **98.063 (45,5%)** soddisfano quel criterio. I giocatori del campione vincono il 72,1% di queste partite e il 53,8% delle altre.

Su 8.389 controlli, la classificazione concorda nel 94,7% dei casi con un secondo indizio, l'assenza della partita da un registro avversario con meno di 25 battaglie. Entrambi gli indizi possono sbagliare. La percentuale di bot effettivi resta sconosciuta.

### Puoi salire di coppe anche se ne perdi contro gli altri avversari?

Nel [nostro confronto su 25 partite per giocatore](risultati/README.md#il-bilancio-di-25-partite), **1.736 dei 3.753 giocatori in salita (46,3%)** hanno un saldo negativo contro gli avversari che il metodo di Omolewa non identifica come bot. Il saldo positivo contro i presunti bot compensa quelle perdite.

### Si vince meno a un passo dalla prossima arena?

Nei [dati di Omolewa][dati] tra 5.000 e 13.499 trofei osserviamo il contrario. Abbiamo escluso pareggi e avversari senza profilo. La distanza è calcolata prima della battaglia.

| Trofei mancanti | Partite | Vittorie | Possibili bot |
| --- | ---: | ---: | ---: |
| 31–60 | 4.864 | 59,95% | 26,40% |
| 1–30 | 2.930 | 64,71% | 22,97% |

Chi si avvicina alla soglia spesso arriva da una vittoria. Considerando solo la sequenza sconfitta → vittoria nello stesso registro, il divario tra le quote di possibili bot scende da 3,43 a 0,95 punti percentuali. Le vittorie passano dal 55,76% al 60,79%. I gruppi possono differire per abilità e livelli del mazzo. Per riprodurre il confronto, esegui `python3 arene.py evidence.zip` con l'[archivio originale][dati].

### Cosa si può osservare nei registri

La [documentazione di Supercell][api] descrive i profili dei giocatori e i registri recenti. Per verificare la reciprocità si cerca lo stesso `battleTime` con i tag di `team` e `opponent` invertiti. Una partita assente potrebbe già essere uscita dalla cronologia. Anche due registri coerenti, da soli, non dimostrano che l’avversario fosse umano. [Riferimento ai campi del registro][campi].

## Dopo le sconfitte e al rientro da una pausa

La [nostra analisi con grafici e intervalli di confidenza](risultati/README.md) usa i [dati pubblici di Ayo Omolewa][ayo].

- **Dopo almeno due sconfitte** la quota di presunti bot sale al 59,1% dal 37,4% osservato dopo almeno due vittorie. Confrontiamo gli stessi giocatori, mazzi e livelli medi in fasce di 200 trofei. I dati non dimostrano che l’IA giochi peggio.
- **Dopo almeno 72 ore senza partite nel Cammino**, su 1.498 pause con cinque partite per lato, le vittorie passano dal 56,8% dell’ultima partita al 65,6% della prima al rientro. Sulle cinque partite prima e dopo, il divario si riduce a 1,1 punti percentuali.

## Come si addestra un'IA a giocare?

Nelle [slide del 2021][slide] e in un [intervento tecnico][talk], Jarno Seppänen di Supercell descrive una rete neurale addestrata su 70 milioni di fotogrammi di replay per imitare le mosse dei giocatori. Resta da verificare quale modello sia in uso oggi.

Il progetto indipendente [Clash AI][ia] parte dall'imitazione e poi migliora giocando contro altre versioni di sé in un simulatore. I risultati pubblicati misurano le prestazioni contro altri modelli.

[arene]: https://supercell.com/en/games/clashroyale/it/blog/release-notes/aggiornamento-di-marzo-2026/
[duelli]: https://support.supercell.com/clash-royale/it/articles/1v1-battle-2.html
[stagionale]: https://support.supercell.com/clash-royale/it/articles/seasonal-trophy-road-3.html
[leghe]: https://support.supercell.com/clash-royale/it/articles/ranked-3.html
[dicembre]: https://supercell.com/en/games/clashroyale/it/blog/release-notes/nuova-stagione-combatti-lo-spirito-delle-feste/
[reel]: https://www.instagram.com/reel/DgxtBa1RUu4/
[short]: https://www.youtube.com/shorts/dMbBujMF-SM
[ayo]: https://ayoships.com/breakdowns/clash-royale
[royalrank]: https://royalrank.net/reports/trophy-road-bots
[dati]: https://ayoships.com/breakdowns/clash-royale/evidence.zip
[slide]: https://nanrecip.es/2021/building-a-game-ai-for-clash-royale/
[talk]: https://www.youtube.com/watch?v=WbvzOAg9LsQ
[calcolo]: https://support.supercell.com/clash-royale/it/articles/trophy-road-5.html
[studio]: https://www.reddit.com/r/ClashRoyale/comments/1v93k6m/is_matchmaking_rigged_i_analyzed_1_million/
[codice]: https://github.com/CrabGuy/ClashRoyaleMatchmakingAnalysis
[faq]: https://web.archive.org/web/20201114202139/https://supercell.helpshift.com/a/clash-royale/?s=battle&f=did-i-play-a-bot&p=web
[faq2019]: https://www.reddit.com/r/ClashRoyale/comments/duqybn/playing_with_bots/
[snitch]: https://royale-snitches.supercell.com/terms
[allenamento]: https://support.supercell.com/clash-royale/it/articles/training-camp-practice-mode.html
[bot]: https://discuss.royaleapi.com/t/bot-usage-and-your-category-of-possible-bot/47086
[api]: https://developer.clashroyale.com/#/documentation
[campi]: https://github.com/jthingelstad/cr-agent-api-docs/blob/main/models/battles.md
[ia]: https://github.com/ethan-mcgee/clash-ai
