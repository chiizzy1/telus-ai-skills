# Entity Linking — Worked Examples

All examples from the WKA Entity Linking Verification Guidelines V1.9 (pages 3–35), plus worked Online-model tasks. Use them as precedent for **how** to decide, never as a replacement for checking the live Wikidata item yourself.

Notation: "-" in the Correct column = keep the provided QID. "—" in Reasoning = the PDF leaves the cell empty. "[truncated in source]" = the PDF's own text stops there. QIDs that wrap in the PDF were checked against their hyperlinks.

## Index: find the closest precedent by situation

| Situation | Answer pattern | Precedents (locale #row) |
|---|---|---|
| Provided QID is the right item | Yes, correct | France fr_FR#1, Toyota Yaris it_IT#1, 유튜브 ko_KR#1, Morten Breum da_DK#1, Pluto id_ID#4, iPad th_TH#2 |
| Native-language / inflected / honorific form of a known entity | link the normal item | Griechenland de_DE#3, Alberta Einsteina pl_PL#3 (genitive), pääsiäisenä fi_FI#4 (essive), börekler tr_TR#1 (plural), गाँधीजी hi_IN#1 (honorific), Moro Fabrizio it_IT#3 (surname first) |
| NA given, item exists | No, incorrect + QID | melatonina es_ES#3, 라가사 ko_KR#4, galaxy a53 5g nb_NO#3, artvin tr_TR#4, Chelsea id_ID#1, Piala Dunia FIFA ms_MY#4 |
| NA given, nothing exists, no acceptable fallback | Yes, correct (keep NA) | Valentinstag Kuchen de_DE#1, Die Bigband de_DE#2, 대한방사선사협회 ko_KR#2, chat paraguay da_DK#2, BambooM! pl_PL#2 |
| Wrong QID given, nothing exists | No, incorrect + **Q0** | actusduweb.com fr_FR#4, 2021年…cagr… ja_JP#4, 금화 ko_KR#3 |
| Wrong same-name item; context picks another | No, incorrect + right QID | AirTag ja_JP#3 (company → Apple tracker), sif da_DK#4, Szwajcaria pl_PL#4 (a church → the country), الخليج العربي ar_SA#1. **Disputed:** Pyhän Marian kirkko fi_FI#3 (see note under fi_FI) |
| Over-specific item without context | No → general item | gitans fr_FR#3 (regional subgroup → Romani people Q8060) |
| Context makes a specific item right | link the specific item | 打糕 zh_XC#3 (Korean tteok Q703413 in a Korean-food passage), Una familia normal es_ES#2. Not 五花肉 zh_XC#4: its reasoning says samgyeopsal but its QID Q1365868 is generic "pork belly" (checked Dec 2026) |
| No exact item; a parent of the same thing exists | No, incorrect + fallback | huevo mollet → boiled egg es_ES#4, folkeskolens 9. klasse afgangseksamen → Folkeskolens afgangseksamen da_DK#3, list of iOS devices → list of iPhone models (p.5) |
| Fallback is a series/umbrella of many things | reject it | Toyota bZ series, iPhone series, Apple hardware (p.5); ".com" for a website fr_FR#4; similar-named different org ko_KR#2 |
| Adjective + entity | whole phrase if it exists, else main noun | Steamed Broccoli → Broccoli (p.5–6), Fried Egg has its own item (p.6), Bem Casado Tradicional → Bem Casado pt_BR#4 |
| Page title / subheading containing one entity | main object | "Pronunciations 05 - The Letter K" → K Q9922 (p.6) |
| Headline / article title / ranking string | invalid: NA stays correct, wrong QID → Q0 | 【2021年最新】… ja_JP#1, Raksha Bandhan Kyu Manaya Jata hai in Hindi hi_IN#4, 2021年…cagr… ja_JP#4 |
| Private / unidentified person | no person item: NA correct / Q0; never the given-name item | Lucy (p.6), filippa sv_SE#4, merve ünal tr_TR#2, Ahmad ms_MY#3 |
| Passage is about the name itself | given-name item | Lena Q654581 (p.6) |
| Fictional character | its item if it exists, else Q0 | Ipin ms_MY#2 (exists), 금화 ko_KR#3 (not) |
| Abbreviation | the full entity | sif → Silkeborg IF da_DK#4, eu sv_SE#1, NHS id_ID#2, JVG fi_FI#2 |
| Model year / variant string | the model item via aliases | 2026 bz4x → Q106481505 (p.5) |
| No native-language item | link the English item | pipoca de microondas → Q6840504, ação rescisória → Q6917814 (p.7) |
| Product / version / software | the specific model or version item | Android 9 he_IL#3, Lighthouse he_IL#2, Microsoft Teams pt_BR#1, galaxy a53 5g nb_NO#3 |
| Event / named storm | the event item | 라가사 ko_KR#4, พายุปาบึก th_TH#4, Piala Dunia FIFA ms_MY#4 |
| Common-noun-like mention (nutrient, food, language, holiday) | still linked if an item exists | choline sv_SE#3, 葡萄 zh_XC#2, carbonato de cálcio pt_BR#2, हिंदी hi_IN#2, pääsiäisenä fi_FI#4 |
| Passage partly in another language | still rated | Morten Breum (English in da_DK), eu (Danish in sv_SE), JVG (English in fi_FI) |

## Prose examples (pages 3–7)

| Mention | Provided | Correct | Lesson |
|---|---|---|---|
| U.S. President | — | Q11696 President of the United States | Any Wikidata alias is acceptable. (The PDF promises an alias image here, but none is printed.) |
| Joe Biden (screenshot p.2) | — | Q6279 | How to read an item page: label = "Entity's name", QID in brackets, "also known as" = aliases (President Biden, JRB, POTUS 46, …) |
| Serengeti (LOCATION) | NA | Q4991540 via Wikipedia → Tools → Wikidata item | Search Google/Wikipedia, confirm the description matches the passage, then follow "Wikidata item" |
| Serengeti-Maasai Steppe (LOCATION) | NA | low confidence | Not on the Serengeti page or its disambiguation list → do not force it; leave a comment |
| 2026 bz4x | — | Q106481505 (bZ4X / Toyota bZ4X / Subaru Solterra) | Aliases cover it. Toyota bZ series Q106551740 is too broad |
| list of iOS devices | — | Q307366 list of iPhone models | Closest item when no alias exists. Apple hardware Q99936036 and iPhone series Q2766 are too broad |
| Steamed Broccoli | NA | Q47722 Broccoli | Phrase item missing → main object |
| Fried Egg | — | Q274151 | Phrase item exists → use it |
| Pronunciations 05 - The Letter K | NA | Q9922 K/k | Title → main object |
| Lucy ("Hi! I'm Lucy, your AI tutor") | — | Q0 / missing | Given-name item Q13365715 is wrong |
| Lena ("The name 'Lena' carries a soft, melodic rhythm…") | — | Q654581 given name | Passage is about the name → given-name item is right |
| pipoca de microondas | NA | Q6840504 microwave popcorn | No pt item → English item |
| ação rescisória | NA | Q6917814 motion to set aside judgment | Jurisdiction-specific term mapped to the English item; confirm with sitelinks and "In more languages" |
| "No label defined" item (screenshot p.8) | — | e.g. Q205830 | Valid; identify it through "In more languages" and the Wikipedia sitelinks at the bottom (bg/de/pt here) |

## Worked Online-model task (English, Request ID 729337977)

Passage: a stitched page: "Cost of sildenafil at cvs pharmacy — non prescription", PGD legislation, "Primaquine is usually taken in combination with chloroquine…", DMARDs, "erectile dysfunction service… sildenafil 25mg, sildenafil 50mg…".

| Mention | Provided | Answer | Why |
|---|---|---|---|
| sildenafil (×5) | Q191521 | Yes, correct | Label match, enwiki "Sildenafil" → Q191521 |
| cvs (×2) | Q2078880 | Yes, correct | "cvs pharmacy" in the passage; "CVS" is an alias of CVS Pharmacy. Not CVS Health Q624375, not disambiguation Q298494 |
| Primaquine (×2) | Q419834 | Yes, correct | Label "(RS)-primaquine", alias "primaquine", enwiki "Primaquine" → Q419834. Primaquine phosphate Q27279400 is the salt, not the drug name used |
| chloroquine | Q422438 | Yes, correct | Label match, enwiki "Chloroquine" → Q422438 |

Feedback given: the passage is spliced from unrelated texts and one sentence is garbled ("Primaquine has few cost of sildenafil at cvs pharmacy effects…"); "sildenafil mg" is missing a dose; rows are repeated.

---

# Locale example tables (pages 8–35)

Section headings in the PDF are "Locale-Specific Examples (xx_XX)". Each table starts on the page where its heading sits; rows continue onto following pages until the next heading. Twenty locales, four rows each = **80 rows**.

Columns below: # | page | passage gist (English) | Named Entity (as printed → English meaning) | provided QID | answer | correct QID | reasoning (verbatim; "—" = reasoning cell empty in PDF).

### de_DE (heading p.8; rows p.8–9)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 8 | Cake website category list: "...Biskuitkuchen Käsekuchen Schnelle Kuchen Vegane Kuchen Einfache Kuchen Glutenfreie Kuchen Kuchen Low Carb…" (sponge cake, cheesecake, quick cakes, vegan cakes…) | **Valentinstag Kuchen** → "Valentine's Day cake" | NA | Yes, correct | - | There is no wikidata entry for entity called "Valentinstag Kuchen". Thus, the provided QID is correct. |
| 2 | 8 | School website breadcrumb: "Die Bigband Bigband... Bigband... Startseite » Schulleben » AGs » Die Bigband Die Bigband..." (Home » School life » clubs » The Big Band) | **Die Bigband** → "The Big Band" (a school club) | NA | Yes, correct | - | There is no wikidata entry for entity called "Die Bigband". Thus, the provided QID is correct. |
| 3 | 9 | "Wichtigstes Herkunftsland war **Griechenland** mit einem Anteil von 28 Prozent an den Spargelimporten," (Most important country of origin was Greece, with 28% of asparagus imports) | **Griechenland** → Greece | NA | No, incorrect | Q41 | Griechenland, or Greece, is a valid named entity so it should be linked with Q41. |
| 4 | 9 | "Spargelimporten, dicht gefolgt von **Spanien** mit 27 Prozent." (…asparagus imports, closely followed by Spain with 27%) | **Spanien** → Spain | NA | No, incorrect | Q29 | Spanien, or Spain, is a valid named entity so it should be linked with Q29. |

### es_ES (heading p.9; rows p.9)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 9 | "...Cuántos dólares puedo llevar a **Estados Unidos** sin declarar..." (How many dollars can I take to the US without declaring) | **Estados Unidos** → United States | Q30 | Yes, correct | - | Estados Unidos, or the United States, is a valid named entity. It should be linked with Q30. |
| 2 | 9 | "**Una familia normal**: cuántos capítulos tiene y de qué tratan La serie está basada en el libro homónimo de Mattias Edvardsson..." (how many episodes, what they're about; series based on Mattias Edvardsson's book of the same name) | **Una familia normal** → *A Nearly Normal Family* (Netflix series) | Q116297443 | Yes, correct | - | The passage explains that Una familia normal, or *A Nearly Normal Family*, is a Swedish Netflix series based on the book by Mattias Edvardsson. Q116297443 best matches the descripted **[truncated in source]** |
| 3 | 9 | "Además de regular el sueño, la **melatonina** también tiene otras funciones importantes en el cuerpo..." (besides regulating sleep, melatonin has other functions) | **melatonina** → melatonin | NA | No, incorrect | Q180912 | Melatonina, or melatonin, is a valid named entity and is registered in Wikidata with Q180912. Thus, the provided QID is incorrect. |
| 4 | 9 | "Tanto si has preparado un **huevo mollet** de 5 minutos como un huevo duro o incluso huevos de minutos intermedios (7,9), puedes utilizarlos aún calientes dejándolos…" (whether you made a 5-minute soft-boiled egg or a hard-boiled egg…) | **huevo mollet** → soft-boiled egg | NA | No, incorrect | Q1062531 | Huevo mollet, or soft-boiled egg, is a valid named entity, but does not have an exact matching item on Wikidata. "Boiled egg" is the closest matching item so Q1062531 should be linked instead. |

### fr_FR (heading p.9; rows p.10)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 10 | "Les variétés d'olives (au sens agronomique du terme) ou cultivars cultivées en **France** ont été estimées autour de 200 dont 105 ou 112…" (olive varieties grown in France ~200) | **France** | Q142 | Yes, correct | - | — |
| 2 | 10 | "Limitations de vitesse en **Norvège** Il existe des portions d'autoroute limitées à 110 km/h." (speed limits in Norway) | **Norvège** → Norway | Q20 | Yes, correct | - | — |
| 3 | 10 | "Comment se passe le deuil chez les gitan? ... Où sont enterrés les **gitans** ?... Quelles sont les traditions gitanes ?" (mourning / burial / traditions of the Gitans/Roma) | **gitans** → Gitans / Romani people | Q1365830 (shown "Q1365 / 830") | No, incorrect | Q8060 | Since the passage does not give a geographical clarification on the gitans, or the Romani people, it is incorrect to link Q1365830 |
| 4 | 10 | "Découvrez l'actualité du jour en France, le monde, la météo, les divertissements, la politique et la santé sur **Actusduweb.com**...." (news site) | **actusduweb.com** (a website; mention is hyperlinked to http://actusduweb.com) | Q159371 (shown "Q1593 / 71") | No, incorrect | **Q0** | The provided QID refers to ".com", which is too broad to be linked to this named entity. "actusduweb.com" does not have a registered item on Wikidata, so the **[truncated in source]** |

### it_IT (heading p.10; rows p.10–11)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 10 | "Quante batterie ha la Yaris ibrida? Dove si trova la batteria della **Toyota Yaris** ibrida? La versione Hybrid della Toyota Yaris è equipaggiata ovviamente da una batteria di servizio per l'avviamento del motore endotermico: questa…" (how many batteries does the Yaris hybrid have) | **Toyota Yaris** | Q6902966 (shown "Q6902 / 966") | Yes, correct | - | — |
| 2 | 10 | "[T]esto Della Canzone LALA – **Myke Towers** Testo e traduzione della canzone Flowers – Miley Cyrus Testo della canzone…" (lyrics site: LALA – Myke Towers; Flowers – Miley Cyrus) | **Myke Towers** (singer) | Q65550251 (shown "Q6555 / 0251") | Yes, correct | - | — |
| 3 | 11 | "Accordi di Voglio stare con te di **Moro Fabrizio** Altri autori, accordi per chitarra e parole - Testo lyrics letras parole canzoni di Moro Fabrizio - Altre informazioni su Moro Fabrizio" (guitar chords for "Voglio stare con te" by Moro Fabrizio) | **Moro Fabrizio** → singer Fabrizio Moro (surname-first) | NA | No, incorrect | Q929235 (shown "Q9292 / 35") | Using the song "Voglio stare con te", we can identify the correct Fabrizio Moro entity. A wikidata item is registered for that artist, so the provided QID "NA" is incorrect. |
| 4 | 11 | "La **sindrome da visione artificiale** (chiamata anche affaticamento visivo digitale) e l'uso prolungato di dispositivi digitali sono le principali…" (computer vision syndrome, also called digital eye strain) | **sindrome da visione artificiale** → computer vision syndrome | NA | No, incorrect | Q1196503 (shown "Q1196 / 503") | "sindrome da visione artificiale", or computer vision syndrome is a valid entity and is registered in Wikidata. Thus, the provided QID "NA" is incorrect. |

### ja_JP (heading p.11; rows p.11–12)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 11 | "【2021年最新】内資系製薬会社 将来性ランキング TOP10-2020年度決算総集編- 企業分析... 製薬企業... 医療機器..." ([Latest 2021] Domestic pharma companies future-potential ranking TOP10 – FY2020 results compilation – company analysis… pharma… medical devices) | **【2021年最新】内資系製薬会社 将来性ランキング top10-2020年…** (the page title fragment; cell clipped) → "[Latest 2021] domestic pharma future-potential ranking top10-2020…" | NA | Yes, correct | - | Invalid entity; similar entity that can identify the provided named entity doesn't exist on Wikidata |
| 2 | 11 | "**二酸化硫黄**（SO2） Skip to main content... Toggle navigation... Main navigation... IVHHNとは... 市民向け情報... 分析手順... 文献... 訳注... English page... 市民向け情報... 各…" (Sulfur dioxide (SO2) – IVHHN volcanic-gas health site navigation) | **二酸化硫黄** → sulfur dioxide | Q5282 | Yes, correct | - | — |
| 3 | 12 | "「**AirTag**はあなたと一緒に移動しています」と表示された場合/トラッキング通知/ストーカー対策 MENU... PageTOP... TOP... Menu... 使い方...「探す」アプリの使い方... Apple AirTag(エアタグ)の使い方...「AirTagはあなたと一…" (When "AirTag Found Moving With You" appears / tracking notification / anti-stalker; how to use Find My; how to use Apple AirTag) | **AirTag** | Q92162634 (shown "Q9216 / 2634") | No, incorrect | Q96371582 (shown "Q9637 / 1582") | Based on the passage context, the correct entity & QID is Apple's AirTag (Q96371582). |
| 4 | 12 | "【2020年最新】内資系製薬会社 将来性ランキング-売上高総集編- 内資系製薬会社の将来性ランキングを売上高前編・後編に分けて解説してきました。... 将来性あ...... 目次... 2021年内資系製薬会社将来性ランキング「売上高」結果... **2021年内資系製薬会社将来性ランキング「CAGR（年平均成長…**" ([Latest 2020] domestic pharma future ranking – sales compilation…; table of contents; 2021 ranking "sales" results; 2021 ranking "CAGR (compound annual growth rate)" results) | **2021年内資系製薬会社将来性ランキング「cagr（年平均成長率）」結果** → "2021 domestic pharma future-potential ranking 'CAGR' results" | Q1422850 (shown "Q1422 / 850") | No, incorrect | **Q0** | Invalid entity; entity or similar entity is not registered in Wikidata. Thus, provided QID is incorrect and should be linked as Q0. |

### ko_KR (heading p.12; rows p.12–13)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 12 | "...지난 28일 **유튜브** 네고왕에서 진행된 발란과의 네고 이벤트에서 시청자들에게 17% 할인을 약속하고 거래를 성사했습니다.... 계약서를 토대로 이벤트가 진행되자 많은 사람들이 관심을 가…" (on the 28th, on YouTube show "Negowang", a 17% discount deal with Balaan…) | **유튜브** → YouTube | Q866 | Yes, correct | - | — |
| 2 | 13 | "올해만 해도 세계한인무역협회, **대한방사선사협회**, GBA 리더스 포럼 등 굵직한 행사가 열리며 지역 MICE 거점으로서 입지를 굳혔다. 특히 한국관광공사의 '지역 MICE 산업 활성화 공모사업'에 2년 연속 선정되며, 안…" (major events this year — World Federation of Korean Traders, Korean Radiological Technologists Association, GBA Leaders Forum — made it a regional MICE hub) | **대한방사선사협회** → Korean Radiological Technologists Association | NA | Yes, correct | - | '대한방사선사협회' is an entity with no registered Wikidata item. The closest candidate could be 'Korean Association for Radiation Protection' (Q12592575), but this is clearly a different entity. Thus, the provided QID is correct. |
| 3 | 13 | "한 가지 흥미로운 것은 장재현 감독은 두 번째 연출작인 '사바하'에서도 여배우인 이재인에게 삭발을 시킨다.... 이재인은 극 중 **금화**와 일명 '그것'이라 불리는 울고 있는 자 1인 2역을 연기했다.... 울고 있는 자를 연기하기 위해 이재인은 삭발뿐만 아니라 눈썹까지 밀어버리는 과감한 시도를 했는데, 털이 빠지는 역할이기 때문" (director Jang Jae-hyun had actress Lee Jae-in shave her head in his 2nd film *Svaha*; she played a dual role, Geum-hwa and "it"/the crying one) | **금화** → Geum-hwa (fictional character in the film *Svaha*) | Q69511015 (shown "Q6951 / 1015") — a female given name | No, incorrect | **Q0** | Based on the passage context, '금화' is a name of a fictional character in the movie '사바하'. The provided QID is a female given name, which does not correctly refer to the named entity in the passage. Thus, it is incorrect and should be linked to Q0, as the fictional character '금화' is not registered in Wikidata. |
| 4 | 13 | "필리핀은 올 여름 태풍 '**라가사**'와 '부알로이'의 악몽이 사그라들기도 전에 태풍 '갈매기'와 '풍웡'이 차례로 덮치면서 인명 피해가 컸…" (Philippines: before the nightmare of typhoons Ragasa and Bualoi subsided, typhoons Kalmaegi and Fung-wong hit) | **라가사** → Typhoon Ragasa | NA | No, incorrect | Q136339469 (shown "Q1363 / 39469") | '라가사', or Typhoon Ragasa, is a valid entity and a registered item on Wikidata. Thus, the provided QID, "NA", is incorrect and should **[truncated in source]** |

### pt_BR (heading p.13; rows p.13–14)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 13 | "Como colocar plano de fundo no **Microsoft Teams** Como colocar plano de fundo no…" (how to set a background in Microsoft Teams) | **Microsoft Teams** | Q28406404 (shown "Q2840 / 6404") | Yes, correct | - | — |
| 2 | 13 | "ENO Tabs O **carbonato de cálcio** não absorvido é eliminado nas fezes igualmente como ocorre com outros sais de…" (ENO Tabs: unabsorbed calcium carbonate is eliminated in feces) | **carbonato de cálcio** → calcium carbonate | Q23767 (shown "Q2376 / 7") | Yes, correct | - | — |
| 3 | 14 | "O uso prolongado de doses acima das recomendadas para este medicamento pode resultar em hipercalcemia e **síndrome leite-álcali**, particularmente em…" (prolonged overdose may cause hypercalcemia and milk-alkali syndrome) | **síndrome leite-álcali** → milk-alkali syndrome | NA | No, incorrect | Q441094 (shown "Q4410 / 94") | Síndrome leite-álcali, or milk-alkali syndrome, is a valid entity and is registered in Wikidata. Provided QID, "NA", is incorrect and should be linked with Q441094. |
| 4 | 14 | "Como fazer o doce **Bem Casado Tradicional** \| Chef Álvaro Rodrigues \| Programa Note e Anote" (repeated 3×) "... 🔴 Live - Bem Casado - …" (How to make the traditional Bem Casado sweet – YouTube-style titles; a red-circle emoji image is embedded) | **Bem Casado Tradicional** → "Traditional Bem Casado" (Brazilian wedding sweet) | NA | No, incorrect | Q9653835 (shown "Q9653 / 835") | "Bem Casado Tradicional" is not registered in Wikipedia, but 'Tradicional" is an adjective. In this case, linking "Bem Casado" Q9653835 is acceptable. |

### zh_XC (heading p.14; rows p.14–15)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 14 | "长白山天池地图-卫星地图 热门城市推荐： 北京 **上海** 深圳 广州 杭州 南京 武汉 成都 重庆 天津 西安 旧金山 香港 台北 巴黎 东…" (Changbai Mountain Tianchi map – satellite map; popular cities: Beijing, Shanghai, Shenzhen…) | **上海** → Shanghai | Q8686 | Yes, correct | - | — |
| 2 | 14 | "简单的谜语精选... 枇杷... **葡萄**... 浑身黄袍皮粗糙，头顶冠芽不算高。(打一水果)... 菠萝... 甘蔗..." (simple riddles… loquat… grape… "yellow rough robe, short crown on top (guess a fruit)"… pineapple… sugarcane) | **葡萄** → grape | Q10978 (shown "Q1097 / 8") | Yes, correct | - | — |
| 3 | 14 | "朝鮮族食俗 朝鮮族食俗... 朝鮮族主要分布在中國東北三省，主食一般是大米和小米，喜歡吃"辣白菜"、**打糕**、冷麵、大醬湯、辣椒和狗肉等。" (Korean-Chinese (Joseonjok) food customs: they like spicy cabbage, *dagao* (pounded rice cake), cold noodles, soybean-paste soup…) | **打糕** → pounded rice cake (Korean *tteok*) | NA | No, incorrect | Q703413 (shown "Q7034 / 13") | Based on the passage context, it is likely that "打糕" is referring to the Korean rice cake instead of the generally used term rice cake. Thus, the provided QID is incorrect and should be **[truncated in source]** |
| 4 | 15 | Same Joseonjok food passage, continuing "…其中最有名的是打糕、冷麵、泡菜，他們經常…" (the most famous are dagao, cold noodles, kimchi…) | **五花肉** → pork belly | NA | No, incorrect | Q1365868 (shown "Q1365 / 868") | Based on the passage context, it is likely that "五花肉" is referring to the Korean pork belly, "samgyeopsal", instead of the generally used term pork belly. Thus, the provided QID is incorrect **[truncated in source]** |

Note: 五花肉 does not appear in the visible/extracted part of the passage; it is presumably further down the clipped passage.

### da_DK (heading p.15; rows p.16–17)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 16 | (English-language bio) "MORTEN **Morten Breum** (born in **Aarhus** in 1982) is a Danish DJ and producer, currently living in **Los Angeles**, **USA**. He started as a teaching assistant in **Amaliegården**, **Beder**, **Denmark**. In 2008, he became known for remixing "**Højere vildere (skru op for den bitch)**" that was a collaboration of **Rune RK** and **Morten Breum** featuring the Danish duo **Nik & Jay**. This single collected a number of awards to this year's distribution of **Danish Deejay Awards**. In 2009, he released his album **Drop!** followed by **Nightclub Session** in 2010. He gained fame through the single "**Domestic**" that featured **Nik & Jay**. The single reached #3 in the **Danish Singles Chart** and was certified gold. His single…" | **morten breum** → Morten Breum (DJ) | Q4331609 (shown "Q4331 / 609", hyperlinked) | Yes, correct | - | The Wikidata description of the provided QID (Q4331609) confirms the occupation, date of birth, and the birth place of Morten Breum. |
| 2 | 16 | "**Paraguay Chat** - Live tilfældigt videochatrum til dating med paraguayanske piger og fyre **Chat Paraguay** er et gratis, tilfældigt videochatrum, hvor du kan møde paraguayanske piger og fyre til live-dating, flirt og anonym kommunikation uden registrering.... Paraguay chat" (Paraguay Chat – free random video chat room for dating Paraguayan girls and guys) | **chat paraguay** → "Chat Paraguay" (a chat website) | NA | Yes, correct | - | No QID exists that best match the provided Named Entity. Thus, the provided QID is correct. |
| 3 | 17 | "Drenge som passer dårligt til skolen, og som skolen passer dårligt til [repeated]... Pigerne scorer i gennemsnit højere end drengene ved **folkeskolens 9. klasse afgangseksamen**, og den karakterforskel er til stadighed vokset, sådan at den nu udgør næsten…" (boys who fit badly in school…; girls score higher than boys on the public-school 9th-grade leaving exam) | **folkeskolens 9. klasse afgangseksamen** → "the Folkeskole 9th-grade leaving examination" | NA | No, incorrect | Q12311802 (hyperlinked) | Although *folkeskolens 9. klasse afgangseksamen* refers to the specific exam taken at the end of 9th grade, QID Q12311802 (*Folkeskolens afgangseksamen*) is a sufficiently close fallback entity. Therefore, the originally provided QID is not the most accurate match. |
| 4 | 17 | "Korrespondent: **SIF** kan overraske Præferencer Præferencer... Den tekniske lagring eller adgang er strengt nødvendig med det legitime formål at muliggøre brugen af en specifik tjeneste, som abonnenten eller brugeren udtrykkeligt har anmodet om, eller udelukkende med det formål at overføre en…" (Correspondent: SIF can surprise; followed by cookie-consent boilerplate) | **sif** → SIF = Silkeborg IF (football club) | Q17562872 (hyperlinked) | No, incorrect | Q723489 (hyperlinked) | SIF is a commonly used abbreviation for the Danish professional soccer team, *Silkeborg IF.* A Wikidata item exists for this team, so the correct entity to be linked should be Q723489. |

### nb_NO (heading p.17; rows p.18–19)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 18 | "**Jeffrey Epstein** testamenterte ti millioner dollar til norske diplomatbarn (+) Jeffrey Epstein testamenterte ti millioner dollar til norske diplomatbarn... Barna til diplomatparet **Terje Rød-Larsen** og **Mona Juul** ble tilgodesett i et testamente Jeffrey…" (Epstein bequeathed $10M to Norwegian diplomats' children; children of diplomat couple Terje Rød-Larsen and Mona Juul) | **terje rød-larsen** → Terje Rød-Larsen (diplomat) | Q1362257 (hyperlinked) | Yes, correct | - | — |
| 2 | 18 | "**HUNGER GAMES** MED DINOSAURER!! Denne tagen gir deg muligheten til å fortelle meg dine ideer!#DT (Dagens tema) ▶ Kom med dine forslag til hva jeg alene eller sammen med mine venner kan snakke om, diskutere og fundere rundt! #DS (Dagens spørsmål) ▶ Er det noe du lurer på? Noe du trenger hjelp til?... [repeated] … snakke om," (YouTuber video description: Hunger Games with dinosaurs; hashtags for topic of the day / question of the day) | **snapchat** → Snapchat | Q333618 (hyperlinked) | Yes, correct | - | — |
| 3 | 18 | "**Galaxy A53 5G** henter **Samsung**s oppdatering fra juli 2023 [repeated]... Etter å ha oppdatert **Galaxy S22**-og **Galaxy S23**-telefonene til sikkerhetsoppdateringen fra juli 2023 i går, har Samsung gitt ut den siste…" (Galaxy A53 5G gets Samsung's July 2023 update) | **galaxy a53 5g** → Samsung Galaxy A53 5G (phone model) | NA | No, incorrect | Q111280037 (hyperlinked) | — |
| 4 | 19 | "**Mali** kampanje i januar: Dobling av antall lokale kirker og kristne! [repeated]... -Det er folk fra alle samfunnsgrener på kampanjen, høvdinger, politiker og militære som var til stede sammen med den vanlige lokalbefolkningen, forteller Troens…" (Mali campaign in January: doubling of local churches and Christians; chiefs, politicians, military present) | **sélingué** → Sélingué (town in Mali; not in the visible excerpt) | NA | No, incorrect | Q16872956 (hyperlink is malformed: `http://Q16872956`) | — |

### sv_SE (heading p.19; rows p.19–20)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 19 | "59 sätt du kan tjäna legala pengar på: Hur ska ett fattigt land [repeated]... Hovedstad: **København**; Officielle **EU**-sprog: **Dansk** **EU**-medlemsland: Siden 1. januar 1973; Valuta: **Danske kroner**(**DKK**).**Danmark** har forhandlet sig til en…" (Swedish title "59 ways to earn legal money", then Danish fact box: capital Copenhagen; official EU language Danish; EU member since 1 Jan 1973; currency DKK) | **eu** → European Union | Q458 (hyperlinked) | Yes, correct | - | — |
| 2 | 20 | "Vad heter världens minsta djur som man kan hitta i jorden? [repeated]... Home > V > Vad Heter Världens Minsta Djur Som Man Kan Hitta I Jorden?... Trögkrypare **Hypsibius dujardini** Systematik Domän Eukaryoter…" (What is the world's smallest animal found in soil? Tardigrade Hypsibius dujardini; taxonomy: domain Eukaryotes…) | **eumetazoa** → Eumetazoa (taxon; not in visible excerpt, presumably in the taxonomy box) | Q5174 (hyperlinked) | Yes, correct | - | — |
| 3 | 20 | (English text) "Coffee Nutrition Facts and Health Benefits A plain black cup of coffee has 2.4 calories per serving, which comes from a minimal amount of protein.... One cup of brewed black coffee with no cream or sugar added (240g) provides 2.4 calories, 0.3g of protein, 0g of carbohydrates, and 0g of fat. Coffee is a source of **potassium** and **magnesium**.... Black coffee is nearly calorie-free, with minimal…" | **choline** → choline (nutrient) | NA | No, incorrect | Q193166 (hyperlinked) | — |
| 4 | 20 | "**Filippa**smamma - Jag är en glad tjej med humör som just nu lever livet med min sambo **Henric** barnen **Filippa** 5 år o **Gustaf** 19 månader på medelhavsön **Malta**! [repeated]" (Filippa's mum blog: I'm a happy girl living with my partner Henric, kids Filippa 5 and Gustaf 19 months, on Malta) | **filippa** → Filippa (private child's given name) | NA | Yes, correct | - | The name "Filippa" is an ambiguous human name, and there is no QID listed (missing QID). As per the "Ambiguous Human Name Entities" section in the guidelines, when there seems to be no correct Named Entity to be linked to the human name Entity Mention, it is incorrect to **[truncated in source]** |

### tr_TR (heading p.20; rows p.21–22)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 21 | "Üşütmeye bağlı ishal kaç günde geçer? MENU... ÜYELİK... Kategori Seçin **Ana Yemekler Aperatifler Börekler Çocuk Yemekleri Çorbalar Diyet Yemekleri Dondurmalar** Ekmek Tarifleri **Et Yemekleri Hamur işleri Helvalar Kahvaltılıklar**Kek Tarifleri **Köfteler Kurabiyeler Makarnalar Parfeler** Pasta Tarifleri **Patates Yemekleri** Pilav Tarifleri Pratik Bilgiler Reçeller Salatalar Sebze…" (article "how many days does cold-related diarrhea last?" + recipe-site category menu: main dishes, appetizers, böreks, …) | **börekler** → böreks (pastry) | Q8196212 (hyperlinked) | Yes, correct | - | — |
| 2 | 21 | "**Merve Ünal**, **Instagram**: "Hayırlı gecelerr 🙌 Bakın ben ne yaptımm 😃 Hem küçüklere hem büyüklere **süt dilimi** 😄 O kadar güzel oldu ki üst üste bir kaç tane yiyebilirsiniz 🙊 Normalde **süt dilimi**nde çikolata olmuyor ama bu kez bir kısmını çikolataya batırdım böylece **pingui** gibi oldu 😀 Yani çikolata da eklenince çok güzel oldu 😍 Tam kıvamında iki ince kek dilimi arası ballı labneli krema bir de çikolata 😋 Çikolataya…" (Instagram post: homemade "süt dilimi" milk-slice cake) | **merve ünal** → Merve Ünal (private Instagram user) | NA | Yes, correct | - | — |
| 3 | 22 | "1400cc **Suzuki Intruder** \| eBay Suzuki Intruder 1400Exhaust Suzuki Intruder 1400 Carburetor Suzuki Intruder 1500 Custom Suzuki 140 Suzuki Gsx 1400... **Parts Unlimited** Motorcycle Parts for Suzuki Intruder 1400 Engines & Parts for Suzuki Intruder 1400 … Unbranded Other Motorcycle Engines & Parts for Suzuki Intruder 1400 Unbranded Parts for…" (eBay motorcycle-parts listing) | **suzuki intruder** → Suzuki Intruder (motorcycle line) | NA | No, incorrect | Q1504358 (hyperlinked) | — |
| 4 | 22 | "Akaryakıt indiriminden sonra benzin, mazot ve LPG'nin fiyatı kaç lira oldu? ÖĞRETMEN... **ADANA ADIYAMAN AFYONKARAHİSAR AĞRI AKSARAY AMASYA ANKARA ANTALYA ARDAHAN ARTVİN AYDIN BALIKESİR BARTIN BATMAN BAYBURT BİLECİK BİNGÖL BİTLİS BOLU BURDUR BURSA ÇANAKKALE ÇANKIRI ÇORUM DENİZLİ DİYARBAKIR DÜZCE EDİRNE ELAZIĞ ERZİNCAN** ERZURUM ESKİŞEHİR GAZİANTEP GİRESUN GÜMÜŞHANE HAKKARİ HATAY IĞDIR ISPARTA İSTANBUL İSTANBUL (ASYA) İZMİR KAHRAMANMARAŞ…" (fuel prices after the cut; list of provinces) | **artvin** → Artvin (Turkish province/city) | NA | No, incorrect | Q43745 (hyperlinked) | — |

### ar_SA (heading p.23; rows p.23–24) — passages are RTL Arabic; gist translated from page image
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 23 | "وش تبي بس الساعه كم، مسلسل وش تبي بس واحد من أشهر المسلسلات ذات الطابع الكوميدي الذي يطرح على مستوى الخليج العربي عامة والمملكة العربية السعودية خاصة…" (The series "Wesh Tabi Bas" is one of the most famous comedy series shown across the Arabian Gulf generally and Saudi Arabia in particular; tackles youth issues in Gulf society satirically…; download app) | **الخليج العربي** → "the Arabian Gulf" (= Persian Gulf region) | Q2218629 (hyperlinked) | No, incorrect | Q34675 (hyperlinked) | — |
| 2 | 23 | "صنع باحث بريطاني في كلية لندن الجامعية، مقطعا مصورا يمثل "القمامة الفضائية" التي تحوم حول الأرض… ناسا… سبوتنيك… 500 ألف قطعة… محطة الفضاء الدولية" (A British researcher at University College London made a video of "space junk" orbiting Earth, using Space-Track and NASA data; Sputnik 1957; NASA 2013: 500,000 pieces; junk orbits at high speed…) | **محطة الفضاء الدولية** → International Space Station | Q25271 (hyperlinked) | Yes, correct | - | — |
| 3 | 24 | "غالبًا ما تختلف إجابات الناس حول لون الشمس… حيث يقول عالِمٌ يدعى دبليو دين بيسنل، من مرصد الطاقة الشمسية التابع لوكالة ناسا الأمريكية، إنه إذا نظرت إلى الشمس مباشرة، فستراها باللون الأخضر…" (People disagree about the sun's colour; scientist W. Dean Pesnell of NASA's Solar [Dynamics] Observatory says looking directly you would see it green; per the Washington Post…) | **مرصد الطاقة الشمسية** → literally "Solar Energy Observatory" (= NASA Solar Dynamics Observatory) | N/A | No, incorrect | Q382494 (hyperlinked) | — |
| 4 | 24 | "استقبل رئيس المجلس الرئاسي، "محمد المنفي"، الخميس، بمقر بعثة ليبيا لدى الأمم المتحدة في مدينة نيويورك، كبير مستشاري الرئيس الأمريكي لشؤون إفريقيا والشرق الأوسط، "مسعد بولس"…" (Libyan Presidential Council head Mohamed al-Menfi received senior US presidential adviser for Africa and Middle East Massad Boulos at Libya's UN mission in New York…) | **محمد المنفي** → Mohamed al-Menfi | Q105319610 (hyperlinked) | Yes, correct | - | — |

### fi_FI (heading p.25; rows p.25)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 25 | "Eduskunnassa raju huuto perussuomalaisten kansanedustajalle – Perussuomalaisilta täystyrmäys Oikeusministeri **Leena Meri** (ps) ottaa kantaa keskustalaisen Hanna-Leena Mattilan välihuutoon.... \nPuheensa jälkeen Leena Meri" (fierce shout at a Finns Party MP in Parliament; Justice Minister Leena Meri comments on Centre MP Hanna-Leena Mattila's heckle) | **Leena Meri** (politician) | Q20252282 (hyperlinked) | Yes, correct | - | — |
| 2 | 25 | "Elli Haloo was born on July 30, 1990. **JVG**: Huuda! (Remix) (2026) and Haloo Helsinki!: JVG" (English text in fi_FI) | **JVG** → JVG (Finnish rap duo) | Q881813 (hyperlinked) | Yes, correct | - | — |
| 3 | 25 | "**Pyhän Marian kirkko** on maailman suurin tiilikirkko, ja Birgitan kirkossa voit ihailla maailman suurinta…" (St. Mary's Church is the world's largest brick church; in Birgitta's church you can admire the world's largest…) | **Pyhän Marian kirkko** → St. Mary's Church (a specific one, the brick church) | Q933903 (hyperlinked) | No, incorrect | Q5405456 (hyperlinked) | — |
| 4 | 25 | "Aikaisemmin **pääsiäisenä** koristeltiin kananmunia, mutta 1800-luvulla perinne muuttui ja suklaamunat korvasivat kananmunat vakiintuen…" (Previously at Easter hen's eggs were decorated, but in the 1800s chocolate eggs replaced them) | **pääsiäisenä** → "at Easter" (essive case of pääsiäinen) | Q21196 (hyperlinked) | Yes, correct | - | — |

**Note on fi_FI #3 (checked on Wikidata, Dec 2026):** Q933903 = St. Mary's Basilica in **Gdańsk**, which is the world's largest brick church, and Gdańsk's St. Bridget's Church explains "Birgitan kirkossa". Q5405456 = St. Mary's Church in **Helsinki** (Finnish label "Pyhän Marian kirkko"). The guideline's correction matches the label but not the passage facts. Treat this row as unreliable precedent.

### he_IL (heading p.25; rows p.26) — passages are RTL Hebrew; gist translated from page image
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 26 | "גולשים סיפרו לנו - (כל אחד בדרכו) - כי מרבית הסיפורים האלו הם כמו *תהילים* - כל יום הם קוראים את אותם סיפורים ומפנימים את המסרים…" (Readers told us — each in their own way — that most of these stories are like *Psalms*: every day they read the same stories and internalise the messages) | **תהילים** → Psalms (Book of Psalms) | Q41064 (hyperlinked) | Yes, correct | - | — |
| 2 | 26 | "מריצים את ביקורת הביצועים (**Lighthouse** > Options > Performance) ומחפשים את התוצאות של הביקורת תמונות בגודל מתאים…" (Run the performance audit (Lighthouse > Options > Performance) and look for the "properly sized images" audit results) | **Lighthouse** → Google Lighthouse (web-audit tool) | N/A | No, incorrect | Q60772378 (hyperlinked) | — |
| 3 | 26 | "החל מ-**Android 9** (רמת **API** 28), חלק ממדיניות האדמין יסומנו כהוצאה משימוש כשהן…" (Starting with Android 9 (API level 28), some admin policies will be marked deprecated when invoked by a device admin) | **Android 9** → Android Pie / Android 9 | N/A | No, incorrect | Q50364330 (hyperlinked) | — |
| 4 | 26 | "כשבני נוער מקווי העימות יוצאים מהמציאות של המלחמה ופוגשים בני נוער יהודים מכל העולם, נוצר סיפור על חיבור… דו"ח "עם אחד" של **הסוכנות היהודית** חושף לראשונה תמונת מצב גלובלית… הסוכנות היהודית מחויבת לעם היהודי בעולם על כל גווניו…" (When teens from conflict lines meet Jewish teens worldwide…; the Jewish Agency's "One People" report reveals for the first time a global, current and surprising picture of the Jewish people…) | **הסוכנות היהודית** → The Jewish Agency (for Israel) | Q41189 (hyperlinked) | Yes, correct | - | — |

### hi_IN (heading p.26; rows p.27–28)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 27 | "अमिय कुमार दास अच्छे लेखक भी थे। उन्होंने गाँधीजी की आत्मकथा 'सत्य के प्रयोग' का असमिया भाषा में अनुवाद किया था।...\nअमिय कुमार दास का निधन 23 जनवरी," (Amiya Kumar Das was also a good writer; he translated Gandhiji's autobiography "The Story of My Experiments with Truth" into Assamese… died 23 January) | **गाँधीजी** → "Gandhiji" (honorific for Mahatma Gandhi) | NA | No, incorrect | Q1001 (hyperlinked) | — |
| 2 | 27 | "Popular Hasya Kavita in Hindi: नमस्कार पाठकों , यहां पर हमने हिंदी हास्य कविता संग्रह की है। … (Hindi Hasya Kavita) … (hindi funny poem) … हिंदी हास्य कविता HINDI KAVITA \|\| हिंदी कविता...\nCategories हिंदी…" (Hello readers, here we've collected Hindi funny poems…) | **हिंदी** → Hindi (language) | Q1568 (hyperlinked) | Yes, correct | - | — |
| 3 | 27 | "इंस्टाग्राम रील पर नहीं आ रहे व्यू, तो अपनाएं ये तरीके, तेजी से वायरल होगी रील By Akash Sharma • Updated" (Not getting views on Instagram Reels? Try these methods…) | **इंस्टाग्राम** → Instagram | NA | No, incorrect | Q209330 (hyperlinked) | — |
| 4 | 28 | "रक्षाबंधन कब, क्यों मनाया जाता है, कैसे मनाये, इतिहास, कहानियां \| Raksha Bandhan Kyu Manaya Jata hai in Hindi...\nरक्षाबंधन 2024 कब है … (Raksha Bandhan kab aur Kyu Manaya Jata hai in Hindi) रक्षाबंधन हिन्दुओं का महत्वपूर्ण पर्व है…" (When/why Raksha Bandhan is celebrated, history, stories; R.B. is an important Hindu festival…) | **Raksha Bandhan Kyu Manaya Jata hai in Hindi** → "Why Raksha Bandhan is celebrated, in Hindi" (article title) | NA | Yes, correct | - | — |

### id_ID (heading p.28; rows p.29–30)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 29 | "Kapanlagi.com - KLovers, siapa yang tak kenal Harris J? Penyanyi sekaligus aktor muda asal Inggris ini … Dikenal dengan lagu-lagu religi Islami … Harris J sering dijuluki 'Justin Bieber versi Muslim' … Lahir di Chelsea," (Who doesn't know Harris J? Young English singer-actor… "the Muslim Justin Bieber"… Born in Chelsea) | **Chelsea** → Chelsea (London area; birthplace) | N/A | No, incorrect | Q743535 (hyperlinked) | — |
| 2 | 29 | "Gangguan kecemasan sendiri adalah perasaan tidak nyaman (seperti rasa khawatir dan takut) yang timbul secara sering dan berlebihan, sebagaimana dilansir dari National Health Service **NHS**" (Anxiety disorder is a feeling of discomfort… as reported by the National Health Service NHS) | **NHS** → National Health Service | Q918396 (hyperlinked) | Yes, correct | - | — |
| 3 | 29 | "Biasanya ibadah haji dilaksanakan hanya sekali pada bulan **Dzulhijjah** atau musim haji, sedangkan umroh bisa dilakukan kapan saja … dimulai pada awal bulan Syawal hingga 10 Dzulhijjah …" (Hajj is performed in the month of Dhu al-Hijjah; umrah any time…) | **Dzulhijjah** → Dhu al-Hijjah (Islamic month) | N/A | No, incorrect | Q186022 (hyperlinked) | — |
| 4 | 30 | "Lantaran keberadaan planet ini, **Pluto** yang semulanya dianggap sebagai planet utama dipisahkan ke kategori…" (Because of this planet's existence, Pluto, originally considered a major planet, was moved to the category…) | **Pluto** | Q339 (hyperlinked) | Yes, correct | - | — |

### ms_MY (heading p.30; rows p.30–31)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 30 | "Sebagian ahli geografi menyebutkan ada tujuh benua di dunia. … membaginya atas Benua Asia, Eropa, Amerika Utara, Amerika Selatan, Afrika, Australia, dan Antartika. Mereka yang menyebut enam benua membaginya atas Benua Asia" (Some geographers say there are seven continents: Asia, Europe…) | **Benua Asia** → "the Asian continent" / Asia | Q48 (hyperlinked) | Yes, correct | - | — |
| 2 | 30 | "Ending Song: • 「Koplo」 Demon Slayer (Kimetsu no Yaiba) Li... ILLUST BY SHOUU: SHOUU_KYUN@TWITTER Upin & Ipin adalah serial animasi Les 'Copaque Production yang sudah berjalan lama, diproduksi sejak 2007. Film ini" (Upin & Ipin is a long-running animated series by Les' Copaque Production, since 2007) | **Ipin** → Ipin (cartoon character) | Q65219430 (hyperlinked) | Yes, correct | - | — |
| 3 | 31 | "Melalui jadual di bawah, anda akan dapat belajar bercakap dalam Bahasa Inggeris (English) dengan Bahasa Melayu. … supaya dapat memberi ucapan Inggeris yang fasih dan tepat pada" (Through the table below you can learn to speak English with Malay…) — "Ahmad" not in the visible excerpt (likely a dialogue character name) | **Ahmad** → Ahmad (a given name / example person) | N/A | Yes, correct | - | — |
| 4 | 31 | "Juara Piala Dunia FIFA: 1982-2026 FIFA menyoroti setiap tim pemenang Piala Dunia sejak tahun 1982. … Ketuk di sini untuk melihat halaman kami yang didedikasikan untuk para juara Piala" (FIFA World Cup champions 1982–2026; FIFA profiles every winner…) | **Piala Dunia FIFA** → FIFA World Cup | N/A | No, incorrect | Q19317 (hyperlinked) | — |

### pl_PL (heading p.31; rows p.32–33)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 32 | "Od 18 do 20 września na scenach pojawią się Ewa Farna, LemON, **Edyta Górniak**, HAEVN, Kortez oraz L.U.C. z Rebel Babel Film Orchestra. W Żaganiu przez trzy dni potrwają koncerty podczas Jarmarku Świętego Michała, a fani" (Sept 18–20 concerts in Żagań at St. Michael's Fair: Ewa Farna, LemON, Edyta Górniak…) | **Edyta Górniak** (singer) | Q236121 (hyperlinked) | Yes, correct | - | — |
| 2 | 32 | "Bambus — Chiny, pandy, ekologia, doniczka, z którą wychodzi się z każdej wizyty w pewnym znanym szwedzkim sklepie meblowym, jadalne pędy zamknięte w słoiku, podłogi, blaty, akcesoria kosmetyczne, a nawet ubrania… …\nJest to wyjątkowo ekologiczna roślina…" (Bamboo — China, pandas, ecology, the pot you leave IKEA with…; an exceptionally ecological plant) | **BambooM!** → brand name "BambooM!" (not "bamboo") | NA | Yes, correct | - | — |
| 3 | 33 | "To efekt przewidziany przez **Alberta Einsteina** – im dalej od środka Ziemi (czyli im słabsza grawitacja), tym szybciej biegnie czas....\nChociaż zwykle uważamy, że doba trwa dokładnie 24 godziny … Na Międzynarodowej Stacji Kosmicznej (ISS) obowiązuje uniwersalny czas Greenwich (GMT)…" (An effect predicted by Albert Einstein: further from Earth's centre, time runs faster; day is 23h56m4s; ISS uses GMT…) | **Alberta Einsteina** → Albert Einstein (Polish genitive form) | NA | No, incorrect | Q937 (hyperlinked) | — |
| 4 | 33 | "Mimo że **Szwajcaria** nie jest członkiem Unii Europejskiej, jest stroną Układu z Schengen, dzięki czemu możemy wjechać do kraju na podstawie ważnego dowodu osobistego.", "entities":" (Although Switzerland is not an EU member, it is in Schengen, so we can enter with a valid ID card) — note: the text layer ends with a JSON fragment `", "entities":`, i.e. raw task data leaked into the passage | **Szwajcaria** → Switzerland | Q15129619 (hyperlinked) | No, incorrect | Q39 (hyperlinked) | — |

### th_TH (heading p.33; rows p.34–35)
| # | p | Passage gist | Named Entity | Provided | Answer | Correct | Reasoning |
|---|---|---|---|---|---|---|---|
| 1 | 34 | "**เยอรมนี**มีสถานที่ท่องเที่ยวที่น่าสนใจมากมาย แต่นอกเหนือจากเมือง พิพิธภัณฑ์ และทุกอย่างที่เกี่ยวข้องกับสงครามโลกครั้งที่สอง ยังมีเมืองที่สวยงามหลายแห่งที่ต้องไปเยี่ยมชม…" (Germany has many interesting attractions; beyond cities, museums, WWII sites, there are many beautiful towns to visit…) | **เยอรมนี** → Germany | Q183 (hyperlinked) | Yes, correct | - | — |
| 2 | 34 | "– ลูกค้านำเครื่อง iPhone **iPad** มาซ่อมเกี่ยวกับอาการ ไอโฟน ไอแพด ทัชสกรีนหน้าจอไม่ได้ , ไอโฟน ไอแพด สัมผัสหน้าจอไม่ได้…" (Customer brings an iPhone/iPad for repair: touchscreen not responding) | **iPad** | Q2796 (hyperlinked) | Yes, correct | - | — |
| 3 | 34 | "อาดดิสอาบาบา เป็นเมืองหลวงและเมืองที่ใหญ่ที่สุดของประเทศเอธิโอเปีย มีประชากร 3,384,569 คน จากการสำรวจในปี ค.ศ. 2007 เป็นที่ตั้งของสำนักงานใหญ่องค์การเอกภาพแอฟริกาและสหภาพแอฟริกา…" (Addis Ababa is Ethiopia's capital and largest city, pop. 3,384,569 (2007); HQ of the Organisation of African Unity and the African Union…) | **องค์การเอกภาพแอฟริกา** → Organisation of African Unity | N/A | No, incorrect | Q191703 (hyperlinked) | — |
| 4 | 35 | "ไม่ว่าสังคมจะเกิดปัญหาอะไรขึ้น นางสาวไทยคนสวยอย่าง บุ๋ม ปนัดดา วงศ์ผู้ดี จะออกมาช่วยเหลือสังคมอยู่เสมอ อย่างกรณีพายุปาบึกที่นครศรีธรรมราช … ผู้ป่วยโควิด-19…" (Whatever problem society faces, Miss Thailand Bum Panadda Wongphudee always helps, e.g. Storm Pabuk in Nakhon Si Thammarat; now she helped doctors and hospital staff treating COVID-19 patients) | **พายุปาบึก** → Storm Pabuk (tropical storm) | N/A | No, incorrect | Q60400139 (hyperlinked) | — |

Answer totals: **43 "Yes, correct"** (10 keep NA/N/A: Valentinstag Kuchen, Die Bigband, 【2021年最新】… title, 대한방사선사협회, chat paraguay, filippa, merve ünal, Raksha Bandhan … title, Ahmad, BambooM!; 33 keep a real QID) and **37 "No, incorrect"** (3 replaced with Q0: actusduweb.com, 2021年…「cagr…」結果, 금화; 34 replaced with a real QID — 28 of them where NA/N/A was provided, 6 where a wrong QID was provided: gitans, AirTag, sif, الخليج العربي, Pyhän Marian kirkko, Szwajcaria). No example uses "cannot be determined".

Reasoning is filled in 27 rows and **empty in 53 rows**: empty for France, Norvège, Toyota Yaris, Myke Towers, 二酸化硫黄, 유튜브, Microsoft Teams, carbonato de cálcio, 上海, 葡萄, all nb_NO rows, sv_SE rows except filippa, all tr_TR rows, and every row of the v1.9 locales (ar_SA, fi_FI, he_IL, hi_IN, id_ID, ms_MY, pl_PL, th_TH). Locales da_DK, nb_NO, sv_SE, tr_TR are not mentioned in any change-log entry.
