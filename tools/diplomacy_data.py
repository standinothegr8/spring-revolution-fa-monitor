#!/usr/bin/env python3
"""Curated log of Myanmar's post-coup foreign relations, Feb 2021 – Sep 2026.
Emits data/diplomacy.json. Edit this file to add events; keep entries short and sourced.

Fields: d date (YYYY-MM-DD, or YYYY-MM when only the month is firm) · who actor (SAC, NUG, INTL)
        cp counterparts · k kind (visit, meeting, multilateral, recognition, sanction, legal,
        statement, aid, arms, election, conflict) · t title · n note · s source(s) as named outlets.
"""
import json, os, sys

E = []
def ev(d, who, cp, k, t, n="", s=""):
    E.append({"d": d, "who": who, "cp": cp if isinstance(cp, list) else [cp], "k": k, "t": t, "n": n, "s": s})

# ---------------------------------------------------------------- 2021
ev("2021-02-01","SAC","ASEAN","statement","Coup; ASEAN chair calls for dialogue and a return to normalcy","Brunei chair statement invokes ASEAN Charter principles; no suspension.","ASEAN Chairman's Statement")
ev("2021-02-10","INTL","United States","sanction","US Executive Order 14014 opens Burma sanctions programme","First designations the next day: Min Aung Hlaing, Soe Win and other SAC members.","US Treasury/OFAC")
ev("2021-02-26","NUG","United Nations","statement","Ambassador Kyaw Moe Tun breaks with the junta at the UN General Assembly","Three-finger salute at the podium; he stays in post and becomes the resistance's UN voice.","UN Web TV; Reuters")
ev("2021-03-10","INTL","United Nations","multilateral","UN Security Council presidential statement condemns violence","Consensus text softened by China and Russia; no reference to a coup.","UN Security Council S/PRST/2021/5")
ev("2021-03-22","INTL","European Union","sanction","EU adopts first post-coup sanctions on 11 individuals","Followed by MEHL and MEC listings in April.","Council of the EU")
ev("2021-03-25","INTL",["United States","United Kingdom"],"sanction","US and UK sanction military conglomerates MEHL and MEC","Targets the military's business empire; Canada follows.","OFAC; UK FCDO")
ev("2021-04-16","NUG",[],"statement","National Unity Government formed by the CRPH","Includes ethnic representatives; seeks recognition as Myanmar's legitimate government.","CRPH announcement")
ev("2021-04-24","SAC","ASEAN","multilateral","ASEAN Leaders' Meeting in Jakarta adopts the Five-Point Consensus","Min Aung Hlaing attends in person; consensus calls for end to violence, dialogue, envoy, aid, envoy visit.","ASEAN Chairman's Statement")
ev("2021-06-03","NUG","Rohingya","statement","NUG issues Rohingya policy pledging citizenship and repatriation","Diplomatic pivot aimed at Western and Muslim-majority governments.","NUG statement")
ev("2021-06-18","INTL","United Nations","multilateral","UN General Assembly resolution calls on states to prevent arms flows to Myanmar","119 in favour, Belarus against, 36 abstentions including China, Russia, India and several ASEAN members.","UNGA A/RES/75/287")
ev("2021-06-22","SAC","Russia","visit","Min Aung Hlaing's first foreign trip since the coup: Moscow security conference","Meets Security Council secretary Patrushev; no Putin meeting.","Russian MoD; Irrawaddy")
ev("2021-08-04","INTL","ASEAN","multilateral","ASEAN appoints Brunei's Erywan Yusof as first Special Envoy","Junta later denies him a meeting with Aung San Suu Kyi; he cancels his visit.","ASEAN Foreign Ministers")
ev("2021-10-05","NUG","France","recognition","French Senate unanimously passes resolution recognising the NUG","First national legislature to do so; European Parliament follows on 7 Oct.","Sénat; European Parliament")
ev("2021-10-15","SAC","ASEAN","multilateral","ASEAN bars Min Aung Hlaing from the summit; invites a 'non-political representative'","Precedent that holds through 2025; Myanmar sends nobody.","ASEAN Emergency FM Meeting")
ev("2021-12-01","NUG","United Nations","recognition","UN Credentials Committee defers Myanmar's seat, leaving Kyaw Moe Tun in place","Deferral renewed every year through 2025.","UN Credentials Committee report")
# ---------------------------------------------------------------- 2022
ev("2022-01-07","SAC","Cambodia","visit","Cambodian PM Hun Sen visits Naypyitaw, meets Min Aung Hlaing","First head-of-government visit since the coup; other ASEAN members object.","Khmer Times; Reuters")
ev("2022-02","NUG","Czech Republic","recognition","NUG opens its first European representative office in Prague","Further offices follow in Washington, Paris, London, Canberra, Seoul and Oslo by 2023.","NUG MOFA; Irrawaddy")
ev("2022-03-21","INTL","ASEAN","visit","ASEAN Special Envoy Prak Sokhonn's first visit to Myanmar","Denied access to Aung San Suu Kyi; meets junta-aligned parties only.","Cambodian MFA")
ev("2022-05","NUG","United States","meeting","NUG Foreign Minister Zin Mar Aung meets State Department officials in Washington","Counselor Derek Chollet leads the US channel to the NUG.","US State Department")
ev("2022-07-11","SAC","Russia","visit","Min Aung Hlaing's second Russia trip: Rosatom, defence industry, Buddhist diplomacy","Nuclear cooperation roadmap signed; still no Putin meeting.","Rosatom; Irrawaddy")
ev("2022-07-22","INTL","ICJ","legal","ICJ rejects Myanmar's preliminary objections in The Gambia v. Myanmar","Genocide case proceeds to the merits; junta lawyers represent Myanmar.","International Court of Justice")
ev("2022-07-25","SAC","ASEAN","statement","Execution of four activists draws ASEAN and UN condemnation","Cambodia as chair calls it 'highly reprehensible'.","ASEAN Chair statement; OHCHR")
ev("2022-08-03","SAC","Russia","visit","Russian FM Sergei Lavrov visits Naypyitaw","Backs the junta's election roadmap; Myanmar buys Russian oil.","Russian MFA")
ev("2022-09-07","SAC","Russia","meeting","Min Aung Hlaing meets Putin at the Eastern Economic Forum, Vladivostok","First bilateral with Putin.","Kremlin")
ev("2022-11-11","SAC","ASEAN","multilateral","ASEAN summit in Phnom Penh keeps Myanmar excluded and orders a Five-Point Consensus review","Leaders ask for 'concrete, practical and measurable indicators'.","ASEAN Leaders' Review")
ev("2022-12-21","INTL","United Nations","multilateral","UN Security Council adopts Resolution 2669, its first ever on Myanmar","12 in favour; China, Russia and India abstain. Demands release of Suu Kyi and end to violence.","UN Security Council")
ev("2022-12-22","SAC","Thailand","meeting","Thailand hosts informal ministerial talks with the junta's foreign minister","Indonesia, Malaysia and Singapore stay away; start of Bangkok's parallel track.","Thai MFA; Bangkok Post")
ev("2022-12-23","NUG","United States","recognition","US BURMA Act becomes law in the FY2023 NDAA","Authorises non-lethal assistance to the NUG, EROs and PDFs and sanctions targeting the junta.","US Congress")
# ---------------------------------------------------------------- 2023
ev("2023-01-31","INTL","United States","sanction","Second-anniversary sanctions: Union Election Commission, mining and energy officials","US, UK, Canada and Australia act together; Australia's first post-coup sanctions.","OFAC; DFAT")
ev("2023-02","INTL","Germany","legal","Fortify Rights files universal-jurisdiction complaint in Germany","Alleges genocide, war crimes and crimes against humanity.","Fortify Rights")
ev("2023-05-07","INTL","ASEAN","aid","ASEAN humanitarian convoy attacked in southern Shan State","Indonesian chair Jokowi condemns; undermines AHA Centre delivery model.","ASEAN; Jakarta Post")
ev("2023-05","NUG","Indonesia","meeting","Indonesia's 'quiet diplomacy' engages the NUG, EROs and the junta","FM Retno Marsudi reports over 145 engagements with all stakeholders during the chair year.","Indonesian MFA")
ev("2023-06-19","SAC","Thailand","meeting","Thailand convenes 'informal talks' in Pattaya with the junta's foreign minister","Laos, Cambodia, Vietnam, Brunei, India and China attend; Indonesia declines.","Thai MFA; Reuters")
ev("2023-06-21","INTL","United States","sanction","US sanctions state banks MFTB and MICB and the Ministry of Defence","Aims at foreign-currency access for arms purchases.","OFAC")
ev("2023-07-12","SAC","Thailand","meeting","Thai FM Don Pramudwinai says he met Aung San Suu Kyi in prison","First foreign official to see her since the coup.","Thai MFA; AP")
ev("2023-08-23","INTL","United States","sanction","US sanctions jet-fuel suppliers to the Myanmar military","EU and UK also add jet-fuel-linked entities in 2023–24.","OFAC; Council of the EU")
ev("2023-09-05","SAC","ASEAN","multilateral","ASEAN summit in Jakarta: Philippines to chair in 2026 in Myanmar's place","Leaders also create an informal 'troika' of past, present and next chairs on Myanmar.","ASEAN Leaders' Review")
ev("2023-10-27","INTL","China","conflict","Operation 1027 by the Three Brotherhood Alliance reshapes the northern front","China's border interests (scam centres, trade) become the decisive external variable.","ISP-Myanmar; Irrawaddy")
ev("2023-11","INTL","ICJ","legal","Canada, Netherlands, UK, Germany, France, Denmark and Maldives intervene in The Gambia v. Myanmar","Joint declarations of intervention accepted by the Court in 2024.","International Court of Justice")
ev("2023-12","SAC","China","meeting","China hosts junta and Three Brotherhood Alliance talks in Kunming","Beijing's first open brokering role since the coup.","Chinese MFA; Irrawaddy")
# ---------------------------------------------------------------- 2024
ev("2024-01-11","SAC","China","meeting","Haigeng ceasefire agreed in Kunming under Chinese mediation","Halts fighting in northern Shan; breaks down by mid-2024.","Chinese MFA")
ev("2024-01","SAC","ASEAN","visit","Laos' Special Envoy Alounkeo Kittikhoun meets Min Aung Hlaing","Laos chair year keeps the non-political-representative formula.","Lao MFA")
ev("2024-02-10","SAC",[],"statement","Junta activates conscription law","Triggers outflows to Thailand and Malaysia and a surge in visa demand at foreign embassies.","Myanmar Now; DVB")
ev("2024-03-25","INTL","Thailand","aid","Thailand opens a humanitarian corridor at Mae Sot with the AHA Centre","Aid routed through the Myanmar Red Cross; criticised as junta-controlled.","Thai MFA; Frontier Myanmar")
ev("2024-04-05","INTL","United Nations","statement","Julie Bishop appointed UN Special Envoy on Myanmar","Succeeds Noeleen Heyzer; post had been vacant since June 2023.","UN Secretary-General")
ev("2024-04-23","INTL","Thailand","visit","Thai PM Srettha visits Mae Sot as Myawaddy changes hands","Thailand signals readiness to host displaced and to engage all sides.","Bangkok Post")
ev("2024-08-14","SAC","China","visit","Chinese FM Wang Yi visits Naypyitaw, meets Min Aung Hlaing","First foreign-minister-level Chinese visit since the coup; backs the election plan.","Chinese MFA")
ev("2024-09-26","SAC",[],"statement","Junta invites resistance groups to 'peace talks' and party politics","Rejected by the NUG and major EROs; framed for the election roadmap.","Myanmar Now")
ev("2024-10","INTL","China","conflict","MNDAA leader Peng Daxun held in China; Beijing squeezes the northern alliance","Border closures and pressure lead to the 2025 MNDAA ceasefire and Lashio handover.","Irrawaddy; ISP-Myanmar")
ev("2024-11-06","SAC","China","visit","Min Aung Hlaing attends the GMS summit in Kunming, meets Premier Li Qiang","First China trip since the coup.","Chinese MFA; Xinhua")
ev("2024-11","SAC","India","meeting","India hosts junta officials at a Track 1.5 seminar in New Delhi","New Delhi's working-level engagement continues alongside border fencing plans.","Irrawaddy")
ev("2024-11-27","INTL","ICC","legal","ICC Prosecutor requests an arrest warrant for Min Aung Hlaing","Over the deportation of Rohingya to Bangladesh in 2017; decision pending.","International Criminal Court")
ev("2024-12-19","SAC","Thailand","meeting","Thailand hosts 'extended informal consultation' with Myanmar's neighbours","China, India, Bangladesh, Laos and the junta's FM attend; ASEAN informal meeting follows.","Thai MFA")
# ---------------------------------------------------------------- 2025
ev("2025-01-18","SAC","China","meeting","MNDAA–junta ceasefire signed in Kunming","MNDAA later withdraws from Lashio (April) under Chinese pressure.","Chinese MFA; Irrawaddy")
ev("2025-01-24","INTL","United States","aid","US foreign-aid freeze cuts Myanmar humanitarian, media and border programmes","RFA and VOA Burmese services gutted in March; cross-border health funding collapses.","Reuters; RFA")
ev("2025-02-13","INTL","Argentina","legal","Argentine court issues arrest warrants for Min Aung Hlaing and 24 others","Universal-jurisdiction case on Rohingya atrocities.","BROUK; Al Jazeera")
ev("2025-03-04","SAC","Russia","visit","Min Aung Hlaing meets Putin in Moscow; nuclear SMR agreement signed","Also agreements on Dawei port and tourism.","Kremlin; Rosatom")
ev("2025-03-28","INTL",["China","Russia","India","ASEAN"],"aid","Sagaing earthquake: China, Russia, India (Operation Brahma), ASEAN and others send teams","Junta continues airstrikes; NUG announces a partial ceasefire; junta follows on 2 April.","OCHA; DVB")
ev("2025-04-03","SAC",["Thailand","India","Bangladesh"],"multilateral","Min Aung Hlaing attends the BIMSTEC summit in Bangkok","First multilateral summit in an ASEAN capital since 2021; meets Modi, Paetongtarn and Yunus.","Thai MFA; Indian MEA")
ev("2025-04-17","SAC","Malaysia","meeting","ASEAN chair Anwar Ibrahim meets Min Aung Hlaing in Bangkok","Presses for a ceasefire extension and aid access.","Malaysian PMO")
ev("2025-04-18","NUG","Malaysia","meeting","Anwar Ibrahim holds a video call with NUG leaders","First ASEAN chair to engage both sides publicly.","Malaysian PMO; Reuters")
ev("2025-05-09","SAC",["Russia","China"],"visit","Min Aung Hlaing at Moscow's Victory Day parade; first meeting with Xi Jinping","Xi pledges support for 'stability' and the election.","Kremlin; Xinhua")
ev("2025-05-26","SAC","ASEAN","multilateral","ASEAN summit in Kuala Lumpur: election 'not a priority', ceasefire and aid first","Malaysia's envoy Othman Hashim shuttles between Naypyitaw and opposition groups.","ASEAN Chairman's Statement")
ev("2025-07-11","SAC","United States","statement","Min Aung Hlaing writes to President Trump praising him after a 40% tariff notice","Asks for sanctions relief; first direct junta–White House correspondence.","Global New Light of Myanmar; AP")
ev("2025-07-24","INTL","United States","sanction","US removes several junta-linked businessmen and firms from the sanctions list","Read in Naypyitaw as a thaw; State Department says policy unchanged.","OFAC; Reuters")
ev("2025-07-31","SAC",[],"election","Junta ends the state of emergency and forms a caretaker administration for elections","Min Aung Hlaing chairs a new State Security and Peace Commission and becomes acting president.","Global New Light of Myanmar")
ev("2025-08-31","SAC",["China","Russia"],"visit","Min Aung Hlaing attends the SCO summit in Tianjin and Beijing's 3 September parade","Meets Xi and Putin; highest-profile Chinese reception since the coup.","Xinhua; Irrawaddy")
ev("2025-09","SAC",[],"election","Election dates set: 28 December 2025, 11 and 25 January 2026","NUG, NUCC and major EROs reject the vote; ASEAN declines to observe as a bloc.","Union Election Commission; Myanmar Now")
ev("2025-10-26","SAC","ASEAN","multilateral","ASEAN summit in Kuala Lumpur again seats a non-political Myanmar representative","Leaders repeat that the Five-Point Consensus remains the reference.","ASEAN Chairman's Statement")
ev("2025-12-28","SAC",["China","Russia","India","Belarus"],"election","First phase of the junta's election","Observers mainly from Russia, China, Belarus, India and some ASEAN neighbours; low turnout in conflict areas; polling only where the military holds ground.","DVB; Irrawaddy")
# ---------------------------------------------------------------- 2026
ev("2026-01-11","SAC",[],"election","Second and third phases of the election (11 and 25 January)","USDP declares a majority; resistance groups call it a sham.","Myanmar Now; Frontier Myanmar")
ev("2026-01","INTL","ASEAN","multilateral","Philippines takes the ASEAN chair; Myanmar seat formula under review","Members split on whether an elected government ends the exclusion.","ASEAN; The Diplomat")
ev("2026-04-10","SAC",[],"election","Post-election government installed; General Ye Win Oo becomes commander-in-chief","Min Aung Hlaing moves to the presidency; the new C-in-C oversees more than 1,500 airstrikes in five months.","ISP-Myanmar; Irrawaddy")
ev("2026-09-18","INTL","Norway","legal","Norwegian authorities open a probe into Telenor over alleged complicity in Myanmar crimes","Concerns the 2022 sale and data handover.","Frontier Myanmar")
ev("2026-09-23","SAC","United States","statement","Min Aung Hlaing tells TIME Myanmar is a democracy and urges the US to drop sanctions","First interview with a Western outlet since 2021.","TIME; Irrawaddy; Myanmar Now")
ev("2026-09-24","SAC","China","meeting","MNDAA delegation joins talks in Naypyitaw on joining the legislature and sharing border-trade revenue","Under Chinese pressure; Kokang follows the path Beijing set for northern EAOs.","Irrawaddy")
ev("2026-09-25","INTL","China","conflict","Chinese forces fire warning shots as junta aircraft approach the KIA's Laiza headquarters","Beijing enforces its border while backing Naypyitaw politically.","Irrawaddy")
ev("2026-09-25","NUG","China","meeting","Reports of NUG outreach to Beijing surface alongside the regime's own China messaging","Signals the NUG's belated attempt to open a China channel.","Irrawaddy China Briefing")
ev("2026-09-28","INTL","United Nations","statement","UN Special Envoy Julie Bishop and new Special Rapporteur Kelley Currie address the Rohingya crisis at UNGA","Both say conditions for safe return do not exist.","DVB")
ev("2026-09-28","INTL",["Bangladesh","United Nations"],"conflict","Airstrikes on a market and bridge in Kyauktaw, Rakhine, kill at least 49","Deadliest single attack on civilians since 2023; near the Bangladesh border, in Arakan Army-held territory.","DVB; Al Jazeera; Frontier Myanmar")
ev("2026-09-29","INTL","Malaysia","aid","Malaysia begins sending home some 1,500 Myanmar nationals under a 'voluntary' return programme","UN and rights groups warn of refoulement; number of Rohingya included undisclosed.","Myanmar Now; DVB")


# ---------------------------------------------------------------- additional NUG and sanctions entries
ev("2021-09-07","NUG",[],"statement","NUG declares a 'people's defensive war'","Ends any prospect of Western-backed dialogue on the junta's terms; frames the PDFs as a national force.","NUG statement")
ev("2024-01-31","INTL",["United States","United Kingdom","European Union","Canada"],"sanction","Third-anniversary sanctions on fuel, arms and revenue networks","Includes Shwe Byain Phyu and Asia Sun (jet fuel); EU and UK add arms brokers.","OFAC; Council of the EU; UK FCDO")
ev("2024-06","INTL","European Union","sanction","EU's eighth sanctions round targets arms and jet-fuel supply chains","Cumulative EU listings exceed 100 individuals and 20 entities.","Council of the EU")
ev("2024-09-27","NUG",[],"statement","NUG rejects the junta's invitation to peace talks","Says talks are possible only after the military leaves politics; major EROs concur.","Myanmar Now; Irrawaddy")
ev("2024-10","INTL","United States","sanction","US sanctions arms-procurement network supplying the air force","Sky Aviator and associated brokers listed for aircraft parts.","OFAC")
ev("2025-03-29","NUG",[],"statement","NUG announces a two-week partial ceasefire for earthquake relief","Pledges cooperation with the UN and NGOs in resistance-held areas; junta continues strikes.","NUG statement; DVB")
ev("2025-09","NUG",[],"statement","NUG, NUCC and allied EROs reject the election and call for non-participation","Warn foreign governments that recognition of the result would legitimise the coup.","NUG MOFA; Myanmar Now")
ev("2026-02","NUG",[],"statement","NUG and NUCC declare the post-election parliament illegitimate","Appeal to ASEAN and Western partners not to seat the new government.","NUG MOFA; Frontier Myanmar")

# ---------------------------------------------------------------- v1.1: October–November 2026
ev("2026-10-04","INTL",["Malaysia"],"aid","1,476 Myanmar nationals deported from Malaysia arrive at Thilawa port on navy ships","More than 400 ethnic Rakhine among them were still held by the military in Yangon as of 22 October.","DVB")
ev("2026-10-07","SAC",["Malaysia"],"visit","Min Aung Hlaing makes a two-day official visit to Malaysia","Hosted by Anwar in Putrajaya on 7–8 October, six months after his inauguration as president following an election widely criticised as a sham.","DVB (Reuters); Irrawaddy")
ev("2026-10-08","INTL",["Malaysia","ASEAN"],"meeting","Anwar pledges to work toward Myanmar's full reintegration into ASEAN","Min Aung Hlaing agreed to accept further repatriations and to send navy ships to collect returnees.","DVB (Reuters)")
ev("2026-10-08","NUG",["Malaysia","ASEAN"],"statement","Resistance coalition SCEF urges Malaysia not to legitimise Min Aung Hlaing","The coalition, including the NUG, CRPH and four ethnic armed groups, said hosting him as head of state contradicts Malaysia's own principles.","DVB")
ev("2026-10-08","INTL",["United States"],"meeting","Reuters reveals direct US talks with the junta, including a Naypyitaw meeting with Min Aung Hlaing","A US official joined talks on 15–16 September on scam centres, a detained American and rare earths; the State Department says it engages all groups.","DVB (Reuters)")
ev("2026-10-09","INTL",["United States"],"sanction","US delists daughter of Shwe Byain Phyu tycoon after a lawsuit","Justice For Myanmar condemned the removal; it was unclear whether the new talks played a role.","DVB (Reuters)")
ev("2026-10-19","INTL",["United States","China"],"statement","US adds wrongful-detention risk to its China travel advisory, citing the Min Zin case","ISP-Myanmar co-founder Min Zin, a US citizen, has been held in Yunnan since 3 June; his case was raised at the Trump–Xi summit.","ISP-Myanmar")
ev("2026-10","INTL",["China"],"statement","China eases trade at some Kachin and Shan border gates, but not at TNLA and key KIA gates","Read as rewarding groups that accepted Beijing's terms while keeping pressure on holdouts.","Myanmar Now; Irrawaddy China Briefing")
ev("2026-10-27","SAC",["Belarus"],"meeting","Junta signs an energy cooperation roadmap with Belarus","Covers grid upgrades and training, as the regime looks to Minsk for loans and financial support.","DVB")
ev("2026-10-30","INTL",["FATF","Japan"],"multilateral","FATF keeps Myanmar on its blacklist","A Reuters report that Japan sought delisting was denied by Japan's finance ministry on 5 November.","DVB (Reuters)")
ev("2026-11-02","INTL",["Thailand"],"statement","Thai army chief summons junta military attaché over cross-border shelling and airstrikes","Strikes on a KNU base in Hpapun on 31 October damaged buildings in Mae Hong Son; Thai villagers had protested stray shells.","DVB; Myanmar Now; Karen News")
ev("2026-11-03","INTL",["United States"],"statement","New US strategy for Myanmar puts US interests, scam centres and rare earths first","Opposition groups are split: some hope it brings peace talks, while the NUG warns it could sideline democracy and federalism.","Myanmar Now; RFA; Irrawaddy")
ev("2026-11-03","INTL",["ICJ","The Gambia"],"legal","ICJ sets 19 November for its judgment in The Gambia v. Myanmar","The final ruling on whether Myanmar committed genocide against the Rohingya, seven years after the case was filed.","DVB (Reuters); Myanmar Now")
ev("2026-11-04","NUG",["United States"],"statement","NUG warns Washington against putting its interests ahead of peace and democracy","A response to the new US strategy, which it says could bring closer ties with the junta.","Irrawaddy")
ev("2026-11","INTL",["Malaysia"],"aid","Malaysia plans about 3,500 more returns under a deal for up to 5,000","UN agencies and rights groups urge a halt until safeguards are in place; Malaysia says the returns are voluntary.","DVB")
ev("2026-11-05","INTL",["Thailand","ASEAN"],"visit","Thai foreign minister to visit Naypyitaw, seeking Myanmar's return to high-level ASEAN meetings","Bangkok is pushing for Myanmar's participation to be restored before the next ASEAN summit.","Irrawaddy")
ev("2026-11-05","NUG",["Thailand"],"statement","Myanmar migrants in Thailand petition the NUG for identity documents","Over 1.2 million signatures, as a boycott of the junta's new identity certificates spreads among more than 2 million migrants.","DVB; Irrawaddy")
ev("2026-11-06","SAC",[],"election","Junta schedules 4 April by-elections in 55 constituencies, including contested areas","Extends voting to towns recently retaken; many conflict-hit areas remain excluded.","DVB; Irrawaddy")

# ---------------------------------------------------------------- v1.2: November–December 2026
ev("2026-11-09","INTL",["Bangladesh"],"meeting","Bangladesh confirms it is talking to both the regime and the Arakan Army on the Rohingya crisis","Dhaka later appealed for global action on repatriation as the refugee population reached 1.5 million.","DVB")
ev("2026-11-10","NUG",["South Korea","France"],"visit","Resistance coalition SCEF visits South Korea; NUG foreign minister heads to the Paris Peace Forum","A side meeting with President Macron was being prepared; its outcome is not confirmed.","DVB (citing BBC)")
ev("2026-11-13","INTL",["Thailand"],"statement","Thailand offers to mediate between the regime and two ethnic armed groups","The KNU and KNPP replied that they would join Thai-brokered talks only through the SCEF coalition.","DVB; Karen News")
ev("2026-11-15","INTL",["ASEAN","Philippines"],"multilateral","ASEAN's Manila summit keeps Myanmar's leader and foreign minister barred","Myanmar was represented by a director-general; leaders said full representation could return gradually with sustained progress on the Five-Point Consensus.","DVB (AP, Reuters)")
ev("2026-11-16","INTL",["India"],"aid","Nearly 15,000 Myanmar refugees deported from India are stranded on the Sagaing border","India's deportations add a third front to the returns already under way from Malaysia and Thailand.","DVB")
ev("2026-11-18","SAC",["ASEAN"],"statement","Min Aung Hlaing accuses ASEAN of unfair treatment after the summit","The complaint followed the decision to keep his government's senior officials out of leaders' meetings.","DVB")
ev("2026-11-18","INTL",["Malaysia","UNHCR"],"aid","Malaysia has deported over 12,000 Myanmar nationals since January; UNHCR pauses registration","The government took over refugee registration on 19 November; a further 1,500 returns were planned in December despite objections.","DVB; Myanmar Now")
ev("2026-11-19","INTL",["ICJ","The Gambia"],"legal","ICJ rules 9–6 that Myanmar committed genocide against the Rohingya","The final judgment orders safe return, reparations and prosecutions, and cannot be appealed.","DVB (AP)")
ev("2026-11-19","INTL",["United Kingdom"],"sanction","UK expels Myanmar's defence attaché, then sanctions five senior officers","London also announced plans for an aviation fuel export ban and more aid, and requested a UN Security Council meeting.","DVB")
ev("2026-11-20","SAC",["ICJ"],"statement","Regime calls the genocide ruling unfair and says it will not fully comply","A spokeswoman cited the split vote; on 27 November Min Aung Hlaing said Myanmar would refuse to fully carry out the court's orders.","DVB")
ev("2026-11-21","NUG",["KNU"],"statement","NUG and KNU welcome the ICJ ruling and urge a halt to arms and aviation fuel for the regime","Foreign Minister Zin Mar Aung called the judgment a turning point.","DVB")
ev("2026-11-27","SAC",["Vietnam","Cambodia","Laos","Thailand"],"visit","Min Aung Hlaing attends the CLMV and ACMECS summits in Hanoi","His second trip to an ASEAN capital in two months, a week after the genocide ruling; analysts called the summits symbolic.","DVB")
ev("2026-11-29","INTL",["Thailand"],"sanction","Thailand to ban exports of chemicals used in Myanmar's rare earth mining","Follows a Thai probe into river pollution from mines across the border in Shan State.","DVB")
ev("2026-11-30","SAC",["China"],"statement","Junta suspends trade at a China border crossing as a dispute with Beijing deepens","The closure came less than two weeks after Min Aung Hlaing rejected Chinese efforts to reopen the trade corridor.","Myanmar Now")
ev("2026-12-01","INTL",["United Nations"],"conflict","UN 'appalled' as airstrikes kill more than 60 in a weekend after the genocide ruling","Strikes hit a school, a wedding and homes; Amnesty called for a Security Council referral to the ICC and a halt to jet fuel supplies.","Myanmar Now; Amnesty International")
ev("2026-12-02","INTL",["United Nations"],"multilateral","UN Credentials Committee defers again; Kyaw Moe Tun keeps Myanmar's seat","The regime had revoked his status in September and put forward its own candidate.","DVB")
ev("2026-12-03","SAC",["India"],"statement","Junta seeks Indian mediation with Chin forces while stepping up bombing of Chin State","It reportedly offered federalism and autonomy if Chin groups remain in Myanmar; fighters are sceptical.","Myanmar Now")
ev("2026-12-03","INTL",["China","United States"],"legal","China moves detained US scholar Min Zin to a criminal detention facility","Six months after his arrest in Yunnan, no charges have been disclosed, the State Department says.","DVB (Reuters); ISP-Myanmar")

# ---------------------------------------------------------------- v1.3: December 2026
ev("2026-12","INTL",["United Nations","China","United Kingdom"],"multilateral","UN Security Council meets on Myanmar after the genocide ruling; China backs the regime","The UK requested the meeting after the ICJ judgment and a wave of airstrikes.","Irrawaddy")
ev("2026-12-07","INTL",["Malaysia"],"aid","Malaysia begins a second round of sea repatriations; over 14,000 returned this year","1,450 people arrived in Yangon by sea on 12 December; Anwar defended ties with the regime as UNHCR and rights groups warned returns are unsafe.","Frontier Myanmar; DVB")
ev("2026-12-08","INTL",["United Nations"],"statement","UN human rights chief urges Myanmar to break the 'cycle of impunity' after the genocide ruling","","Frontier Myanmar")
ev("2026-12-08","INTL",["Thailand"],"legal","Thailand detains a senior Arakan Army officer; groups warn against handing him to the regime","Thailand's human rights commission warned of torture or enforced disappearance; the Thai prime minister denied reports of a prisoner swap.","RFA; Myanmar Now; Frontier Myanmar")
ev("2026-12-08","SAC",["Russia"],"arms","Junta adds new Russian tanks to its armoured corps","Russia remains the regime's main arms supplier.","Myanmar Now")
ev("2026-12-09","INTL",["Taiwan"],"arms","Amnesty and Justice For Myanmar urge Taiwan to stop machine-tool exports that feed the military's arms factories","The groups link Taiwanese CNC machine tools to weapons production.","Amnesty International; Irrawaddy")
ev("2026-12-10","SAC",["United Nations","Rohingya"],"statement","Regime rejects a UN Human Rights Council push to enforce the genocide ruling as 'propaganda'","The resolution addressed Rohingya rights and reparations; the regime demanded a Myanmar-led process.","Irrawaddy")
ev("2026-12-10","NUG",["India"],"statement","NUG warns Indian separatist groups not to fight alongside the junta","Follows clashes in which fighters allegedly from a Meitei militia were killed in military uniforms.","Myanmar Now")
ev("2026-12-11","SAC",["Thailand"],"statement","Junta steps up seizures of 'illegal' imports from Thailand as relations sour","Traders expect worse shortages and inflation.","Irrawaddy")
ev("2026-12-11","INTL",["Thailand"],"legal","Thailand accused of 'transnational repression' over the detention of a Myanmar migrant leader","","DVB")
ev("2026-12-11","INTL",["United Nations"],"statement","UN reports opium poppy cultivation at a 21-year high","UNODC puts cultivation up 9% to 58,100 hectares, driven by conflict, poverty and displacement.","DVB; Irrawaddy; Myanmar Now")
ev("2026-12-12","INTL",["China"],"legal","478 Chinese scam workers arrested in Myawaddy are repatriated to China","They were detained in the junta's 27 November raid; over 800 Thai nationals were moved to four prisons.","Karen News")

# ---------------------------------------------------------------- v1.4: December 2026
ev("2026-12-10","SAC",["Vietnam"],"arms","Vietnam hosts a junta weapons pavilion at its Hanoi defence expo","Justice For Myanmar condemned Hanoi and the Western states that exhibited alongside the sanctioned arms directorate; Taiwan's trade agency has agreed to review export controls on Myanmar.","DVB")
ev("2026-12-12","INTL",["Denmark"],"statement","Denmark holds a farewell reception as its Yangon embassy prepares to close at the end of December","The embassy in Bangkok will cover Myanmar from 1 January 2027; Danish-funded programmes continue.","DVB")
ev("2026-12-14","INTL",["United Nations","Rohingya"],"legal","UN investigators warn of a surge in online hate speech against the Rohingya since the genocide ruling","The IIMM asked social media companies to preserve posts inciting violence as possible evidence.","DVB; Irrawaddy")
ev("2026-12-15","INTL",["United States","Laos"],"sanction","US sanctions a Laos-based internet provider serving a Myanmar scam compound and charges its Chinese owner","Treasury listed Laos Mobile and the Justice Department charged Wu Huagang over services to the Tai Chang compound.","Myanmar Now; Irrawaddy")
ev("2026-12-15","INTL",["Thailand"],"statement","Thailand asks the regime to show leniency to 827 Thais detained in the Myawaddy scam raids","Foreign Minister Sihasak said he would raise the cases with regime Vice-President Nyo Saw in Bangkok.","DVB")
ev("2026-12-15","SAC",["China"],"statement","Min Aung Hlaing presses for reopened China border trade ahead of a Chinese trade expo in Naypyitaw","DVB counts 18 of 21 China border gates outside the military's direct control, so expo goods arrived by sea.","DVB; Irrawaddy")
ev("2026-12-15","INTL",["Japan"],"aid","Investigation links Japanese-funded bridge projects abroad to a steel plant part-owned by the regime","DVB found steel for bridges in India, the Philippines and elsewhere came from a JFE joint venture 40% held by the junta's construction ministry.","DVB")
ev("2026-12-16","INTL",["European Union","Rohingya"],"statement","European Parliament calls for wider EU sanctions after the genocide ruling","The non-binding resolution passed 464–42 and urged more Rohingya aid delivered directly to communities.","Irrawaddy")
ev("2026-12-17","SAC",["Malaysia"],"aid","Rakhine and Chin deportees from Malaysia held by the military on return, families say","They remain at four sites in Yangon pending recommendation letters from ward administrators.","DVB")
ev("2026-12-17","SAC",["Thailand"],"legal","Myanmar court jails 18 Thai nationals for 27 years over scams","They were among 22 Thais arrested after a 27 November raid on a Tachileik scam compound.","Irrawaddy")
ev("2026-12-17","SAC",["Thailand"],"meeting","Regime Vice-President Nyo Saw and Thailand's foreign minister agree to deepen action on scam networks","He was in Bangkok for Queen Sirikit's cremation; the regime has not agreed to suspend the mining blamed for arsenic in the Kok and Sai rivers.","The Nation")
ev("2026-12-18","SAC",["ICJ", "Rohingya"],"legal","Regime committee to review the ICJ genocide ruling holds its first meeting","The 15-member body is chaired by President's Office minister Tin Aung San; analysts expect it to shield the military rather than comply.","Irrawaddy")
ev("2026-12-19","SAC",["China"],"multilateral","Regime joins the first plenary of China's World AI Cooperation Organization","Digital minister Tun Aung led the delegation to Shanghai; Myanmar was a founding member in July.","Irrawaddy")
ev("2026-12-21","INTL",["United States", "Japan"],"legal","Alleged Myawaddy scam boss 'OK Brother' extradited from Japan to the US","Chinese national Su Yuanmiao faces wire fraud and money-laundering conspiracy charges over crypto scam compounds in Myanmar.","Irrawaddy; Myanmar Now")
ev("2026-12-22","SAC",["China"],"meeting","China's ambassador meets Min Aung Hlaing as the regime keeps blocking Chinese cargo","Ma Jia had hailed a 'new journey' in trade two days earlier; traders say goods entering through crossings held by ethnic armed groups are still being seized.","Irrawaddy")
ev("2026-12-22","SAC",["China", "Laos", "Thailand"],"multilateral","China, Myanmar, Laos and Thailand approve a new five-year plan for joint Mekong patrols","Their 172nd joint patrol left Yunnan the next day; the mechanism dates from the 2011 killing of 13 Chinese sailors.","Irrawaddy")
ev("2026-12-22","INTL",["Thailand", "China"],"statement","Thailand brings in China over cross-border river pollution after the junta fails to act","Thai officials hosted junta and Chinese representatives at water testing in Chiang Rai and met each side separately.","Myanmar Now")
ev("2026-12-24","SAC",["China"],"visit","Min Aung Hlaing to attend the Lancang-Mekong leaders' meeting in Guilin, his second China trip of 2026","China's foreign ministry announced the 27–29 December trip, made as border trade disputes persist and before the regime's peace conference planned for 5–9 February.","Irrawaddy; Myanmar Now; DVB")

# ---------------------------------------------------------------- country positions (as of Sep 2026)
# sac / nug: 0 none · 1 working-level or informal · 2 ministerial or official · 3 head of state/government
P = [
 {"c":"China","sac":3,"nug":1,"sanc":False,"arms":True,"trend":"deepening, with friction",
  "pos":"Stability and border interests first. Brokered the 2024–25 northern ceasefires, pressed MNDAA and TNLA to the table, hosted Min Aung Hlaing twice in 2025 and backed the election. Enforces its border by force when needed (Laiza, Sep 2026). Late 2026 brought friction: the junta closed a border crossing after rejecting Chinese terms for reopening the trade corridor. At the UN Security Council meeting after the genocide ruling it again shielded the regime. In mid-December Min Aung Hlaing pressed for border trade to reopen as a Chinese trade expo opened in Naypyitaw, though most crossings are outside the military's control. Later that month its ambassador met him while cargo from crossings held by ethnic armed groups stayed blocked, and he travelled to Guilin for the Lancang-Mekong summit."},
 {"c":"Russia","sac":3,"nug":0,"sanc":False,"arms":True,"trend":"deepening",
  "pos":"Closest partner: arms, aviation, nuclear SMR deal (2025), Dawei port. Putin–Min Aung Hlaing meetings in 2022, 2025 (twice)."},
 {"c":"Thailand","sac":3,"nug":1,"sanc":False,"arms":False,"trend":"normalising",
  "pos":"Border security, migrants and trade drive policy. Ran a parallel informal track from Dec 2022, opened the Mae Sot corridor (2024), hosted BIMSTEC with Min Aung Hlaing (2025). Quiet contacts with EROs and the NUG. December 2026: detained a senior Arakan Army officer and a migrant leader, drawing warnings from rights groups, while the junta cracked down on imports from Thailand. Bangkok also asked the regime for leniency for 827 Thais detained in the Myawaddy scam raids. A Myanmar court then jailed 18 Thais for 27 years, and Bangkok turned to China over polluted border rivers."},
 {"c":"India","sac":3,"nug":1,"sanc":False,"arms":True,"trend":"normalising",
  "pos":"Act East, Kaladan project and Manipur–Chin border security. Modi met Min Aung Hlaing at BIMSTEC (2025); observers sent to the election. Working-level contact with the Arakan Army and Chin groups. Late 2026: mass pushbacks of refugees to Sagaing, while the junta sought Indian mediation with Chin forces."},
 {"c":"Bangladesh","sac":2,"nug":0,"sanc":False,"arms":False,"trend":"pragmatic",
  "pos":"Rohingya return is the single lens. Yunus met Min Aung Hlaing (2025); Dhaka also deals de facto with the Arakan Army, which holds the border."},
 {"c":"ASEAN","sac":2,"nug":2,"sanc":False,"arms":False,"trend":"holding, under strain",
  "pos":"Five-Point Consensus plus leader-level exclusion since Oct 2021. Envoys meet the junta each year; Indonesia and Malaysia have also engaged the NUG. The 2026 'elected' government tests whether exclusion holds. November 2026: the Manila summit kept the bar on Myanmar's leader and foreign minister, with a gradual return tied to progress."},
 {"c":"Malaysia","sac":3,"nug":2,"sanc":False,"arms":False,"trend":"normalising",
  "pos":"As 2025 chair Anwar met both Min Aung Hlaing and the NUG. In 2026 began repatriating Myanmar nationals and sought Rohingya return talks. In October 2026 Anwar hosted Min Aung Hlaing and pledged to work toward Myanmar's full ASEAN reintegration. By December 2026 more than 14,000 people had been returned, including by sea, and Anwar publicly defended his ties with the regime. Some Rakhine and Chin deportees were reported held by the military on arrival."},
 {"c":"Indonesia","sac":1,"nug":2,"sanc":False,"arms":False,"trend":"steady",
  "pos":"Architect of inclusive 'quiet diplomacy' in 2023, engaging the NUG and EROs. Keeps the junta at arm's length."},
 {"c":"Cambodia","sac":3,"nug":0,"sanc":False,"arms":False,"trend":"steady",
  "pos":"Hun Sen's 2022 visit broke ASEAN's line; Phnom Penh consistently favours re-engagement."},
 {"c":"Laos","sac":2,"nug":0,"sanc":False,"arms":False,"trend":"steady","pos":"2024 chair; envoy met Min Aung Hlaing; leans to engagement."},
 {"c":"Vietnam","sac":3,"nug":0,"sanc":False,"arms":False,"trend":"steady","pos":"Non-interference; attends Thai-led informal tracks. Hosted Min Aung Hlaing at the CLMV and ACMECS summits in Hanoi in November 2026. In December its Hanoi defence expo hosted a pavilion of the junta's sanctioned arms directorate."},
 {"c":"Singapore","sac":1,"nug":0,"sanc":False,"arms":False,"trend":"steady","pos":"Upholds exclusion; tightened banking that had channelled arms purchases (2023)."},
 {"c":"Philippines","sac":1,"nug":0,"sanc":False,"arms":False,"trend":"watch","pos":"2026 chair in Myanmar's place; will decide how ASEAN treats the post-election government."},
 {"c":"Japan","sac":2,"nug":1,"sanc":False,"arms":False,"trend":"steady",
  "pos":"No sanctions but new ODA frozen. Keeps channels to the junta (Sasakawa mediation) and to EROs; Diet caucus hosts NUG visits. A December 2026 DVB investigation tied Japanese-funded bridges abroad to a steel venture part-owned by the regime's construction ministry."},
 {"c":"South Korea","sac":1,"nug":2,"sanc":False,"arms":False,"trend":"steady","pos":"Hosts an NUG representative office; suspended defence exchanges in 2021."},
 {"c":"United States","sac":2,"nug":2,"sanc":True,"arms":False,"trend":"re-engaging",
  "pos":"Broadest sanctions programme (2021–24) and the BURMA Act. Since 2025: aid freeze, RFA/VOA cuts, selective delistings, tariff-driven correspondence with the junta, and the Min Zin detention case with China. Since September 2026: direct talks with the junta and a new interests-first strategy. In December it sanctioned a Laos-based internet provider serving a Myanmar scam compound."},
 {"c":"European Union","sac":0,"nug":2,"sanc":True,"arms":False,"trend":"steady",
  "pos":"Multiple sanctions rounds including jet fuel and arms-procurement networks; Parliament resolutions back the NUG; funds cross-border aid. After the genocide ruling the Parliament called for wider sanctions and direct aid to the Rohingya (December 2026)."},
 {"c":"United Kingdom","sac":0,"nug":2,"sanc":True,"arms":False,"trend":"hardening","pos":"UNSC penholder on Myanmar; steady sanctions; hosts an NUG office; ICJ intervener. After the ICJ genocide ruling it expelled the defence attaché, sanctioned five officers and began work on a jet fuel export ban."},
 {"c":"Australia","sac":0,"nug":2,"sanc":True,"arms":False,"trend":"steady","pos":"First sanctions Feb 2023; hosts NUG office in Canberra."},
 {"c":"Canada","sac":0,"nug":2,"sanc":True,"arms":False,"trend":"steady","pos":"Coordinated sanctions with US/UK; leads ICJ intervention group."},
 {"c":"Norway","sac":0,"nug":1,"sanc":False,"arms":False,"trend":"watch","pos":"Peace-process legacy donor; Telenor probe opened Sep 2026."},
 {"c":"Belarus","sac":3,"nug":0,"sanc":False,"arms":True,"trend":"steady","pos":"Sole vote against the 2021 UNGA resolution; arms and election observers."},
 {"c":"United Nations","sac":1,"nug":2,"sanc":False,"arms":False,"trend":"accountability reopened",
  "pos":"Kyaw Moe Tun keeps Myanmar's seat by annual deferral. Resolution 2669 (2022) was the high point; Special Envoy Bishop and Special Rapporteur Currie now focus on Rohingya return conditions and airstrikes. The ICJ ruled in November 2026 that Myanmar committed genocide; the Credentials Committee again left the seat with Kyaw Moe Tun. In December the UN rights chief urged an end to impunity and the Human Rights Council pressed for the ruling to be enforced; the regime called it propaganda."},
]

TRENDS = [
 {"h":"The junta's diplomatic map has widened since 2024","p":"From 2021 to 2023 Min Aung Hlaing's only hosts were Russia, Belarus and Cambodia, and ASEAN kept him out of its summits. China's decision to broker the northern ceasefires (Dec 2023) opened the door: Wang Yi in Naypyitaw (Aug 2024), Kunming (Nov 2024), two Xi meetings in 2025. Disaster diplomacy after the March 2025 earthquake produced the BIMSTEC breakthrough in Bangkok, the first Modi meeting and the first ASEAN-chair meeting. The 2025–26 election gives neighbours a pretext to normalise further. In December 2026 Min Aung Hlaing left for his second China trip of the year, the Lancang-Mekong summit in Guilin."},
 {"h":"ASEAN's exclusion formula is eroding rather than breaking","p":"The non-political-representative rule has held at every summit since October 2021, but the substance moved elsewhere: Thailand's informal ministerial track (from Dec 2022), the Mae Sot corridor, Malaysia's dual engagement, and the Philippine chair's 2026 review. Watch whether the post-election government is seated at the 2026 summits. In October 2026 Anwar hosted Min Aung Hlaing in Putrajaya and pledged to work toward Myanmar's full reintegration, and Thailand is lobbying to restore its seat before the next summit. The Manila summit (15–17 November) held the line: Myanmar's leader and foreign minister stayed barred, with a gradual return promised only for sustained progress, and Min Aung Hlaing called the treatment unfair."},
 {"h":"The NUG won legislatures, not governments","p":"Parliamentary recognitions (French Senate, European Parliament, US BURMA Act), a dozen representative offices and a retained UN seat are real assets, but no state has recognised the NUG and only Indonesia and Malaysia have engaged it at leader or ministerial level. As the war became EAO-led (Arakan Army, KIA, TNLA), foreign capitals increasingly deal with armed groups directly, and the NUG only began serious China outreach in 2026."},
 {"h":"China has become the arbiter of the north","p":"Beijing's tools are visible in sequence: Kunming talks, the Haigeng ceasefire, detaining MNDAA's leader, closing border gates, forcing the Lashio handover, and now steering MNDAA into the junta's legislature (Sep 2026), while firing warning shots to keep the war away from its border at Laiza."},
 {"h":"Sanctions plateaued in 2024 and the US pulled back in 2025","p":"Coordinated US–UK–EU–Canada–Australia rounds targeted conglomerates, state banks, jet fuel and arms brokers through 2024. Since January 2025 the United States has cut aid and Burmese-language media, delisted some junta-linked businessmen and exchanged letters with Min Aung Hlaing over tariffs; the regime now openly asks Washington for relief. The EU and UK keep listing, and accountability advances slowly through the ICJ merits phase, the ICC warrant request, Argentina's warrants and Norway's Telenor probe. Since September 2026 Washington has gone further: direct talks with Min Aung Hlaing's government, another delisting, and a strategy that puts scam centres, rare earths and a detained American ahead of democracy. The ICJ's 19 November ruling that Myanmar committed genocide reopened the accountability track: Britain expelled the defence attaché, sanctioned five officers and is preparing a jet fuel ban, while the regime said it would not fully comply. In December the European Parliament called for wider EU sanctions, while US measures stayed focused on scam-centre infrastructure. Japan extradited an alleged Myawaddy scam boss to the United States the same month."},
 {"h":"Humanitarian policy is now border policy","p":"Conscription (2024) turned Thailand and Malaysia into the main pressure valves; both are shifting from tolerance to returns (Malaysia's 2026 programme). Bangladesh deals with the Arakan Army as the de facto authority on its frontier. Aid funding collapsed after the US freeze just as airstrike casualties reached post-coup highs. By late 2026 returns were running on three borders at once: over 12,000 deportations from Malaysia since January, some 15,000 people pushed back from India, and a growing identity-document standoff in Thailand. In December Malaysia began sea repatriations as its total passed 14,000, and Thailand detained a senior Arakan Army officer and a Myanmar migrant leader. Some Rakhine and Chin deportees from Malaysia were held by the military on arrival."},
]


# ---------------------------------------------------------------- geography for the map stories
NPT = [96.13, 19.75]  # Naypyitaw
GEO = {
 "capital": {"name": "Naypyitaw", "ll": NPT},
 # Min Aung Hlaing's trips abroad (as head of the junta, then president)
 "trips": [
  {"d":"2021-04","city":"Jakarta","ll":[106.85,-6.21],"what":"ASEAN Leaders' Meeting; Five-Point Consensus"},
  {"d":"2021-06","city":"Moscow","ll":[37.62,55.75],"what":"Moscow security conference; no Putin meeting"},
  {"d":"2022-07","city":"Moscow","ll":[37.62,55.75],"what":"Rosatom and defence-industry visit"},
  {"d":"2022-09","city":"Vladivostok","ll":[131.89,43.12],"what":"Eastern Economic Forum; first meeting with Putin"},
  {"d":"2024-11","city":"Kunming","ll":[102.71,25.04],"what":"GMS summit; meets Premier Li Qiang"},
  {"d":"2025-03","city":"Moscow","ll":[37.62,55.75],"what":"Putin meeting; nuclear SMR agreement"},
  {"d":"2025-03","city":"Minsk","ll":[27.56,53.9],"what":"Visit to Belarus after Moscow"},
  {"d":"2025-04","city":"Bangkok","ll":[100.5,13.75],"what":"BIMSTEC summit; meets Modi, Paetongtarn, Yunus, Anwar"},
  {"d":"2025-05","city":"Moscow","ll":[37.62,55.75],"what":"Victory Day parade; first meeting with Xi Jinping"},
  {"d":"2025-08","city":"Tianjin & Beijing","ll":[116.4,39.9],"what":"SCO summit and 3 September parade; meets Xi and Putin"},
  {"d":"2026-10","city":"Putrajaya","ll":[101.69,2.93],"what":"Official visit; Anwar pledges to work toward full ASEAN reintegration"},
  {"d":"2026-11","city":"Hanoi","ll":[105.85,21.03],"what":"CLMV and ACMECS summits, a week after the ICJ genocide ruling"},
 ],
 # Senior foreign visitors received in Naypyitaw
 "visitors": [
  {"d":"2022-01","who":"Hun Sen, Cambodian PM","from":"Phnom Penh","ll":[104.92,11.56]},
  {"d":"2022-03","who":"Prak Sokhonn, ASEAN Special Envoy","from":"Phnom Penh","ll":[104.92,11.56]},
  {"d":"2022-08","who":"Sergei Lavrov, Russian FM","from":"Moscow","ll":[37.62,55.75]},
  {"d":"2023-07","who":"Don Pramudwinai, Thai FM (also met Suu Kyi)","from":"Bangkok","ll":[100.5,13.75]},
  {"d":"2024-01","who":"Alounkeo Kittikhoun, ASEAN Special Envoy","from":"Vientiane","ll":[102.63,17.97]},
  {"d":"2024-08","who":"Wang Yi, Chinese FM","from":"Beijing","ll":[116.4,39.9]},
  {"d":"2025","who":"Othman Hashim, ASEAN Special Envoy","from":"Kuala Lumpur","ll":[101.69,3.14]},
 ],
 # NUG's external network
 "nug": [
  {"city":"Washington","ll":[-77.04,38.9],"type":"office","what":"Representative office; State Department channel; BURMA Act"},
  {"city":"New York","ll":[-74.0,40.71],"type":"engagement","what":"Kyaw Moe Tun holds Myanmar's UN seat"},
  {"city":"Prague","ll":[14.42,50.09],"type":"office","what":"First European representative office (2022)"},
  {"city":"Paris","ll":[2.35,48.86],"type":"office","what":"Office; French Senate recognition (2021)"},
  {"city":"London","ll":[-0.13,51.51],"type":"office","what":"Office; UK is UNSC penholder on Myanmar"},
  {"city":"Brussels","ll":[4.35,50.85],"type":"engagement","what":"European Parliament resolutions backing the NUG"},
  {"city":"Oslo","ll":[10.75,59.91],"type":"office","what":"Representative office"},
  {"city":"Canberra","ll":[149.13,-35.28],"type":"office","what":"Representative office; Australian sanctions since 2023"},
  {"city":"Seoul","ll":[126.98,37.57],"type":"office","what":"Representative office"},
  {"city":"Tokyo","ll":[139.69,35.69],"type":"engagement","what":"Diet caucus meetings with NUG ministers"},
  {"city":"Jakarta","ll":[106.85,-6.21],"type":"engagement","what":"Indonesia's inclusive quiet diplomacy (2023)"},
  {"city":"Kuala Lumpur","ll":[101.69,3.14],"type":"engagement","what":"Anwar Ibrahim video call with NUG (Apr 2025)"},
 ],
 # Border geography: the places where foreign policy is made on the ground.
 # s = border stability, Sep 2026: 0 stable · 1 tense · 2 contested · 3 active conflict
 "border": [
  {"n":1,"s":3,"name":"Laiza","ll":[97.9,24.72],"what":"KIA headquarters on the Chinese border. Chinese troops fired warning shots at approaching junta aircraft (Sep 2026)."},
  {"n":2,"s":1,"name":"Muse – Ruili","ll":[97.9,24.0],"what":"Main China trade gate. Beijing opens and closes it to discipline both the junta and the northern EAOs."},
  {"n":3,"s":1,"name":"Lashio","ll":[97.75,22.95],"what":"Taken by the MNDAA in Aug 2024, returned to the junta in Apr 2025 under Chinese pressure."},
  {"n":4,"s":0,"name":"Kunming","ll":[102.71,25.04],"what":"Venue of every China-brokered round: Dec 2023, Haigeng Jan 2024, MNDAA ceasefire Jan 2025."},
  {"n":5,"s":2,"name":"Kyaukphyu","ll":[93.55,19.43],"what":"China's deep-sea port and pipeline terminus; surrounded by Arakan Army territory."},
  {"n":6,"s":2,"name":"Sittwe","ll":[92.9,20.15],"what":"India's Kaladan port project; last junta foothold on the Rakhine coast."},
  {"n":7,"s":3,"name":"Kyauktaw","ll":[93.5,20.85],"what":"Airstrikes on a market and bridge killed at least 49 (28 Sep 2026), the deadliest attack on civilians since 2023."},
  {"n":8,"s":1,"name":"Cox's Bazar","ll":[92.0,21.43],"what":"About a million Rohingya refugees; Bangladesh now deals with the Arakan Army across the Naf river."},
  {"n":9,"s":1,"name":"Mizoram border","ll":[93.3,23.45],"what":"Chin refugees in India; New Delhi plans fencing and scrapped free movement."},
  {"n":10,"s":2,"name":"Mae Sot – Myawaddy","ll":[98.55,16.7],"what":"Thailand's humanitarian corridor (2024), scam-compound crackdowns and the KNU front."},
  {"n":11,"s":0,"name":"Tachileik – Mae Sai","ll":[99.88,20.45],"what":"Rare-earth mining pollution flowing into Thailand's Kok and Sai rivers."},
  {"n":12,"s":1,"name":"Dawei","ll":[98.2,14.08],"what":"Russian-backed port plans; Sep 2026 floods killed at least 13 in resistance-held areas."},
 ],
 # World stance classes for the choropleth. Class ids: junta, hedge, distance, sanction
 "stance": {
  "junta": ["Russia","Belarus","Cambodia","Laos","Vietnam","Bangladesh"],
  "hedge": ["China","India","Thailand","Japan","Malaysia","Pakistan","Sri Lanka","Nepal","Bhutan","Brunei","Philippines","Singapore"],
  "distance": ["Indonesia","South Korea","Norway","Switzerland","New Zealand","Timor-Leste"],
  "sanction": ["United States of America","United Kingdom","Canada","Australia","Austria","Belgium","Bulgaria","Croatia","Cyprus","Czechia","Denmark","Estonia","Finland","France","Germany","Greece","Hungary","Ireland","Italy","Latvia","Lithuania","Luxembourg","Malta","Netherlands","Poland","Portugal","Romania","Slovakia","Slovenia","Spain","Sweden"],
 },
 "stability_labels": ["Stable: no fighting, functioning crossings","Tense: ceasefire or standoff, closures and pressure","Contested: control disputed, intermittent clashes","Active conflict: fighting or airstrikes in the past month"],
 "stance_labels": {
  "junta": "Aligned with the junta (leader-level ties, no NUG contact)",
  "hedge": "Engages the junta but hedges (working contacts with the NUG or EROs)",
  "distance": "Keeps the junta at arm's length; engages the NUG",
  "sanction": "Sanctions the junta; supports the NUG politically",
 },
}

out = {"as_of":"2026-12-26","events":sorted(E,key=lambda e:e["d"]),"positions":P,"trends":TRENDS,"geo":GEO,
       "note":"Curated from public reporting through September 2026. Dates given to the month where the day is not firmly established. Verify against the cited source before quoting."}
dst = sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),"..","data","diplomacy.json")
json.dump(out, open(dst,"w"), ensure_ascii=False, indent=1)
print(len(E),"events,",len(P),"positions ->",dst)
