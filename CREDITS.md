# Crediti e fonti

## Indagini originali

### Indagine originale sui bot e raccolta dei dati

**Ayo Omolewa (@ayoships)**<br>
<https://ayoships.com/breakdowns/clash-royale><br>
<https://www.youtube.com/shorts/dMbBujMF-SM>

Omolewa ha pubblicato il criterio per identificare i presunti bot e ha osservato che si incontrano più spesso dopo una serie di sconfitte. Per i [grafici e gli approfondimenti di Emotional Data](risultati/README.md) abbiamo rianalizzato le 215.657 osservazioni su 11.522 giocatori del suo [archivio di dati e script](https://ayoships.com/breakdowns/clash-royale/evidence.zip).

### Reverse engineering dei bot di Clash Royale

**Krish Rastogi (@krishras23)**<br>
<https://www.youtube.com/watch?v=LZsFDU-ckfY>

**Discussione tecnica di u/Yyyapi**<br>
<https://www.reddit.com/r/reinforcementlearning/comments/1ynebjc/i_reverse_engineered_a_26m_parameter_rl_agent/>

Il post descrive un agente da 26 milioni di parametri e il suo addestramento. Non abbiamo verificato in modo indipendente l’attribuzione del modello a un servizio commerciale.

## Matchmaking e bot

- **Supercell** documenta le [battaglie 1v1](https://support.supercell.com/clash-royale/it/articles/1v1-battle-2.html), il [Cammino dei Trofei](https://support.supercell.com/clash-royale/it/articles/trophy-road-5.html) e le [API ufficiali](https://developer.clashroyale.com/). La [FAQ storica sui bot](https://web.archive.org/web/20201114202139/https://supercell.helpshift.com/a/clash-royale/?s=battle&f=did-i-play-a-bot&p=web) descrive il loro ruolo nell’apprendimento.
- **Alpe123 e SML** su [RoyaleAPI](https://discuss.royaleapi.com/t/bot-usage-and-your-category-of-possible-bot/47086) spiegano come interpretare la dicitura *Possible bot*. **[Royal Rank](https://royalrank.net/reports/trophy-road-bots)** propone un criterio di classificazione diverso da quello di Ayo.
- **[u/semireflectivepaper](https://www.reddit.com/r/ClashRoyale/comments/1v93k6m/is_matchmaking_rigged_i_analyzed_1_million/)** ha analizzato un milione di partite per studiare la relazione tra carte del mazzo e abbinamenti. Il [codice è pubblicato su GitHub da CrabGuy](https://github.com/CrabGuy/ClashRoyaleMatchmakingAnalysis).
- **[jthingelstad](https://github.com/jthingelstad/cr-agent-api-docs/blob/main/models/battles.md)** documenta i campi dei registri di battaglia.

## Simulazioni offline

- **[voonhous e collaboratori · CRForge](https://github.com/voonhous/crforge)** — simulatore di battaglie e visualizzatore.
- **[willyy5 · GolemSmash v2](https://huggingface.co/willyy5/GolemSmash)** — agente per il mazzo Golem.
- **[FreeMoneyHyb · SF-Net Free](https://github.com/FreeMoneyHyb/clash-ai-leaked/releases/tag/v1.0)** — pubblicazione dei pesi utilizzati nelle prove. L’autore originale del modello resta da verificare.
- **Emotional Data** — integrazione dei modelli con CRForge e telemetria delle partite locali.

Le simulazioni sono esperimenti separati dalle analisi statistiche. Non abbiamo evidenze che Supercell usi questi modelli nel matchmaking.

## Ricerca sull’IA

Queste fonti illustrano diversi modi di addestrare e valutare agenti. Per riprodurre le [analisi statistiche](README.md#riprodurre-le-analisi) basta l’archivio di Ayo.

| Autore o progetto | Contributo |
| --- | --- |
| [Jarno Seppänen, Supercell](https://nanrecip.es/2021/building-a-game-ai-for-clash-royale/) | Addestramento per imitazione su fotogrammi di replay. [Intervento del 2021](https://www.youtube.com/watch?v=WbvzOAg9LsQ) |
| [FirstLight CR](https://gitlab.com/firstlight3/FirstLight_CR) | Documentazione della simulazione nativa offline, dell’imitazione e del self-play con PPO. Il progetto richiede componenti esterni per eseguire le battaglie. |
| [VanguardX101 · IL_Replay](https://huggingface.co/datasets/VanguardX101/IL_Replay) e [A1A2CV3 · IL_Replay_1115](https://huggingface.co/datasets/A1A2CV3/IL_Replay_1115) | Dataset di replay con sequenze di azioni per lo studio delle decisioni dei giocatori |
| [wty-yy e collaboratori · KataCR](https://github.com/wty-yy/KataCR) | Analisi dello schermo, apprendimento offline e interazione con Android |
| [VegetableLeaf · ClashAI](https://github.com/vegetableleaf/ClashAI) | Architettura della rete e rappresentazione dello stato della battaglia |
| [Ethan McGee · Clash AI](https://github.com/ethan-mcgee/clash-ai) | Imitazione e addestramento contro altre versioni dell’agente in simulazione |

Ogni autore mantiene i diritti sul proprio materiale. I link rimandano alle pubblicazioni originali e alle rispettive condizioni di utilizzo.
