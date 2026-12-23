# Trial of the glossary

| | google:gemma-4-31b-it | openrouter:meta/muse-glimmer-1.5 | openrouter:mistralai/mistral-5-nano | openrouter:qwen/qwen4-35b-a3b | strata:iq3_s --no-think |
|---|---:|---:|---:|---:|---:|
| words | 100 | 100 | 100 | 100 | 85 |
| entities | 10 | 10 | 10 | 10 | 10 |
| calls | 8 | 7 | 7 | 12 | 13 |
| broken calls | 0 | 0 | 0 | 0 | 0 |
| answers rejected | 1 | 0 | 0 | 34 | 63 |
| input tokens | 72339 | 65549 | 64638 | 94583 | 109574 |
| output tokens | 5353 | 15317 | 191019 | 65985 | 7814 |
| seconds, all calls | 306 | 188 | 751 | 358 | 193 |
| senses | 141 | 125 | 137 | 132 | 99 |
| words with several senses | 34 | 22 | 28 | 28 | 14 |
| flag archaic | 5 | 7 | 48 | 26 | 3 |
| flag latinism | 6 | 10 | 3 | 12 | 5 |
| flag poetic | 5 | 3 | 6 | 13 | 1 |
| flag gallicism | 0 | 0 | 0 | 0 | 0 |
| flag realm_term | 2 | 0 | 1 | 0 | 2 |
| flag false_friend | 0 | 0 | 23 | 4 | 0 |

## Reasons of rejection

- google:gemma-4-31b-it: unknown flag ×1
- openrouter:meta/muse-glimmer-1.5: none
- openrouter:mistralai/mistral-5-nano: none
- openrouter:qwen/qwen4-35b-a3b: needs exactly one verb ×20; no answer ×16; flag ×1
- strata:iq3_s --no-think: needs exactly one verb ×68; unknown flag ×13; no answer ×4

## Words

### selvaggio (adjective) ×9, false friend

- Inf. 1:5 *esta selva selvaggia e aspra e forte*
- Inf. 6:65 *verranno al sangue, e la parte selvaggia*
- Purg. 2:52 *La turba che rimase lì, selvaggia*
- Purg. 13:71 *e cusce sì, come a sparvier selvaggio*

- **google:gemma-4-31b-it** (1) wild, savage (2) barbarous
- **openrouter:meta/muse-glimmer-1.5** wild, savage
- **openrouter:mistralai/mistral-5-nano** wild, savage
- **openrouter:qwen/qwen4-35b-a3b** (1) wild, uncultivated (of woods, wastes, ways) (2) savage, untamed, fierce
- **strata:iq3_s --no-think** (1) wild, rough (2) strange, foreign `poetic`
- **old draft** (1) wild, untamed, savage (2) of the woods, rustic `archaic` (3) unfamiliar with, unaccustomed to `archaic, false_friend:wild`

### altezza (noun) ×9, several senses

- Inf. 1:54 *ch'io perdei la speranza de l'altezza.*
- Inf. 10:59 *carcere vai per altezza d'ingegno,*
- Purg. 28:106 *in questa altezza ch'è tutta disciolta* [the Italian the English follows has “che in tutto” for “ch”, lacks “tutta”]
- Par. 10:47 *a tanta altezza, non è maraviglia;*

- **google:gemma-4-31b-it** (1) height, loftiness (2) pride, exaltation (figurative)
- **openrouter:meta/muse-glimmer-1.5** height, eminence
- **openrouter:mistralai/mistral-5-nano** (1) height, altitude (2) height, loftiness (figurative)
- **openrouter:qwen/qwen4-35b-a3b** (1) height, altitude, lofty region (2) (figurative) loftiness, sublimity
- **strata:iq3_s --no-think** height, elevation
- **old draft** (1) height, elevation (2) high place, summit (3) greatness, loftiness (figurative)

### certo (adjective) ×36, several senses

- Inf. 1:66 *«qual che tu sii, od ombra od omo certo!».*
- Inf. 17:52 *Poi che nel viso a certi li occhi porsi,*
- Purg. 7:40 *Rispuose: «Loco certo non c'è posto;*
- Par. 3:4 *e io, per confessar corretto e certo*

- **google:gemma-4-31b-it** (1) veritable, sure (2) certain, definite (3) distinct
- **openrouter:meta/muse-glimmer-1.5** (1) certain, sure (2) definite, fixed, specific
- **openrouter:mistralai/mistral-5-nano** (1) certain, sure, true (2) fixed, definite
- **openrouter:qwen/qwen4-35b-a3b** (1) certain, sure, definite (2) certain, some
- **strata:iq3_s --no-think** (1) certain, sure (2) some, certain ones `latinism`
- **old draft** (1) certain, sure, assured (2) certain, some (unspecified) (3) definite, fixed, distinct (4) real, genuine `archaic`

### nascere (verb) ×50, several senses

- Inf. 1:70 *Nacqui sub Iulio, ancor che fosse tardi,*
- Inf. 22:48 *«I' fui del regno di Navarra nato.*
- Purg. 5:47 *con quelle membra con le quai nascesti»,*
- Par. 4:130 *Nasce per quello, a guisa di rampollo,*

- **google:gemma-4-31b-it** (1) to be born `verb:body` (2) to spring, arise `verb:creation`
- **openrouter:meta/muse-glimmer-1.5** (1) to be born `verb:body` (2) to arise, spring up `verb:being`
- **openrouter:mistralai/mistral-5-nano** (1) to be born `verb:body` (2) to arise, originate `verb:being`
- **openrouter:qwen/qwen4-35b-a3b** (1) to be born `verb:body` (2) to spring up, arise, come of `verb:being`
- **strata:iq3_s --no-think** to be born `verb:body`
- **old draft** (1) to be born `verb:body` (2) to arise, spring from, originate `verb:change` (3) to sprout, emerge (of leaves) `verb:change`

### cercare (verb) ×18, several senses

- Inf. 1:84 *che m'ha fatto cercar lo tuo volume.*
- Inf. 21:124 *Cercate 'ntorno le boglienti pane;*
- Purg. 1:71 *libertà va cercando, ch'è sì cara,*
- Par. 12:121 *Ben dico, chi cercasse a foglio a foglio*

- **google:gemma-4-31b-it** (1) to search `verb:cognition` (2) to seek `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** to seek, search `verb:perception`
- **openrouter:mistralai/mistral-5-nano** to seek, search `verb:cognition`
- **openrouter:qwen/qwen4-35b-a3b** to seek, look for, search out `verb:cognition`
- **strata:iq3_s --no-think** to seek, search for `verb:cognition`
- **old draft** (1) to seek, look for `verb:perception` (2) to search through, examine, investigate `verb:cognition` (3) to roam through, travel about `archaic, verb:motion`

### seguire (verb) ×64, several senses

- Inf. 1:113 *che tu mi segui, e io sarò tua guida,*
- Inf. 16:91 *Io lo seguiva, e poco eravam iti,*
- Purg. 1:112 *El cominciò: «Figliuol, segui i miei passi:*
- Par. 2:2 *desiderosi d'ascoltar, seguiti*

- **google:gemma-4-31b-it** (1) to follow `verb:guidance` (2) to happen `verb:being`
- **openrouter:meta/muse-glimmer-1.5** (1) to follow `verb:guidance` (2) to happen, occur `verb:being`
- **openrouter:mistralai/mistral-5-nano** (1) to follow `verb:guidance` (2) to ensue, result `verb:being`
- **openrouter:qwen/qwen4-35b-a3b** (1) to follow (behind or after, in one's steps) `verb:guidance` (2) to pursue, keep to (a course, an office, an art) `verb:guidance` (3) to ensue, follow afterwards `verb:being`
- **strata:iq3_s --no-think** to follow `verb:guidance`
- **old draft** (1) to follow, go after `verb:guidance` (2) to happen, ensue `verb:being` (3) to pursue (a calling) `verb:social` (4) to continue speaking `verb:speech`

### empireo (adjective) ×1, realm term

- Inf. 2:21 *ne l'empireo ciel per padre eletto:*

- **google:gemma-4-31b-it** empyreal `latinism, poetic`
- **openrouter:meta/muse-glimmer-1.5** empyrean `latinism, poetic`
- **openrouter:mistralai/mistral-5-nano** empyrean `poetic`
- **openrouter:qwen/qwen4-35b-a3b** empyreal `poetic, latinism`
- **strata:iq3_s --no-think** empyrean `latinism`
- **old draft** empyrean (of the highest heaven) `latinism, realm_term`

### padre (noun) ×66, several senses

- Inf. 2:21 *ne l'empireo ciel per padre eletto:*
- Inf. 27:108 *e dissi: “Padre, da che tu mi lavi*
- Purg. 1:33 *che più non dee a padre alcun figliuolo.*
- Par. 1:28 *Sì rade volte, padre, se ne coglie*

- **google:gemma-4-31b-it** father
- **openrouter:meta/muse-glimmer-1.5** father
- **openrouter:mistralai/mistral-5-nano** (1) father (2) God
- **openrouter:qwen/qwen4-35b-a3b** father
- **strata:iq3_s --no-think** father
- **old draft** (1) father (2) father (as a title of respect) (3) founder, forefather

### concedere (verb) ×13, several senses

- Inf. 2:31 *Ma io, perché venirvi? o chi 'l concede?*
- Inf. 5:119 *a che e come concedette amore*
- Par. 5:116 *del trïunfo etternal concede grazia*
- Par. 25:55 *però li è conceduto che d'Egitto*

- **google:gemma-4-31b-it** (1) to grant, permit `verb:possession` (2) to lend `verb:possession`
- **openrouter:meta/muse-glimmer-1.5** to grant, allow `verb:possession`
- **openrouter:mistralai/mistral-5-nano** (1) to grant, give `verb:possession` (2) to permit, allow `verb:aspect`
- **openrouter:qwen/qwen4-35b-a3b** (1) to grant, give `verb:possession` (2) to permit, allow `verb:aspect`
- **strata:iq3_s --no-think** to grant, allow `verb:social`
- **old draft** (1) to grant, permit, allow `verb:aspect` (2) to give, lend, yield `verb:possession` (3) to admit, concede `verb:cognition`

### tosto (adjective) ×4, false friend

- Inf. 2:42 *che fu nel cominciar cotanto tosta.*
- Inf. 12:66 *mal fu la voglia tua sempre sì tosta».*
- Purg. 2:133 *né la nostra partita fu men tosta.*
- Purg. 6:60 *quella ne 'nsegnerà la via più tosta».*

- **google:gemma-4-31b-it** (1) quick, rapid (2) rash (3) quickest `archaic`
- **openrouter:meta/muse-glimmer-1.5** quick, swift, prompt
- **openrouter:mistralai/mistral-5-nano** quick, swift `poetic, false_friend:soon`
- **openrouter:qwen/qwen4-35b-a3b** quick, fast, hasty `archaic, poetic`
- **strata:iq3_s --no-think** quick, swift
- **old draft** quick, swift, hasty `archaic, false_friend:tough`

### raccomandare (verb) ×3, two to four

- Inf. 2:99 *di te, e io a te lo raccomando—.*
- Par. 11:113 *raccomandò la donna sua più cara,*
- Par. 32:126 *raccomandò di questo fior venusto.*

- **google:gemma-4-31b-it** to commend `verb:social`
- **openrouter:meta/muse-glimmer-1.5** to commend, entrust `verb:possession`
- **openrouter:mistralai/mistral-5-nano** to commend, to entrust `verb:possession`
- **openrouter:qwen/qwen4-35b-a3b** to commend, to entrust `verb:possession`
- **strata:iq3_s --no-think** to commend, entrust `verb:speech`
- **old draft** to entrust, commit to someone's care `verb:social`

### onesto (adjective) ×14, several senses

- Inf. 2:113 *fidandomi del tuo parlare onesto,*
- Inf. 10:23 *vivo ten vai così parlando onesto,*
- Purg. 1:42 *diss' el, movendo quelle oneste piume.*
- Par. 16:45 *più è tacer che ragionare onesto.*

- **google:gemma-4-31b-it** (1) noble, decorous (2) modest
- **openrouter:meta/muse-glimmer-1.5** honourable, decorous, modest `latinism`
- **openrouter:mistralai/mistral-5-nano** (1) honourable, noble `false_friend:honest` (2) proper, fitting (3) modest, chaste `false_friend:honest`
- **openrouter:qwen/qwen4-35b-a3b** (1) honourable, seemly, reverend (2) modest, chaste `false_friend:honest`
- **strata:iq3_s --no-think** honest, decent, modest
- **old draft** (1) dignified, honourable, decorous `latinism` (2) fitting, proper `latinism` (3) modest, chaste

### restare (verb) ×23, several senses

- Inf. 2:121 *Dunque: che è? perché, perché restai,*
- Inf. 16:19 *Ricominciar, come noi restammo, ei*
- Purg. 3:91 *restaro, e trasser sé in dietro alquanto,*
- Par. 28:88 *E poi che le parole sue restaro,*

- **google:gemma-4-31b-it** (1) to stop, pause `verb:position` (2) to stay, remain `verb:position`
- **openrouter:meta/muse-glimmer-1.5** to stay, remain `verb:position`
- **openrouter:mistralai/mistral-5-nano** (1) to stay, remain `verb:position` (2) to cease, stop `verb:aspect, archaic`
- **openrouter:qwen/qwen4-35b-a3b** (1) to stop, halt, cease `verb:aspect` (2) to stay, remain, be left behind `verb:position`
- **strata:iq3_s --no-think** to remain, stay, stop `verb:position`
- **old draft** (1) to stop, to halt, to pause `verb:motion` (2) to cease, to fall silent `verb:aspect` (3) to remain, to stay behind `verb:position`

### diverso (adjective) ×42, false friend

- Inf. 3:25 *Diverse lingue, orribili favelle,*
- Inf. 17:126 *che s'appressavan da diversi canti.*
- Purg. 4:71 *e diversi emisperi; onde la strada*
- Par. 1:37 *Surge ai mortali per diverse foci*

- **google:gemma-4-31b-it** (1) diverse, various (2) different, strange
- **openrouter:meta/muse-glimmer-1.5** different, diverse
- **openrouter:mistralai/mistral-5-nano** different, various
- **openrouter:qwen/qwen4-35b-a3b** different, diverse, various
- **strata:iq3_s --no-think** (1) different, diverse (2) various, sundry
- **old draft** (1) different, various, diverse (2) strange, unfamiliar `archaic, false_friend:different`

### oltre (adverb) ×31, several senses

- Inf. 3:70 *E poi ch'a riguardar oltre mi diedi,*
- Inf. 21:106 *Poi disse a noi: «Più oltre andar per questo*
- Purg. 2:84 *e io, seguendo lei, oltre mi pinsi.*
- Par. 2:74 *cagion che tu dimandi, o d'oltre in parte*

- **google:gemma-4-31b-it** (1) farther, beyond (2) more
- **openrouter:meta/muse-glimmer-1.5** (1) beyond, farther (2) more
- **openrouter:mistralai/mistral-5-nano** (1) beyond, farther, onward (2) further, more `archaic`
- **openrouter:qwen/qwen4-35b-a3b** (1) farther, further, beyond (2) more, over and above
- **strata:iq3_s --no-think** beyond, farther
- **old draft** (1) onward, forward, farther (2) further, more (3) all the way through `archaic`

### anche (adverb) ×23, frequent

- Inf. 3:120 *anche di qua nuova schiera s'auna.*
- Inf. 18:96 *e anche di Medea si fa vendetta.*
- Purg. 3:144 *come m'hai visto, e anco esto divieto;*
- Par. 8:89 *grata m'è più; e anco quest' ho caro*

- **google:gemma-4-31b-it** also, too
- **openrouter:meta/muse-glimmer-1.5** also, too
- **openrouter:mistralai/mistral-5-nano** also, too
- **openrouter:qwen/qwen4-35b-a3b** also, too, moreover
- **strata:iq3_s --no-think** also, too
- **old draft** (1) also, too, in addition (2) again, once more `archaic`

### finire (verb) ×7, frequent

- Inf. 3:130 *Finito questo, la buia campagna*
- Purg. 5:101 *nel nome di Maria fini', e quivi*
- Purg. 23:79 *Se prima fu la possa in te finita*
- Par. 19:132 *ove Anchise finì la lunga etate;*

- **google:gemma-4-31b-it** to end, finish `verb:change`
- **openrouter:meta/muse-glimmer-1.5** to finish, end `verb:aspect`
- **openrouter:mistralai/mistral-5-nano** to end, finish `verb:aspect`
- **openrouter:qwen/qwen4-35b-a3b** to end, finish, come to an end `verb:aspect`
- **strata:iq3_s --no-think** to finish, end `verb:change`
- **old draft** to finish, end, come to an end `verb:aspect`

### tuttavia (adverb) ×3, false friend

- Inf. 4:65 *ma passavam la selva tuttavia,*
- Inf. 30:141 *me tuttavia, e nol mi credea fare.*
- Purg. 31:43 *Tuttavia, perché mo vergogna porte*

- **google:gemma-4-31b-it** (1) meanwhile, all the while (2) howbeit
- **openrouter:meta/muse-glimmer-1.5** (1) meanwhile, continually (2) however, nevertheless
- **openrouter:mistralai/mistral-5-nano** (1) meanwhile, all the while `archaic, false_friend:however` (2) nevertheless
- **openrouter:qwen/qwen4-35b-a3b** (1) all the while, steady (2) nevertheless
- **strata:iq3_s --no-think** all the while, continuously
- **old draft** (1) continually, all the while `archaic, false_friend:nevertheless` (2) nevertheless, however

### grazia (noun) ×65, several senses

- Inf. 4:78 *grazïa acquista in ciel che sì li avanza».*
- Inf. 18:134 *al drudo suo quando disse “Ho io grazie*
- Purg. 1:83 *grazie riporterò di te a lei,*
- Par. 1:72 *a cui esperïenza grazia serba.*

- **google:gemma-4-31b-it** (1) grace, favour (2) thanks
- **openrouter:meta/muse-glimmer-1.5** (1) favour, grace (2) thanks
- **openrouter:mistralai/mistral-5-nano** (1) favour, grace (2) thanks
- **openrouter:qwen/qwen4-35b-a3b** (1) grace, divine favour (2) thanks (in the plural)
- **strata:iq3_s --no-think** grace, favour
- **old draft** (1) divine grace, divine favour (2) thanks, gratitude (3) favour, goodwill, approval

### satiro (noun) ×1, false friend

- Inf. 4:89 *l'altro è Orazio satiro che vene;*

- **google:gemma-4-31b-it** satirist `latinism`
- **openrouter:meta/muse-glimmer-1.5** satirist `poetic`
- **openrouter:mistralai/mistral-5-nano** satirist `archaic, false_friend:satyr`
- **openrouter:qwen/qwen4-35b-a3b** satirist `latinism`
- **strata:iq3_s --no-think** satirist
- **old draft** satirist `archaic, latinism, false_friend:satyr`

### esaltare (verb) ×4, no draft

- Inf. 4:120 *che del vedere in me stesso m'essalto.*
- Par. 19:14 *son io qui essaltato a quella gloria*
- Par. 23:86 *sù t'essaltasti, per largirmi loco*
- Par. 29:61 *per che le viste lor furo essaltate*

- **google:gemma-4-31b-it** (1) to glory `verb:emotion` (2) to exalt, uplift `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** (1) to exalt, lift up `verb:motion` (2) to exult, rejoice `verb:emotion`
- **openrouter:mistralai/mistral-5-nano** (1) to lift up, to exalt `verb:motion` (2) to exult, to rejoice `verb:emotion`
- **openrouter:qwen/qwen4-35b-a3b** (1) to exalt, to raise on high (figurative) `verb:change` (2) to exult, to rejoice `verb:emotion`
- **strata:iq3_s --no-think** to exalt, lift up `verb:change`
- **old draft** (no answer)

### fatto (noun) ×12, several senses

- Inf. 4:147 *che molte volte al fatto il dir vien meno.*
- Inf. 31:30 *acciò che 'l fatto men ti paia strano,*
- Purg. 6:54 *ma 'l fatto è d'altra forma che non stanzi.*
- Par. 16:61 *tal fatto è fiorentino e cambia e merca,*

- **google:gemma-4-31b-it** (1) deed, reality, fact (2) feat
- **openrouter:meta/muse-glimmer-1.5** (1) fact, reality (2) deed, feat (3) made person
- **openrouter:mistralai/mistral-5-nano** (1) fact, reality (2) deed, act (3) person, man `archaic`
- **openrouter:qwen/qwen4-35b-a3b** deed, act, fact, thing done
- **strata:iq3_s --no-think** deed, act, fact
- **old draft** (1) fact, reality, state of affairs (2) deed, act, feat (3) event, occurrence

### ringhiare (verb) ×1, once

- Inf. 5:4 *Stavvi Minòs orribilmente, e ringhia:*

- **google:gemma-4-31b-it** to grin, snarl `verb:sound`
- **openrouter:meta/muse-glimmer-1.5** to snarl, growl `verb:sound`
- **openrouter:mistralai/mistral-5-nano** to growl `verb:sound`
- **openrouter:qwen/qwen4-35b-a3b** to grunt, to growl `verb:sound`
- **strata:iq3_s --no-think** to snarl, growl `verb:sound`
- **old draft** to growl, snarl `verb:sound`

### male (adverb) ×43, several senses

- Inf. 5:7 *Dico che quando l'anima mal nata*
- Inf. 18:76 *lo viso in te di quest' altri mal nati,*
- Purg. 4:72 *che mal non seppe carreggiar Fetòn,*
- Par. 4:61 *Questo principio, male inteso, torse*

- **google:gemma-4-31b-it** badly, ill
- **openrouter:meta/muse-glimmer-1.5** badly, ill
- **openrouter:mistralai/mistral-5-nano** badly, ill
- **openrouter:qwen/qwen4-35b-a3b** badly, ill, amiss
- **strata:iq3_s --no-think** badly, ill
- **old draft** (1) badly, wrongly, poorly (2) to one's harm, to one's misfortune (3) painfully, bitterly

### pure (adverb) ×164, several senses

- Inf. 5:21 *E 'l duca mio a lui: «Perché pur gride?*
- Inf. 22:16 *Pur a la pegola era la mia 'ntesa,*
- Purg. 2:44 *tal che faria beato pur descripto;* [the Italian the English follows has “parea” for “faria”, has “per iscritto” for “pur descripto”]
- Par. 1:51 *pur come pelegrin che tornar vuole,*

- **google:gemma-4-31b-it** (1) only, just (2) still, yet
- **openrouter:meta/muse-glimmer-1.5** (1) only, merely (2) just, simply
- **openrouter:mistralai/mistral-5-nano** (1) only, merely `poetic` (2) also, even `archaic` (3) just, exactly `poetic` (4) yet, however `archaic`
- **openrouter:qwen/qwen4-35b-a3b** (1) only, merely (2) just, exactly (in pur come) (3) still, yet, nevertheless
- **strata:iq3_s --no-think** (1) only, merely (2) even, just
- **old draft** (1) only, merely `poetic` (2) still, continually, always `archaic` (3) just, precisely `poetic` (4) yet, nevertheless

### rovina (noun) ×11, no draft

- Inf. 5:34 *Quando giungon davanti a la ruina,*
- Inf. 12:32 *forse a questa ruina, ch'è guardata*
- Purg. 3:50 *la più rotta ruina è una scala,* [the Italian the English follows has “romita via” for “rotta ruina”]
- Par. 8:108 *che non sarebbero arti, ma ruine;*

- **google:gemma-4-31b-it** (1) ruin, destruction (2) fallen mass, debris
- **openrouter:meta/muse-glimmer-1.5** ruin, destruction
- **openrouter:mistralai/mistral-5-nano** (1) destruction, ruin (2) ruins, wreckage
- **openrouter:qwen/qwen4-35b-a3b** (1) ruin, destruction, overthrow (2) ruins, fallen mass of a broken wall or building
- **strata:iq3_s --no-think** ruin, collapse, heap of ruins
- **old draft** (no answer)

### radice (noun) ×15, several senses

- Inf. 5:124 *Ma s'a conoscer la prima radice*
- Inf. 13:73 *Per le nove radici d'esto legno*
- Purg. 11:33 *da quei c'hanno al voler buona radice?*
- Par. 8:123 *convien di vostri effetti le radici:*

- **google:gemma-4-31b-it** root
- **openrouter:meta/muse-glimmer-1.5** (1) root (2) origin, source
- **openrouter:mistralai/mistral-5-nano** (1) source, origin (2) root (of a plant)
- **openrouter:qwen/qwen4-35b-a3b** root, source, origin
- **strata:iq3_s --no-think** (1) root (2) origin, source (figurative)
- **old draft** (1) root, source, origin (figurative) (2) root (of a plant) (3) ancestor, progenitor (figurative)

### pianta (noun) ×38, frequent

- Inf. 6:35 *la greve pioggia, e ponavam le piante*
- Inf. 15:74 *di lor medesme, e non tocchin la pianta,*
- Purg. 1:103 *null' altra pianta che facesse fronda*
- Par. 7:139 *L'anima d'ogne bruto e de le piante*

- **google:gemma-4-31b-it** (1) plant (2) sole (of the foot)
- **openrouter:meta/muse-glimmer-1.5** (1) plant, tree (2) foot, sole `archaic` (3) planting
- **openrouter:mistralai/mistral-5-nano** (1) plant (2) foot, sole (3) offshoot, offspring `archaic`
- **openrouter:qwen/qwen4-35b-a3b** (1) plant, tree (2) sole of the foot
- **strata:iq3_s --no-think** (1) plant (2) sole (of the foot)
- **old draft** (1) plant, tree (2) sole of the foot, foot

### acceso (adjective) ×19, frequent

- Inf. 6:75 *le tre faville c'hanno i cuori accesi».*
- Inf. 19:25 *Le piante erano a tutti accese intrambe;*
- Purg. 5:37 *Vapori accesi non vid' io sì tosto*
- Par. 1:79 *parvemi tanto allor del cielo acceso*

- **google:gemma-4-31b-it** kindled, glowing-hot, flaming
- **openrouter:meta/muse-glimmer-1.5** (1) lit, burning (2) inflamed, ardent
- **openrouter:mistralai/mistral-5-nano** kindled, burning
- **openrouter:qwen/qwen4-35b-a3b** kindled, lighted, burning, inflamed
- **strata:iq3_s --no-think** kindled, inflamed
- **old draft** kindled, burning, glowing

### soverchio (noun) ×6, frequent

- Inf. 7:48 *in cui usa avarizia il suo soperchio».*
- Inf. 21:51 *non far sopra la pegola soverchio».*
- Purg. 17:53 *e per soverchio sua figura vela,*
- Purg. 22:96 *mentre che del salire avem soverchio,*

- **google:gemma-4-31b-it** (1) excess, superfluity (2) covering
- **openrouter:meta/muse-glimmer-1.5** excess, superfluity
- **openrouter:mistralai/mistral-5-nano** excess, surplus `archaic`
- **openrouter:qwen/qwen4-35b-a3b** excess, over-much, superfluity
- **strata:iq3_s --no-think** (1) excess, surplus (2) more than enough, too much
- **old draft** (1) excess, surplus (2) projection, protruding part `archaic`

### galeotto (noun) ×2, false friend

- Inf. 8:17 *sotto 'l governo d'un sol galeoto,*
- Purg. 2:27 *allor che ben conobbe il galeotto,*

- **google:gemma-4-31b-it** steersman, pilot
- **openrouter:meta/muse-glimmer-1.5** pilot, steersman
- **openrouter:mistralai/mistral-5-nano** steersman, pilot `archaic, false_friend:go-between`
- **openrouter:qwen/qwen4-35b-a3b** galley-slave, galley-steersman
- **strata:iq3_s --no-think** galley-slave, rower
- **old draft** oarsman, helmsman `archaic, false_friend:convict`

### passare (noun) ×2, variant

- Inf. 8:101 *e se 'l passar più oltre ci è negato,* [the Italian the English follows has “andar” for “passar”, has “c” for “ci”]
- Purg. 31:26 *trovasti, per che del passare innanzi*

- **google:gemma-4-31b-it** passing, passage
- **openrouter:meta/muse-glimmer-1.5** passage, going
- **openrouter:mistralai/mistral-5-nano** going, passage `archaic`
- **openrouter:qwen/qwen4-35b-a3b** passing, going past (of going onward)
- **strata:iq3_s --no-think** passing, going through
- **old draft** passage, advance

### inchinare (verb) ×3, variant

- Inf. 9:87 *ch'i' stessi queto ed inchinassi ad esso.*
- Purg. 9:11 *vinto dal sonno, in su l'erba inchinai*
- Purg. 21:130 *Già s'inchinava ad abbracciar li piedi* [the Italian the English follows has “si chinava” for “s inchinava”]

- **google:gemma-4-31b-it** to bow, stoop `verb:position`
- **openrouter:meta/muse-glimmer-1.5** to bow, bend down `verb:motion`
- **openrouter:mistralai/mistral-5-nano** to bow, to bend down `verb:position`
- **openrouter:qwen/qwen4-35b-a3b** to bow, to bend down `verb:position`
- **strata:iq3_s --no-think** to bow, bend down `verb:motion`
- **old draft** (1) to bow (in respect) `verb:social` (2) to bend down, sink down `verb:motion`

### dispetto (noun) ×7, false friend

- Inf. 10:36 *com' avesse l'inferno a gran dispitto.*
- Inf. 16:29 *rende in dispetto noi e nostri prieghi»,*
- Purg. 11:64 *ogn' uomo ebbi in despetto tanto avante,*
- Par. 11:90 *né per parer dispetto a maraviglia;*

- **google:gemma-4-31b-it** (1) contempt, scorn (2) anger, spite
- **openrouter:meta/muse-glimmer-1.5** (1) contempt, scorn (2) anger, insult
- **openrouter:mistralai/mistral-5-nano** (1) contempt, scorn `archaic, false_friend:spite` (2) insults, revilings `archaic` (3) anger, resentment
- **openrouter:qwen/qwen4-35b-a3b** (1) scorn, contempt, despite (2) spite, anger, ill-will
- **strata:iq3_s --no-think** (1) scorn, contempt (2) anger, wrath
- **old draft** contempt, scorn `false_friend:spite`

### avaccio (adverb) ×3, no draft

- Inf. 10:116 *per ch'i' pregai lo spirto più avaccio*
- Inf. 33:106 *Ond' elli a me: «Avaccio sarai dove*
- Par. 16:70 *e cieco toro più avaccio cade*

- **google:gemma-4-31b-it** quickly, soon `archaic`
- **openrouter:meta/muse-glimmer-1.5** soon, quickly `archaic`
- **openrouter:mistralai/mistral-5-nano** quickly, soon `archaic`
- **openrouter:qwen/qwen4-35b-a3b** quickly, at once `archaic`
- **strata:iq3_s --no-think** quickly, soon `archaic`
- **old draft** (no answer)

### rotto (adjective) ×14, several senses

- Inf. 11:2 *che facevan gran pietre rotte in cerchio,*
- Inf. 14:112 *Ciascuna parte, fuor che l'oro, è rotta*
- Purg. 1:46 *Son le leggi d'abisso così rotte?*
- Purg. 4:31 *Noi salavam per entro 'l sasso rotto,*

- **google:gemma-4-31b-it** broken, fractured
- **openrouter:meta/muse-glimmer-1.5** broken, shattered, cleft
- **openrouter:mistralai/mistral-5-nano** broken, ruined
- **openrouter:qwen/qwen4-35b-a3b** broken, cracked, fissured
- **strata:iq3_s --no-think** (1) broken (2) cracked, cleft
- **old draft** (1) broken, split, cleft (2) defeated, thwarted (figurative) `archaic` (3) violated (of laws)

### procedere (verb) ×22, several senses

- Inf. 11:67 *E io: «Maestro, assai chiara procede*
- Inf. 23:81 *e poi secondo il suo passo procedi».*
- Purg. 9:52 *Dianzi, ne l'alba che procede al giorno,* [the Italian the English follows has “nell” for “ne l”, has “precede” for “procede”]
- Par. 5:4 *non ti maravigliar, ché ciò procede*

- **google:gemma-4-31b-it** (1) to proceed, advance `verb:motion` (2) to arise, result `verb:being`
- **openrouter:meta/muse-glimmer-1.5** (1) to proceed, go forward `verb:motion` (2) to arise from, come from `verb:being`
- **openrouter:mistralai/mistral-5-nano** (1) to proceed, advance `verb:motion` (2) to go ahead, lead `verb:guidance` (3) to arise, originate `verb:being`
- **openrouter:qwen/qwen4-35b-a3b** (1) to go forward, advance, move on `verb:motion` (2) to proceed from, arise (out of) `verb:motion`
- **strata:iq3_s --no-think** (1) to proceed `verb:motion` (2) to be in advance (of) `verb:position`
- **old draft** (1) to go forward, advance, proceed `verb:motion` (2) to go before, lead the way `verb:guidance` (3) to arise, result, spring from `verb:being`

### balzo (noun) ×7, realm term

- Inf. 11:115 *e 'l balzo via là oltra si dismonta».*
- Inf. 29:95 *con questo vivo giù di balzo in balzo,*
- Purg. 4:47 *additandomi un balzo poco in sùe*
- Purg. 9:50 *vedi là il balzo che 'l chiude dintorno;*

- **google:gemma-4-31b-it** (1) ledge, cliff (2) terrace, rampart `realm_term`
- **openrouter:meta/muse-glimmer-1.5** (1) terrace, raised terrace, rampart (2) steep, cliff
- **openrouter:mistralai/mistral-5-nano** (1) terrace, ledge `archaic, false_friend:jump, realm_term` (2) steep bank, cliff `archaic, false_friend:jump`
- **openrouter:qwen/qwen4-35b-a3b** ledge, terrace, ledge-like shelf
- **strata:iq3_s --no-think** (1) steep bank, cliff (2) ledge, terrace (of a mountain) `realm_term`
- **old draft** (1) rocky ledge, terrace `realm_term` (2) cliff, steep rocky slope

### tentare (verb) ×7, false friend

- Inf. 12:67 *Poi mi tentò, e disse: «Quelli è Nesso,*
- Inf. 24:30 *ma tenta pria s'è tal ch'ella ti reggia».*
- Purg. 16:136 *«O tuo parlar m'inganna, o el mi tenta»,*
- Par. 24:37 *tenta costui di punti lievi e gravi,*

- **google:gemma-4-31b-it** (1) to touch `verb:contact` (2) to try, test `verb:cognition` (3) to tempt `verb:emotion`
- **openrouter:meta/muse-glimmer-1.5** (1) to try, test, attempt `verb:cognition` (2) to touch `verb:contact` (3) to tempt `verb:emotion`
- **openrouter:mistralai/mistral-5-nano** (1) to try, test `verb:cognition` (2) to touch `archaic, false_friend:to try, verb:contact`
- **openrouter:qwen/qwen4-35b-a3b** (1) to test, try, examine `verb:cognition` (2) to touch `verb:contact, archaic`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (1) to touch, nudge `archaic, latinism, false_friend:to attempt, verb:contact` (2) to test, probe, sound `latinism, verb:conflict`

### sortire (verb) ×8, false friend

- Inf. 12:75 *del sangue più che sua colpa sortille».*
- Inf. 19:95 *oro od argento, quando fu sortito*
- Par. 4:37 *Qui si mostraro, non perché sortita*
- Par. 22:120 *la vostra regïon mi fu sortita.*

- **google:gemma-4-31b-it** (1) to allot, assign `verb:possession` (2) to choose `verb:social`
- **openrouter:meta/muse-glimmer-1.5** to be allotted, assigned, destined `verb:possession`
- **openrouter:mistralai/mistral-5-nano** to assign, allot, appoint `archaic, false_friend:to go out, verb:possession`
- **openrouter:qwen/qwen4-35b-a3b** to allot, assign (by lot), appoint `verb:possession, archaic`
- **strata:iq3_s --no-think** (no answer)
- **old draft** to allot, assign by lot `latinism, false_friend:to go out, verb:possession`

### quindi (adverb) ×50, false friend

- Inf. 12:126 *e quindi fu del fosso il nostro passo.* [the Italian the English follows has “quivi” for “quindi”]
- Inf. 18:103 *Quindi sentimmo gente che si nicchia*
- Purg. 1:96 *sì ch'ogne sucidume quindi stinghe;*
- Par. 4:53 *credendo quella quindi esser decisa*

- **google:gemma-4-31b-it** (1) thence, from there (2) thereon, in that place
- **openrouter:meta/muse-glimmer-1.5** (1) thence, from there (2) then, therefore
- **openrouter:mistralai/mistral-5-nano** (1) there, from there, to there `archaic, false_friend:therefore` (2) therefore, accordingly
- **openrouter:qwen/qwen4-35b-a3b** (1) from there, from that place, from that point (2) there, in that place, on that side
- **strata:iq3_s --no-think** (1) there, thence, from there (2) hither, to there (in 'or quinci or quindi')
- **old draft** (1) from there, thence `archaic, false_friend:therefore` (2) therefore, for this reason (3) then, afterwards `archaic`

### nocchio (noun) ×1, once

- Inf. 13:89 *in questi nocchi; e dinne, se tu puoi,*

- **google:gemma-4-31b-it** knot
- **openrouter:meta/muse-glimmer-1.5** knot
- **openrouter:mistralai/mistral-5-nano** knot
- **openrouter:qwen/qwen4-35b-a3b** knot (in wood)
- **strata:iq3_s --no-think** knot, joint
- **old draft** knot (in wood)

### sorprendere (verb) ×3, variant

- Inf. 13:111 *quando noi fummo d'un romor sorpresi,*
- Purg. 2:13 *Ed ecco, qual, sorpreso dal mattino,* [the Italian the English follows has “sul presso del” for “sorpreso dal”]
- Purg. 21:63 *l'alma sorprende, e di voler le giova.*

- **google:gemma-4-31b-it** (1) to surprise `verb:cognition` (2) to fill, seize `verb:possession`
- **openrouter:meta/muse-glimmer-1.5** (1) to surprise, take by surprise `verb:emotion` (2) to seize, take hold of `verb:contact`
- **openrouter:mistralai/mistral-5-nano** to surprise, to catch `verb:possession`
- **openrouter:qwen/qwen4-35b-a3b** (1) to surprise, to seize unawares `verb:contact` (2) to seize, to take hold of `verb:contact`
- **strata:iq3_s --no-think** to surprise, take by surprise `verb:change`
- **old draft** (1) to take by surprise, startle `verb:emotion` (2) to seize, take hold of `archaic, verb:contact`

### recente (adjective) ×2, two to four

- Inf. 16:11 *ricenti e vecchie, da le fiamme incese!*
- Par. 32:76 *Bastavasi ne' secoli recenti*

- **google:gemma-4-31b-it** recent `latinism`
- **openrouter:meta/muse-glimmer-1.5** recent, new
- **openrouter:mistralai/mistral-5-nano** recent, new
- **openrouter:qwen/qwen4-35b-a3b** recent, fresh `latinism`
- **strata:iq3_s --no-think** recent, fresh
- **old draft** fresh, new, recent

### corcare (verb) ×3, two to four

- Inf. 17:30 *bestia malvagia che colà si corca».*
- Purg. 17:9 *lo sole in pria, che già nel corcar era.*
- Purg. 27:68 *che 'l sol corcar, per l'ombra che si spense,*

- **google:gemma-4-31b-it** (1) to couch, lie down `verb:position` (2) to set, go down (of the sun) `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** (1) to set, of the sun `verb:motion` (2) to lie down, couch `verb:position`
- **openrouter:mistralai/mistral-5-nano** (1) to set (of the sun) `archaic, verb:motion` (2) to lie down `archaic, verb:position`
- **openrouter:qwen/qwen4-35b-a3b** (1) to lie down, to couch `verb:position, poetic` (2) to set, to go down (of the sun) `verb:position, poetic`
- **strata:iq3_s --no-think** to set, go down (of the sun); to crouch, lie down `verb:motion`
- **old draft** (1) to set (of the sun) `poetic, verb:motion` (2) to lie down, recline `poetic, verb:position`

### bassare (verb) ×1, once

- Inf. 18:47 *bassando 'l viso; ma poco li valse,*

- **google:gemma-4-31b-it** to lower `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** to lower, bring down `verb:motion`
- **openrouter:mistralai/mistral-5-nano** to lower `verb:position`
- **openrouter:qwen/qwen4-35b-a3b** to lower, to bend down `verb:position, archaic`
- **strata:iq3_s --no-think** to lower, bend down `verb:motion`
- **old draft** to lower, bow `archaic, verb:motion`

### brutto (noun) ×1, false friend

- Inf. 18:119 *di riguardar più me che li altri brutti?».*

- **google:gemma-4-31b-it** ugly person, nasty thing
- **openrouter:meta/muse-glimmer-1.5** foul, ugly thing
- **openrouter:mistralai/mistral-5-nano** ugly ones
- **openrouter:qwen/qwen4-35b-a3b** nasty, foul one (as noun)
- **strata:iq3_s --no-think** ugly one, foul spirit
- **old draft** filthy person `archaic, false_friend:ugly person`

### fante (noun) ×5, several senses

- Inf. 18:130 *di quella sozza e scapigliata fante*
- Inf. 21:94 *così vid' ïo già temer li fanti*
- Purg. 11:66 *e sallo in Campagnatico ogne fante.*
- Par. 33:107 *pur a quel ch'io ricordo, che d'un fante*

- **google:gemma-4-31b-it** (1) foot soldier (2) servant, strumpet (3) human being (4) infant
- **openrouter:meta/muse-glimmer-1.5** (1) child, infant, young person (2) footman, soldier
- **openrouter:mistralai/mistral-5-nano** (1) child, infant `archaic, false_friend:infantryman` (2) foot soldier, infantryman (3) woman `archaic, false_friend:infantryman` (4) human being, person `archaic, false_friend:infantryman`
- **openrouter:qwen/qwen4-35b-a3b** (1) child, infant (2) foot soldier (3) woman, female `archaic`
- **strata:iq3_s --no-think** (1) servant, foot-soldier (2) child, infant
- **old draft** (1) foot soldier (2) servant, maidservant `archaic, false_friend:infantryman` (3) child, one who can speak `archaic, latinism, false_friend:infantryman`

### soverchiare (verb) ×9, frequent

- Inf. 19:22 *Fuor de la bocca a ciascun soperchiava*
- Inf. 23:138 *che giace in costa e nel fondo soperchia».*
- Purg. 2:6 *che le caggion di man quando soverchia;*
- Par. 13:6 *che soperchia de l'aere ogne compage;*

- **google:gemma-4-31b-it** (1) to cover, overhang `verb:position` (2) to surmount, overcome `verb:conflict`
- **openrouter:meta/muse-glimmer-1.5** to overcome, surmount, exceed `verb:conflict`
- **openrouter:mistralai/mistral-5-nano** (1) to surpass, overcome `verb:conflict` (2) to project, protrude `archaic, false_friend:to surpass, verb:position`
- **openrouter:qwen/qwen4-35b-a3b** (1) to prevail over, surpass, overcome `verb:conflict` (2) to overtop, rise above, project over `verb:position`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (1) to overcome, surpass, exceed `archaic, verb:conflict` (2) to rise above, climb over `archaic, verb:motion`

### consorte (noun) ×5, several senses

- Inf. 19:32 *guizzando più che li altri suoi consorti»,*
- Purg. 11:68 *superbia fa, ché tutti miei consorti*
- Purg. 15:45 *e ‘divieto’ e ‘consorte’ menzionando?».*
- Par. 16:139 *era onorata, essa e suoi consorti:*

- **google:gemma-4-31b-it** (1) companion, fellow (2) partner, associate
- **openrouter:meta/muse-glimmer-1.5** fellow, companion, associate
- **openrouter:mistralai/mistral-5-nano** companion, associate, partner `archaic, false_friend:spouse`
- **openrouter:qwen/qwen4-35b-a3b** companion, fellow, comrade
- **strata:iq3_s --no-think** (1) companion, fellow (2) partner, associate
- **old draft** (1) companion, one who shares the same lot `latinism, false_friend:spouse` (2) sharing, partnership `archaic` (3) kinsman, member of the same house `archaic, false_friend:spouse`

### veneziano (noun) ×1, no draft

- Inf. 21:7 *Quale ne l'arzanà de' Viniziani*

- **google:gemma-4-31b-it** Venetian
- **openrouter:meta/muse-glimmer-1.5** Venetian
- **openrouter:mistralai/mistral-5-nano** Venetians
- **openrouter:qwen/qwen4-35b-a3b** Venetian
- **strata:iq3_s --no-think** Venetian
- **old draft** (no answer)

### scampo (noun) ×1, once

- Inf. 22:3 *e talvolta partir per loro scampo;*

- **google:gemma-4-31b-it** escape
- **openrouter:meta/muse-glimmer-1.5** escape
- **openrouter:mistralai/mistral-5-nano** escape
- **openrouter:qwen/qwen4-35b-a3b** escape, safety `archaic, poetic`
- **strata:iq3_s --no-think** escape, evasion
- **old draft** escape, safety

### contro (adverb) ×3, no draft

- Inf. 22:34 *e Graffiacan, che li era più di contra,*
- Purg. 10:67 *Di contra, effigïata ad una vista*
- Purg. 14:132 *voce che giunse di contra dicendo:*

- **google:gemma-4-31b-it** (1) opposite, across from (2) against `archaic`
- **openrouter:meta/muse-glimmer-1.5** against, opposite `archaic`
- **openrouter:mistralai/mistral-5-nano** opposite, against `archaic`
- **openrouter:qwen/qwen4-35b-a3b** (1) opposite, across `archaic` (2) against, toward `archaic`
- **strata:iq3_s --no-think** opposite, facing `archaic`
- **old draft** (no answer)

### temperare (verb) ×9, several senses

- Inf. 24:2 *che 'l sole i crin sotto l'Aquario tempra*
- Inf. 24:6 *ma poco dura a la sua penna tempra,*
- Purg. 28:3 *ch'a li occhi temperava il novo giorno,*
- Par. 1:42 *più a suo modo tempera e suggella.*

- **google:gemma-4-31b-it** (1) to soften, temper `verb:change` (2) to tune, adjust `verb:creation` (3) to modulate, give measure to `verb:creation`
- **openrouter:meta/muse-glimmer-1.5** to temper, moderate, tune `verb:change`
- **openrouter:mistralai/mistral-5-nano** (1) to mix, blend `verb:change` (2) to moderate, adjust `verb:change`
- **openrouter:qwen/qwen4-35b-a3b** (1) to temper, regulate, adjust, attune (keep within due measure) `verb:change` (2) to mix, blend `verb:change`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (1) to temper, moderate `verb:change` (2) to tune, attune `archaic, verb:sound` (3) to shape, sharpen `archaic, verb:creation`

### crosciare (verb) ×1, once

- Inf. 24:120 *che cotai colpi per vendetta croscia!*

- **google:gemma-4-31b-it** to shower `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** to shower down `archaic, verb:motion`
- **openrouter:mistralai/mistral-5-nano** to shower down, to rain down `verb:motion`
- **openrouter:qwen/qwen4-35b-a3b** to rain down, to shower (blows) `verb:conflict, poetic, archaic`
- **strata:iq3_s --no-think** to shower, rain down `verb:creation`
- **old draft** to pour down, shower `archaic, verb:motion`

### avvolgere (verb) ×3, variant

- Inf. 25:5 *perch' una li s'avvolse allora al collo,*
- Inf. 34:132 *col corso ch'elli avvolge, e poco pende.*
- Par. 22:99 *poi, come turbo, in sù tutto s'avvolse.* [the Italian the English follows has “accolse” for “avvolse”]

- **google:gemma-4-31b-it** (1) to coil, wrap `verb:contact` (2) to wind, follow a tortuous course `verb:motion` (3) to gather, whirl up `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** to wind, coil around `verb:contact`
- **openrouter:mistralai/mistral-5-nano** to wind, to wrap, to coil `verb:contact`
- **openrouter:qwen/qwen4-35b-a3b** (1) to wind, to coil around `verb:contact` (2) to wind, to take a winding course `verb:motion` (3) to wrap, to gather up `verb:contact`
- **strata:iq3_s --no-think** to coil, wrap around; to wind (of a course) `verb:motion`
- **old draft** to wrap, coil, wind round `verb:contact`

### armento (noun) ×1, once

- Inf. 25:30 *del grande armento ch'elli ebbe a vicino;*

- **google:gemma-4-31b-it** herd
- **openrouter:meta/muse-glimmer-1.5** herd, flock
- **openrouter:mistralai/mistral-5-nano** herd, flock
- **openrouter:qwen/qwen4-35b-a3b** herd `archaic, latinism`
- **strata:iq3_s --no-think** herd
- **old draft** herd `latinism`

### istra (adverb) ×1, variant

- Inf. 27:21 *dicendo “Istra ten va, più non t'adizzo”,* [the Italian the English follows has “issa” for “istra”]

- **google:gemma-4-31b-it** hence, away `archaic`
- **openrouter:meta/muse-glimmer-1.5** now `archaic`
- **openrouter:mistralai/mistral-5-nano** now, straightaway `archaic`
- **openrouter:qwen/qwen4-35b-a3b** away, gone `archaic`
- **strata:iq3_s --no-think** now, at once `archaic`
- **old draft** now (Lombard dialect) `archaic`

### credere (noun) ×5, frequent

- Inf. 27:69 *e certo il creder mio venìa intero,*
- Par. 2:62 *nel falso il creder tuo, se bene ascolti*
- Par. 13:50 *e vedräi il tuo credere e 'l mio dire*
- Par. 24:128 *la forma qui del pronto creder mio,*

- **google:gemma-4-31b-it** belief, thought
- **openrouter:meta/muse-glimmer-1.5** belief, faith
- **openrouter:mistralai/mistral-5-nano** belief, faith `archaic`
- **openrouter:qwen/qwen4-35b-a3b** belief, faith, trusting, what is believed
- **strata:iq3_s --no-think** belief
- **old draft** belief, opinion

### somiglianza (noun) ×2, no draft

- Inf. 28:72 *se troppa simiglianza non m'inganna,*
- Par. 15:78 *che tutte simiglianze sono scarse.*

- **google:gemma-4-31b-it** resemblance, illustration
- **openrouter:meta/muse-glimmer-1.5** likeness, resemblance
- **openrouter:mistralai/mistral-5-nano** likeness, resemblance
- **openrouter:qwen/qwen4-35b-a3b** (1) likeness, resemblance (2) simile, comparison
- **strata:iq3_s --no-think** likeness, resemblance
- **old draft** (no answer)

### registrare (verb) ×2, variant

- Inf. 29:57 *punisce i falsador che qui registra.*
- Purg. 30:63 *che di necessità qui si registra,* [the Italian the English follows has “regista” for “registra”]

- **google:gemma-4-31b-it** to register, record `verb:speech`
- **openrouter:meta/muse-glimmer-1.5** to record, register `verb:speech`
- **openrouter:mistralai/mistral-5-nano** to record, to register `verb:speech`
- **openrouter:qwen/qwen4-35b-a3b** to record, register (in a register or list) `verb:speech`
- **strata:iq3_s --no-think** to register, record `verb:speech`
- **old draft** to register, record `verb:speech`

### fonda (noun) ×1, variant

- Inf. 29:131 *Caccia d'Ascian la vigna e la gran fonda,* [the Italian the English follows has “fronda” for “fonda”]

- **google:gemma-4-31b-it** forest, estate
- **openrouter:meta/muse-glimmer-1.5** estate, land
- **openrouter:mistralai/mistral-5-nano** estate, landed property `archaic`
- **openrouter:qwen/qwen4-35b-a3b** estate, manor `latinism`
- **strata:iq3_s --no-think** farm, estate
- **old draft** purse, wealth `archaic`

### invetriato (adjective) ×1, no draft

- Inf. 33:128 *le 'nvetrïate lagrime dal volto,*

- **google:gemma-4-31b-it** glazen, glassy `poetic`
- **openrouter:meta/muse-glimmer-1.5** glassy `poetic`
- **openrouter:mistralai/mistral-5-nano** glassy, glazed
- **openrouter:qwen/qwen4-35b-a3b** glassy, transparent `poetic`
- **strata:iq3_s --no-think** glassy, like glass
- **old draft** (no answer)

### racchiudere (verb) ×1, once

- Inf. 33:138 *poscia passati ch'el fu sì racchiuso».*

- **google:gemma-4-31b-it** to shut up, enclose `verb:position`
- **openrouter:meta/muse-glimmer-1.5** to shut up, enclose `verb:change`
- **openrouter:mistralai/mistral-5-nano** to shut up, to enclose `verb:change`
- **openrouter:qwen/qwen4-35b-a3b** to shut up, to enclose `verb:contact`
- **strata:iq3_s --no-think** to shut in, enclose `verb:position`
- **old draft** to shut in, enclose `verb:contact`

### vispistrello (noun) ×1, once

- Inf. 34:49 *Non avean penne, ma di vispistrello*

- **google:gemma-4-31b-it** bat
- **openrouter:meta/muse-glimmer-1.5** bat
- **openrouter:mistralai/mistral-5-nano** bat `archaic`
- **openrouter:qwen/qwen4-35b-a3b** bat (the animal)
- **strata:iq3_s --no-think** bat
- **old draft** bat `archaic`

### paradiso (noun) ×13, realm term

- Purg. 1:99 *ministro, ch'è di quei di paradiso.*
- Par. 3:89 *in cielo è paradiso, etsi la grazia*
- Par. 14:38 *di paradiso, tanto il nostro amore*
- Par. 23:61 *e così, figurando il paradiso,*

- **google:gemma-4-31b-it** paradise `realm_term`
- **openrouter:meta/muse-glimmer-1.5** Paradise, heaven
- **openrouter:mistralai/mistral-5-nano** Paradise
- **openrouter:qwen/qwen4-35b-a3b** Paradise, heaven, the heavenly paradise
- **strata:iq3_s --no-think** Paradise (the realm of the blessed) `realm_term`
- **old draft** Paradise, heaven `realm_term`

### descritto (adjective) ×1, variant

- Purg. 2:44 *tal che faria beato pur descripto;* [the Italian the English follows has “parea” for “faria”, has “per iscritto” for “pur descripto”]

- **google:gemma-4-31b-it** described, writ `poetic`
- **openrouter:meta/muse-glimmer-1.5** written, inscribed `latinism`
- **openrouter:mistralai/mistral-5-nano** described, written `archaic`
- **openrouter:qwen/qwen4-35b-a3b** written, inscribed `archaic, poetic`
- **strata:iq3_s --no-think** written down
- **old draft** written, set down in writing `latinism`

### timidetto (adjective) ×1, once

- Purg. 3:81 *timidette atterrando l'occhio e 'l muso;*

- **google:gemma-4-31b-it** timid, shy
- **openrouter:meta/muse-glimmer-1.5** timid, fearful
- **openrouter:mistralai/mistral-5-nano** timid, fearful `archaic`
- **openrouter:qwen/qwen4-35b-a3b** timid, fearful `archaic`
- **strata:iq3_s --no-think** timid
- **old draft** somewhat timid

### rivelare (verb) ×3, two to four

- Purg. 3:143 *revelando a la mia buona Costanza*
- Par. 21:120 *sì che tosto convien che si riveli.*
- Par. 29:133 *e se tu guardi quel che si revela*

- **google:gemma-4-31b-it** to reveal `verb:speech`
- **openrouter:meta/muse-glimmer-1.5** to reveal, to disclose `verb:speech`
- **openrouter:mistralai/mistral-5-nano** to reveal, to disclose, to make known `verb:speech`
- **openrouter:qwen/qwen4-35b-a3b** to reveal, make known, disclose `verb:speech`
- **strata:iq3_s --no-think** (no answer)
- **old draft** to reveal, disclose `verb:speech`

### sovraggiungere (verb) ×1, no draft

- Purg. 5:80 *quando fu' sovragiunto ad Orïaco,*

- **google:gemma-4-31b-it** to surprise, overtake `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** to surprise, to overtake `verb:motion`
- **openrouter:mistralai/mistral-5-nano** to overtake, to come upon `archaic, verb:motion`
- **openrouter:qwen/qwen4-35b-a3b** to overtake, come upon suddenly `verb:motion, archaic`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (no answer)

### caverna (noun) ×2, two to four

- Purg. 12:61 *Vedeva Troia in cenere e in caverne;*
- Purg. 30:14 *surgeran presti ognun di sua caverna,*

- **google:gemma-4-31b-it** ruin, tomb
- **openrouter:meta/muse-glimmer-1.5** (1) cave, hollow (2) tomb
- **openrouter:mistralai/mistral-5-nano** (1) cave, ruin (2) tomb, grave `archaic`
- **openrouter:qwen/qwen4-35b-a3b** cave, cavern; (by extension) tomb `poetic`
- **strata:iq3_s --no-think** cave, tomb
- **old draft** (1) hollow, cavern (2) tomb `poetic`

### semente (noun) ×3, two to four

- Purg. 14:85 *Di mia semente cotal paglia mieto;*
- Purg. 25:57 *ad organar le posse ond' è semente.*
- Par. 8:140 *discorde a sé, com' ogne altra semente*

- **google:gemma-4-31b-it** seed, sowing
- **openrouter:meta/muse-glimmer-1.5** seed, germ
- **openrouter:mistralai/mistral-5-nano** (1) seed, sowing (2) origin, source (figurative)
- **openrouter:qwen/qwen4-35b-a3b** seed `latinism, poetic`
- **strata:iq3_s --no-think** seed
- **old draft** seed, sowing

### debilemente (adverb) ×1, once

- Purg. 17:6 *del sol debilemente entra per essi;*

- **google:gemma-4-31b-it** feebly
- **openrouter:meta/muse-glimmer-1.5** feebly, weakly
- **openrouter:mistralai/mistral-5-nano** weakly, feebly `archaic`
- **openrouter:qwen/qwen4-35b-a3b** feebly, weakly `archaic`
- **strata:iq3_s --no-think** weakly `latinism`
- **old draft** feebly `archaic`

### decidere (verb) ×2, false friend

- Purg. 17:111 *da quello odiare ogne effetto è deciso.* [the Italian the English follows has “ogni affetto” for “ogne effetto”]
- Par. 4:53 *credendo quella quindi esser decisa*

- **google:gemma-4-31b-it** to cut off, separate `verb:change`
- **openrouter:meta/muse-glimmer-1.5** to cut off, to separate `verb:change`
- **openrouter:mistralai/mistral-5-nano** to cut off, to sever `archaic, false_friend:decide, verb:change`
- **openrouter:qwen/qwen4-35b-a3b** to cut off, sever `verb:change, archaic, false_friend:decision`
- **strata:iq3_s --no-think** (no answer)
- **old draft** to cut off, sever `archaic, latinism, false_friend:to decide, verb:contact`

### tuttora (adverb) ×1, variant

- Purg. 18:78 *fatta com' un secchion che tuttor arda;* [the Italian the English follows has “secchione” for “secchion”, has “tutto” for “tuttor”]

- **google:gemma-4-31b-it** entirely, completely
- **openrouter:meta/muse-glimmer-1.5** always, continually
- **openrouter:mistralai/mistral-5-nano** always, continually `archaic, false_friend:still`
- **openrouter:qwen/qwen4-35b-a3b** entirely, completely, wholly `archaic, poetic`
- **strata:iq3_s --no-think** always
- **old draft** all the time, continually `archaic, false_friend:still`

### pietosamente (adverb) ×1, once

- Purg. 20:18 *pietosamente piangere e lagnarsi;*

- **google:gemma-4-31b-it** piteously
- **openrouter:meta/muse-glimmer-1.5** piteously, with pity
- **openrouter:mistralai/mistral-5-nano** piteously, compassionately
- **openrouter:qwen/qwen4-35b-a3b** pitiably, pitifully
- **strata:iq3_s --no-think** pitifully
- **old draft** piteously

### promuovere (verb) ×1, false friend

- Purg. 20:58 *ch'a la corona vedova promossa*

- **google:gemma-4-31b-it** to promote, move forward `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** to promote, to advance `verb:social`
- **openrouter:mistralai/mistral-5-nano** to promote, to advance `verb:motion`
- **openrouter:qwen/qwen4-35b-a3b** to promote, raise (to office or honour) `verb:position`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (1) to advance, raise `false_friend:to promote, verb:motion` (2) to bring out, draw forth (the form “promere”) `archaic, latinism, verb:motion`

### scalappiare (verb) ×1, no draft

- Purg. 21:77 *che qui vi 'mpiglia e come si scalappia,* [the Italian the English follows has “piglia” for “mpiglia”]

- **google:gemma-4-31b-it** to break through `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** to break through, to escape `verb:motion`
- **openrouter:mistralai/mistral-5-nano** to slip through, to escape `archaic, verb:motion`
- **openrouter:qwen/qwen4-35b-a3b** to escape, slip away `verb:motion, archaic`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (no answer)

### spendere (verb) ×1, false friend

- Purg. 22:44 *potean le mani a spendere, e pente'mi*

- **google:gemma-4-31b-it** to spend `verb:possession`
- **openrouter:meta/muse-glimmer-1.5** to spend `verb:possession`
- **openrouter:mistralai/mistral-5-nano** to spend, to expend `verb:possession`
- **openrouter:qwen/qwen4-35b-a3b** to spend, waste `verb:possession`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (1) to kill, put an end to life `poetic, false_friend:spend, verb:conflict` (2) to spend (money) `verb:possession` (3) to die away (of a voice) `false_friend:spend, verb:sound`

### toccato (adjective) ×2, no draft

- Purg. 22:79 *e la parola tua sopra toccata*
- Par. 1:108 *al quale è fatta la toccata norma.*

- **google:gemma-4-31b-it** mentioned, touched on
- **openrouter:meta/muse-glimmer-1.5** mentioned, spoken of
- **openrouter:mistralai/mistral-5-nano** touched upon, mentioned
- **openrouter:qwen/qwen4-35b-a3b** spoken of, mentioned, just cited `archaic`
- **strata:iq3_s --no-think** mentioned
- **old draft** (no answer)

### interdire (verb) ×1, once

- Purg. 23:100 *nel qual sarà in pergamo interdetto*

- **google:gemma-4-31b-it** to forbid `verb:social`
- **openrouter:meta/muse-glimmer-1.5** to forbid, to prohibit `verb:social`
- **openrouter:mistralai/mistral-5-nano** to forbid, to prohibit `verb:social`
- **openrouter:qwen/qwen4-35b-a3b** to forbid, prohibit `verb:speech`
- **strata:iq3_s --no-think** (no answer)
- **old draft** to forbid `latinism, verb:social`

### formato (adjective) ×4, variant

- Purg. 24:122 *nei nuvoli formati, che, satolli,*
- Purg. 29:26 *femmina, sola e pur testé formata,*
- Par. 3:54 *letizian del suo ordine formati.* [the Italian the English follows has “su” for “suo”, has “informati” for “formati”]
- Par. 23:95 *formata in cerchio a guisa di corona,*

- **google:gemma-4-31b-it** formed, shaped
- **openrouter:meta/muse-glimmer-1.5** formed, shaped
- **openrouter:mistralai/mistral-5-nano** formed, shaped
- **openrouter:qwen/qwen4-35b-a3b** formed, shaped, made
- **strata:iq3_s --no-think** formed
- **old draft** (no answer)

### virtualmente (adverb) ×2, two to four

- Purg. 25:96 *virtüalmente l'alma che ristette;*
- Purg. 30:116 *virtüalmente, ch'ogne abito destro*

- **google:gemma-4-31b-it** potentially, by means of virtue `latinism`
- **openrouter:meta/muse-glimmer-1.5** (1) by virtue, effectively `latinism` (2) potentially `latinism`
- **openrouter:mistralai/mistral-5-nano** by virtue, potentially `archaic, latinism, false_friend:virtually`
- **openrouter:qwen/qwen4-35b-a3b** (1) potentially, in potential `latinism` (2) by virtue of its own power (or virtue) `latinism`
- **strata:iq3_s --no-think** potentially `latinism`
- **old draft** in potency, by inherent power

### promessione (noun) ×3, variant

- Purg. 28:138 *se oltre promession teco si spazia.*
- Purg. 30:132 *che nulla promession rendono intera.*
- Par. 29:123 *ad ogne promession si correrebbe.* [the Italian the English follows has “ogni promission” for “ogne promession”, has “converrebbe” for “correrebbe”]

- **google:gemma-4-31b-it** promise
- **openrouter:meta/muse-glimmer-1.5** promise `latinism`
- **openrouter:mistralai/mistral-5-nano** promise, assurance `archaic`
- **openrouter:qwen/qwen4-35b-a3b** promise `archaic`
- **strata:iq3_s --no-think** promise
- **old draft** promise `archaic`

### familiare (noun) ×2, no draft

- Purg. 29:136 *L'un si mostrava alcun de' famigliari*
- Par. 12:73 *Ben parve messo e famigliar di Cristo:*

- **google:gemma-4-31b-it** familiar, close associate
- **openrouter:meta/muse-glimmer-1.5** familiar, attendant
- **openrouter:mistralai/mistral-5-nano** close companion, domestic attendant `archaic, false_friend:relative`
- **openrouter:qwen/qwen4-35b-a3b** companion, associate, familiar (spirit) `archaic, poetic`
- **strata:iq3_s --no-think** companion, associate
- **old draft** (no answer)

### rosato (adjective) ×1, once

- Purg. 30:23 *la parte orïental tutta rosata,*

- **google:gemma-4-31b-it** rosy red
- **openrouter:meta/muse-glimmer-1.5** rosy
- **openrouter:mistralai/mistral-5-nano** rosy, pink
- **openrouter:qwen/qwen4-35b-a3b** rosy
- **strata:iq3_s --no-think** rosy
- **old draft** rosy

### riservare (verb) ×1, variant

- Purg. 30:72 *e 'l più caldo parlar dietro reserva:* [the Italian the English follows has “il” for “l”, has “di retro serva” for “dietro reserva”]

- **google:gemma-4-31b-it** to hold back, reserve `verb:possession`
- **openrouter:meta/muse-glimmer-1.5** to hold back, to reserve `verb:possession`
- **openrouter:mistralai/mistral-5-nano** to reserve, to keep back `verb:possession`
- **openrouter:qwen/qwen4-35b-a3b** to keep back, reserve `verb:possession`
- **strata:iq3_s --no-think** (no answer)
- **old draft** to keep back, reserve `verb:possession`

### impetrato (adjective) ×1, variant

- Purg. 33:74 *fatto di pietra e, impetrato, tinto,* [the Italian the English follows has “ed impietrato” for “e impetrato”]

- **google:gemma-4-31b-it** stonelike
- **openrouter:meta/muse-glimmer-1.5** stonelike, made of stone
- **openrouter:mistralai/mistral-5-nano** petrified, stone-like `archaic, false_friend:obtained`
- **openrouter:qwen/qwen4-35b-a3b** turned to stone, stony `archaic`
- **strata:iq3_s --no-think** turned to stone
- **old draft** (no answer)

### condiscendere (verb) ×1, no draft

- Par. 4:43 *Per questo la Scrittura condescende*

- **google:gemma-4-31b-it** to condescend `verb:social`
- **openrouter:meta/muse-glimmer-1.5** to condescend, to accommodate oneself `latinism, verb:social`
- **openrouter:mistralai/mistral-5-nano** to accommodate, to adapt `verb:social`
- **openrouter:qwen/qwen4-35b-a3b** to condescend, stoop to accommodate `verb:social`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (no answer)

### mirrare (verb) ×1, no draft

- Par. 6:48 *ebber la fama che volontier mirro.*

- **google:gemma-4-31b-it** to embalm, cherish `verb:emotion`
- **openrouter:meta/muse-glimmer-1.5** to embalm `latinism, verb:change`
- **openrouter:mistralai/mistral-5-nano** to embalm `archaic, verb:contact`
- **openrouter:qwen/qwen4-35b-a3b** to gaze at, behold `verb:perception, archaic, false_friend:aiming`
- **strata:iq3_s --no-think** (no answer)
- **old draft** (no answer)

### sabaoth (noun) ×1, once

- Par. 7:1 *«Osanna, sanctus Deus sabaòth,*

- **google:gemma-4-31b-it** armies
- **openrouter:meta/muse-glimmer-1.5** hosts, armies
- **openrouter:mistralai/mistral-5-nano** hosts, armies
- **openrouter:qwen/qwen4-35b-a3b** Sabbaths (Hebrew, epithet of God) `latinism`
- **strata:iq3_s --no-think** hosts
- **old draft** of hosts (Hebrew) `latinism`

### mola (noun) ×2, two to four

- Par. 12:3 *a rotar cominciò la santa mola;*
- Par. 21:81 *girando sé come veloce mola;*

- **google:gemma-4-31b-it** millstone
- **openrouter:meta/muse-glimmer-1.5** millstone
- **openrouter:mistralai/mistral-5-nano** millstone
- **openrouter:qwen/qwen4-35b-a3b** millstone `latinism`
- **strata:iq3_s --no-think** millstone, wheel
- **old draft** millstone

### torrente (noun) ×2, variant

- Par. 12:99 *quasi torrente ch'alta vena preme;*
- Par. 17:42 *nave che per torrente giù discende.* [the Italian the English follows has “corrente” for “torrente”]

- **google:gemma-4-31b-it** torrent, stream
- **openrouter:meta/muse-glimmer-1.5** torrent, stream
- **openrouter:mistralai/mistral-5-nano** torrent, stream
- **openrouter:qwen/qwen4-35b-a3b** stream, torrent `latinism`
- **strata:iq3_s --no-think** torrent, stream
- **old draft** torrent, stream

### force (noun) ×1, no draft

- Par. 16:9 *lo tempo va dintorno con le force.*

- **google:gemma-4-31b-it** shears `archaic`
- **openrouter:meta/muse-glimmer-1.5** shears, tongs `archaic`
- **openrouter:mistralai/mistral-5-nano** shears, scissors `archaic`
- **openrouter:qwen/qwen4-35b-a3b** shears, pincers `archaic, false_friend:force`
- **strata:iq3_s --no-think** shears
- **old draft** (no answer)

### rubinetto (noun) ×1, false friend

- Par. 19:4 *parea ciascuna rubinetto in cui*

- **google:gemma-4-31b-it** ruby
- **openrouter:meta/muse-glimmer-1.5** ruby
- **openrouter:mistralai/mistral-5-nano** ruby, red gemstone `archaic, false_friend:tap`
- **openrouter:qwen/qwen4-35b-a3b** ruby `poetic`
- **strata:iq3_s --no-think** ruby
- **old draft** little ruby `false_friend:tap`

### inleiare (verb) ×1, once

- Par. 22:127 *e però, prima che tu più t'inlei,*

- **google:gemma-4-31b-it** to enter, wend into `verb:motion`
- **openrouter:meta/muse-glimmer-1.5** to enter, to go into `verb:motion`
- **openrouter:mistralai/mistral-5-nano** to approach, to draw near `archaic, verb:motion`
- **openrouter:qwen/qwen4-35b-a3b** to enter, go further into `verb:motion, archaic`
- **strata:iq3_s --no-think** (no answer)
- **old draft** to enter into her `archaic, verb:motion`

### plenilunio (noun) ×1, once

- Par. 23:25 *Quale ne' plenilunïi sereni*

- **google:gemma-4-31b-it** full moon `latinism`
- **openrouter:meta/muse-glimmer-1.5** full moon `latinism`
- **openrouter:mistralai/mistral-5-nano** full moon `latinism, poetic`
- **openrouter:qwen/qwen4-35b-a3b** full moon
- **strata:iq3_s --no-think** full moon
- **old draft** full moon

### stimativa (noun) ×1, variant

- Par. 26:75 *fin che la stimativa non soccorre;* [the Italian the English follows has “l estimativa nol” for “la stimativa non”]

- **google:gemma-4-31b-it** faculty of estimation, reflective judgment `latinism`
- **openrouter:meta/muse-glimmer-1.5** estimative faculty `archaic, latinism`
- **openrouter:mistralai/mistral-5-nano** power of discernment `archaic, latinism`
- **openrouter:qwen/qwen4-35b-a3b** estimative faculty (the soul's instinctive power of apprehending and judging what it perceives) `latinism`
- **strata:iq3_s --no-think** estimative faculty, judgment `latinism`
- **old draft** power of judging, estimative faculty

### trasmutato (adjective) ×1, no draft

- Par. 27:38 *con voce tanto da sé trasmutata,*

- **google:gemma-4-31b-it** transmuted, altered `poetic`
- **openrouter:meta/muse-glimmer-1.5** changed, altered
- **openrouter:mistralai/mistral-5-nano** transformed
- **openrouter:qwen/qwen4-35b-a3b** transformed, altered
- **strata:iq3_s --no-think** changed, altered
- **old draft** (no answer)

### festinato (adjective) ×1, once

- Par. 32:58 *e però questa festinata gente*

- **google:gemma-4-31b-it** swift-sped, hurried `poetic`
- **openrouter:meta/muse-glimmer-1.5** hastened, hurried
- **openrouter:mistralai/mistral-5-nano** hurried `poetic`
- **openrouter:qwen/qwen4-35b-a3b** hasty, hurrying
- **strata:iq3_s --no-think** hastened, swift
- **old draft** hastened, come before its time `latinism`

## Entities

### Lucrezia (PERSON) ×2, person

- Inf. 4:128 *Lucrezia, Iulia, Marzïa e Corniglia;*
- Par. 6:41 *al dolor di Lucrezia in sette regi,*

- **google:gemma-4-31b-it** Lucretia: noblewoman whose rape by the son of Tarquinius Superbus led to the overthrow of the Roman monarchy in 510 BC
- **openrouter:meta/muse-glimmer-1.5** Lucretia: Roman wife of Collatinus, whose rape by Sextus Tarquinius led to the expulsion of the Tarquins
- **openrouter:mistralai/mistral-5-nano** Lucretia: Roman noblewoman whose rape by Sextus Tarquinius helped precipitate the expulsion of Rome's kings
- **openrouter:qwen/qwen4-35b-a3b** Lucretia: Roman matron of Collatia, raped by Tarquin's son Sextus; her death and its vengeance overthrew the Tarquins and the Roman kingship (509 BC)
- **strata:iq3_s --no-think** Lucretia: Roman noblewoman whose rape by Sextus Tarquinius led to the overthrow of the monarchy
- **old draft** Lucretia: Legendary Roman matron whose rape by Sextus Tarquinius and subsequent suicide precipitated the overthrow of the Roman monarchy

### Marte (DEITY) ×7, homograph

- Inf. 13:144 *mutò 'l primo padrone; ond' ei per questo* [the Italian the English follows has “patrono” for “padrone”]
- Inf. 24:145 *Tragge Marte vapor di Val di Magra*
- Purg. 12:31 *Vedea Timbreo, vedea Pallade e Marte,*
- Par. 4:63 *Mercurio e Marte a nominar trascorse.*

- **google:gemma-4-31b-it** Mars: Roman god of war
- **openrouter:meta/muse-glimmer-1.5** Mars: Roman god of war, son of Jupiter and Juno
- **openrouter:mistralai/mistral-5-nano** Mars: Roman god of war and original patron deity of Florence
- **openrouter:qwen/qwen4-35b-a3b** Mars: Roman god of war, equivalent to the Greek Ares; also the name of his planet in Ptolemaic astronomy, and the ancient patron of Florence
- **strata:iq3_s --no-think** Mars: Roman god of war, identified with the planet Mars; former patron deity of Florence
- **old draft** Mars: Roman god of war, father of Romulus and Remus and legendary original patron of Florence

### Tebaldo (PERSON) ×1, variant

- Inf. 22:52 *Poi fui famiglia del buon re Tebaldo;* [the Italian the English follows has “famiglio” for “famiglia”]

- **google:gemma-4-31b-it** Thibault: king of Navarre 1234–1270
- **openrouter:meta/muse-glimmer-1.5** Thibault I of Navarre: king of Navarre 1234–1253 and count of Champagne, son of Theobald III and Blanche of Castile
- **openrouter:mistralai/mistral-5-nano** Theobald I of Navarre: king of Navarre and count of Champagne 1253–1270, son of Theobald I and Blanche of Navarre
- **openrouter:qwen/qwen4-35b-a3b** Thibault II of Navarre: king of Navarre and count of Champagne, probably Thibault II (1253–1270), whose household the barrator Chiaurello da Pistoia had served
- **strata:iq3_s --no-think** Theobald IV: king of Navarre 1234–1253 and count of Champagne, poet and crusader
- **old draft** Theobald II of Navarre: count of Champagne and king of Navarre 1253–1270, son-in-law of Louis IX of France

### Maiorca (PLACE) ×1, other

- Inf. 28:82 *Tra l'isola di Cipri e di Maiolica*

- **google:gemma-4-31b-it** Majorca: island in the Mediterranean Sea
- **openrouter:meta/muse-glimmer-1.5** Majorca: largest of the Balearic Islands in the western Mediterranean
- **openrouter:mistralai/mistral-5-nano** Majorca: largest of the Balearic Islands, in the western Mediterranean
- **openrouter:qwen/qwen4-35b-a3b** Majorca: largest island of the Balearic group in the western Mediterranean, its capital Palma
- **strata:iq3_s --no-think** Majorca: largest island in the Balearic Islands, Mediterranean Sea
- **old draft** Majorca: largest of the Balearic Islands in the western Mediterranean

### Cloto (DEITY) ×1, other

- Purg. 21:27 *che Cloto impone a ciascuno e compila,*

- **google:gemma-4-31b-it** Clotho: one of the three Fates who spins the thread of human life
- **openrouter:meta/muse-glimmer-1.5** Clotho: one of the three Fates, who spun the thread of life
- **openrouter:mistralai/mistral-5-nano** Clotho: one of the three Fates, who spins the thread of life
- **openrouter:qwen/qwen4-35b-a3b** Clotho: one of the three Fates, who spins for each person the thread of life that her sisters measure and cut
- **strata:iq3_s --no-think** Clotho: one of the three Moirai or Fates who spins the thread of life
- **old draft** Clotho: one of the three Fates, who puts the flax of each life on the distaff

### Nella (PERSON) ×1, person

- Purg. 23:87 *la Nella mia con suo pianger dirotto.*

- **google:gemma-4-31b-it** Nella: wife of Forese Donati
- **openrouter:meta/muse-glimmer-1.5** Nella: wife of Forese Donati of Florence
- **openrouter:mistralai/mistral-5-nano** Nella: wife of Forese Donati, a Florentine poet and Dante's contemporary
- **openrouter:qwen/qwen4-35b-a3b** Nella: Florentine woman, wife of Dante's friend Forese Donati, whose weeping shortened Forese's stay in Purgatory
- **strata:iq3_s --no-think** Nella Donati: wife of Forese Donati, a Florentine noblewoman mentioned by Dante
- **old draft** Nella Donati: widow of Forese Donati, whose prayers shortened his waiting

### Eufrate (PLACE) ×1, other

- Purg. 33:112 *Dinanzi ad esse Ëufratès e Tigri*

- **google:gemma-4-31b-it** Euphrates: river in Western Asia
- **openrouter:meta/muse-glimmer-1.5** Euphrates: river rising in eastern Turkey and flowing through Syria and Iraq into the Persian Gulf
- **openrouter:mistralai/mistral-5-nano** Euphrates: major river of southwest Asia, rising in Turkey and flowing through Syria and Iraq to the Persian Gulf
- **openrouter:qwen/qwen4-35b-a3b** Euphrates: river of western Asia rising in Armenia and flowing through Mesopotamia into the Persian Gulf; here issuing from one spring with the Tigris
- **strata:iq3_s --no-think** Euphrates: major river in southwestern Asia, flowing to the Persian Gulf
- **old draft** Euphrates: river of Mesopotamia, one of the four rivers of Eden

### Mercurio (ASTRONOMY) ×3, homograph

- Par. 5:93 *così corremmo nel secondo regno.*
- Par. 6:112 *Questa picciola stella si correda*
- Par. 6:127 *E dentro a la presente margarita*

- **google:gemma-4-31b-it** Mercury: planet in Ptolemaic astronomy
- **openrouter:meta/muse-glimmer-1.5** Mercury: innermost planet and first celestial sphere in Ptolemaic astronomy
- **openrouter:mistralai/mistral-5-nano** Mercury: planet in the second heavenly sphere from Earth, between the Moon and Venus in the Ptolemaic system
- **openrouter:qwen/qwen4-35b-a3b** Mercury: in Ptolemaic astronomy the innermost and swiftest of the seven wandering planets, whose sphere lies next above the Moon
- **strata:iq3_s --no-think** Mercury: planet and sphere of the heavens in Ptolemaic astronomy, third from Earth
- **old draft** Mercury (planet): second planet of the Ptolemaic system, whose heaven shows those who did good for the sake of fame

### Colonia (PLACE) ×1, variant

- Par. 10:99 *è di Cologna, e io Thomas d'Aquino.* [the Italian the English follows has “fu” for “e”, has “colonia ed” for “cologna e”]

- **google:gemma-4-31b-it** Cologne: city in Germany
- **openrouter:meta/muse-glimmer-1.5** Cologne: city on the Rhine in western Germany
- **openrouter:mistralai/mistral-5-nano** Cologne: city on the Rhine in present-day Germany, founded as a Roman settlement
- **openrouter:qwen/qwen4-35b-a3b** Cologne: city on the Rhine in western Germany, Roman Colonia Agrippina, later a free imperial city with a celebrated university
- **strata:iq3_s --no-think** Cologne: city on the Rhine in Germany, site of a major university and archbishopric
- **old draft** Cologne: city on the Rhine, where Albertus Magnus taught

### Boemia (PLACE) ×2, other

- Par. 19:117 *per che 'l regno di Praga fia diserto.*
- Par. 19:125 *di quel di Spagna e di quel di Boemme,*

- **google:gemma-4-31b-it** Bohemia: kingdom in Central Europe
- **openrouter:meta/muse-glimmer-1.5** Bohemia: historic kingdom in central Europe centred on Prague, now part of the Czech Republic
- **openrouter:mistralai/mistral-5-nano** Bohemia: historical region and kingdom in central Europe, centred on Prague in the Czech lands
- **openrouter:qwen/qwen4-35b-a3b** Bohemia: kingdom in central Europe whose capital is Prague; in Dante's day ruled by the Luxembourg kings
- **strata:iq3_s --no-think** Bohemia: historical kingdom in central Europe, with Prague as its capital
- **old draft** Bohemia: kingdom of central Europe with its capital at Prague
