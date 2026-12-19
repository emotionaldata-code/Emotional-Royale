# Crediti e fonti

## Indagini originali

- **[Ayo Omolewa (@ayoships)](https://www.youtube.com/@ayoships)** ha raccolto i dati di 11.522 giocatori e pubblicato il metodo per stimare la presenza dei bot. Le nostre analisi partono dal suo archivio di 215.657 osservazioni. [Studio completo](https://ayoships.com/breakdowns/clash-royale) · [Video originale](https://www.youtube.com/shorts/dMbBujMF-SM) · [Dati e script di verifica](https://ayoships.com/breakdowns/clash-royale/evidence.zip)
- **Yyyapi** descrive un agente da 26 milioni di parametri e il suo addestramento. Citiamo il resoconto dell’autore. Non abbiamo verificato in modo indipendente il modello né la sua attribuzione a un servizio commerciale. [Video originale](https://www.youtube.com/watch?v=LZsFDU-ckfY) · [Discussione tecnica](https://www.reddit.com/r/reinforcementlearning/comments/1ynebjc/i_reverse_engineered_a_26m_parameter_rl_agent/)

## Matchmaking e bot

- **Supercell** documenta le [battaglie 1v1](https://support.supercell.com/clash-royale/it/articles/1v1-battle-2.html), il [Cammino dei Trofei](https://support.supercell.com/clash-royale/it/articles/trophy-road-5.html) e le [API ufficiali](https://developer.clashroyale.com/). La [FAQ storica sui bot](https://web.archive.org/web/20201114202139/https://supercell.helpshift.com/a/clash-royale/?s=battle&f=did-i-play-a-bot&p=web) descrive il loro ruolo nell’apprendimento.
- **[RoyaleAPI](https://discuss.royaleapi.com/t/bot-usage-and-your-category-of-possible-bot/47086)** spiega come interpretare la dicitura *Possible bot*. **[Royal Rank](https://royalrank.net/reports/trophy-road-bots)** propone un criterio di classificazione diverso da quello di Ayo.
- **[CrabGuy](https://github.com/CrabGuy/ClashRoyaleMatchmakingAnalysis)** studia la relazione tra carte del mazzo e abbinamenti. **[jthingelstad](https://github.com/jthingelstad/cr-agent-api-docs/blob/main/models/battles.md)** documenta i campi dei registri di battaglia.

## Ricerca sull’IA

Queste fonti illustrano diversi modi di addestrare e valutare agenti. Per riprodurre le [analisi statistiche](README.md#riprodurre-le-analisi) basta l’archivio di Ayo.

| Autore o progetto | Contributo |
| --- | --- |
| [Jarno Seppänen, Supercell](https://nanrecip.es/2021/building-a-game-ai-for-clash-royale/) | Addestramento per imitazione su fotogrammi di replay. [Intervento del 2021](https://www.youtube.com/watch?v=WbvzOAg9LsQ) |
| [voonhous e collaboratori · CRForge](https://github.com/voonhous/crforge) | Simulatore indipendente in Java per eseguire battaglie senza interfaccia grafica |
| [FirstLight CR](https://gitlab.com/firstlight3/FirstLight_CR) | Documentazione della simulazione nativa offline, dell’imitazione e del self-play con PPO. Il progetto richiede componenti esterni per eseguire le battaglie. |
| [VanguardX101 · IL_Replay](https://huggingface.co/datasets/VanguardX101/IL_Replay) e [A1A2CV3 · IL_Replay_1115](https://huggingface.co/datasets/A1A2CV3/IL_Replay_1115) | Dataset di replay con sequenze di azioni per lo studio delle decisioni dei giocatori |
| [wty-yy e collaboratori · KataCR](https://github.com/wty-yy/KataCR) | Analisi dello schermo, apprendimento offline e interazione con Android |
| [VegetableLeaf · ClashAI](https://github.com/vegetableleaf/ClashAI) | Architettura della rete e rappresentazione dello stato della battaglia |
| [Ethan McGee · Clash AI](https://github.com/ethan-mcgee/clash-ai) | Imitazione e addestramento contro altre versioni dell’agente in simulazione |

Ogni autore mantiene i diritti sul proprio materiale. I link rimandano alle pubblicazioni originali e alle rispettive condizioni di utilizzo.
