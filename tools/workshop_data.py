#!/usr/bin/env python3
"""Workshop layer for the Spring Revolution Foreign Affairs Monitor.
Emits data/workshop.json: actor playbooks, a forward diplomatic calendar, scenarios,
discussion prompts and an instruments glossary. Analysis, not reporting: edit freely."""
import json, os, sys

PLAYBOOKS = [
 {"actor":"China","wants":"A quiet border, working trade gates, protection for pipelines, Kyaukphyu and its citizens, an end to scam compounds, and no Western-aligned government in Naypyitaw.","fears":"State collapse next to Yunnan, EAOs it cannot control, a US role in the peace process, and rare-earth or scam fallout at home.",
  "doors":["Yunnan provincial and Ruili-level officials (trade, border)","Special Envoy for Asian Affairs channel used with the northern EAOs","Party-to-party and think-tank tracks (CICIR, Yunnan Academy)","Chinese business associations exposed in resistance-held areas"],
  "asks":["Guarantee that ceasefire brokering includes civilian protection and aid access, not only trade","Pressure on airstrikes near the border and on IDP sites","Acceptance that de facto authorities (KIA, AA, TNLA, NUG-aligned administrations) are the counterpart for border governance","No recognition of the election outcome as settling legitimacy"],
  "moved":"Scam-centre arrests and Operation 1027 showed Beijing acts when its own interests are hit, not on human-rights grounds. Delivering on Chinese security concerns in liberated areas has bought space; rhetoric has not."},
 {"actor":"Thailand","wants":"Stable borders, controlled migration, trade through Mae Sot and Tachileik, scam compounds shut, and a seat at the table as the ASEAN member most affected.","fears":"Mass displacement into Tak and Mae Hong Son, spillover fighting, being bypassed by China, and domestic politics turning on migrants.",
  "doors":["National Security Council and Army Region 3 (border governance)","Ministry of Foreign Affairs' informal-consultation track","Provincial governors and hospitals in Tak, Chiang Rai, Mae Hong Son","Thai civil society, universities and the Mae Sot NGO ecosystem"],
  "asks":["Formal cross-border humanitarian access in partnership with local administrations, not only via Naypyitaw","Protection and documentation for CDM staff, students and journalists","Consistent treatment of EAO and NUG representatives as interlocutors on border management","Push inside ASEAN for inclusive dialogue rather than election-based normalisation"],
  "moved":"The 2024 corridor followed Myawaddy's fall and provincial pressure; Bangkok adjusts when the border situation forces it. Border-province partnerships and evidence on scam networks have been more effective than appeals in Bangkok."},
 {"actor":"India","wants":"Security in Manipur and Mizoram, the Kaladan corridor and Sittwe port, countering China, and no refugee influx it cannot manage.","fears":"Chinese consolidation in Rakhine and the north, insurgent sanctuaries in Chin and Sagaing, and Rohingya movements into the northeast.",
  "doors":["Ministry of External Affairs' Bangladesh-Myanmar division","State governments of Mizoram and Manipur (very different attitudes)","Security establishment engaging the Arakan Army and Chin groups on Kaladan","Parliamentary and think-tank circles (ORF, IDSA, Carnegie India)"],
  "asks":["Recognise Chin and Arakan authorities as practical partners for the Kaladan project and border trade","Protect Chin refugees and stop deportations and fencing that split communities","Condition election-related engagement on humanitarian access","Use BIMSTEC and Quad settings to keep Myanmar on the agenda"],
  "moved":"Delhi engages whoever controls the ground next to its projects; the Arakan Army's hold on the Kaladan route did more to open Indian channels than any advocacy. Mizoram's state government has been a steadier ally than the centre."},
 {"actor":"ASEAN and its 2026–27 chairs","wants":"Face-saving management of a member it cannot fix, ASEAN centrality, and an end to Myanmar blocking other agendas.","fears":"Splitting the bloc, being sidelined by China and Thailand's bilateral tracks, and being blamed for legitimising a sham election.",
  "doors":["Chair's Special Envoy office (Philippines 2026, Singapore 2027)","AHA Centre and ASEAN humanitarian mechanisms","ASEAN Inter-Parliamentary Assembly and APHR","Indonesia and Malaysia as the members that have met the NUG"],
  "asks":["Keep the non-political-representative rule until an inclusive dialogue is under way","Direct engagement with the NUG, NUCC and EROs by the Special Envoy, in public","Humanitarian delivery through local and cross-border partners, not only the Myanmar Red Cross","Benchmarks for the Five-Point Consensus, with consequences"],
  "moved":"ASEAN moved when a chair chose to (Indonesia 2023, Malaysia 2025) and stalled otherwise. Working the chair a year ahead, through its parliament and think tanks, has mattered more than summit-week statements."},
 {"actor":"United States","wants":"Under the current administration: deals with China and on trade, counter-narcotics and scam-centre action, release of detained Americans, and lower foreign-aid costs.","fears":"Being drawn into another conflict, Chinese dominance of Myanmar, and criticism from Congress for abandoning a democracy commitment.",
  "doors":["Congress: BURMA Act sponsors, House and Senate foreign affairs committees, the Burma Caucus","State Department's Burma desk and Counselor's office","Treasury (OFAC) for sanctions evidence","US think tanks and the diaspora advocacy network"],
  "asks":["Hold the sanctions architecture: no further delistings without conditions, jet fuel enforcement","Fund cross-border humanitarian and CDM programmes through the BURMA Act authorisation","Public non-recognition of the election result","Use the China relationship to press for civilian protection, not to trade Myanmar away"],
  "moved":"Congressional action (the BURMA Act) outlasted executive attention; documented evidence on arms and fuel produced designations. In 2025–26, direct interest cases (detained citizens, scams targeting Americans) got attention faster than democracy arguments."},
 {"actor":"European Union and member states","wants":"A principled, low-cost position: sanctions, aid, accountability support, and Myanmar off the front page.","fears":"Irrelevance in Asia, migration and scam crime links, and sanctions being undermined by Asian partners.",
  "doors":["EEAS Asia-Pacific and the EU Special Envoy network","European Parliament (resolutions, the Myanmar delegation)","Member states with history: Czechia, France, Germany, the Nordics","EU-ASEAN dialogue and the Global Gateway agenda"],
  "asks":["New sanctions rounds on aviation fuel, arms brokers and the revenue base of the post-election government","Funding for local and cross-border humanitarian delivery and CDM education","Support to IIMM, ICJ interventions and universal-jurisdiction cases","Use EU-ASEAN forums to counter normalisation"],
  "moved":"Sanctions rounds followed detailed supply-chain evidence from JFM, Amnesty and the UN Special Rapporteur. Parliamentary champions kept Myanmar visible between crises."},
 {"actor":"Japan","wants":"Its historic mediation role, investment protection (Thilawa, Yangon projects), and hedging China.","fears":"Losing influence to China, being seen as complicit if it re-engages, and criticism from its own Diet.",
  "doors":["Nippon Foundation and the Sasakawa channel to EAOs and the junta","Diet members' caucus that meets NUG ministers","MOFA Southeast Asia division","Japanese business federations with Myanmar exposure"],
  "asks":["Keep ODA frozen for the post-election government","Fund education and health through non-junta channels","Use the Sasakawa channel to press for civilian protection agreements, not only ceasefires","Public positions in ASEAN-Japan settings"],
  "moved":"Japan follows ASEAN cover and business interests; it shifted on ODA when reputational costs rose. Diet engagement has been the most reliable door."},
 {"actor":"Bangladesh","wants":"Repatriation of Rohingya, border security, and management of the Arakan Army as the new neighbour.","fears":"Permanent camps, renewed influx from Rakhine, and being squeezed between Naypyitaw and the AA.",
  "doors":["Ministry of Foreign Affairs Myanmar wing","Border Guard Bangladesh and the Cox's Bazar administration","Bangladeshi think tanks and universities","UN and donor humanitarian coordination in Cox's Bazar"],
  "asks":["A repatriation framework negotiated with whoever controls northern Rakhine, with Rohingya participation","No returns while airstrikes and AA-Rohingya tensions continue","Joint pressure on the junta over Kyauktaw-type attacks near the border"],
  "moved":"Dhaka's dealings with the Arakan Army show it will engage de facto authorities when the ground demands it; NUG commitments on Rohingya citizenship are still the credential Dhaka asks about."},
 {"actor":"United Nations system","wants":"Access, funding, and a political process to attach itself to; institutionally, avoiding another Rwanda-type failure of attention.","fears":"Being used by the junta for legitimacy, aid diversion, and donor collapse.",
  "doors":["Special Envoy Julie Bishop's office","Special Rapporteur Kelley Currie and the Human Rights Council","IIMM (evidence) and OCHA (access)","Credentials Committee and the UK as Security Council penholder"],
  "asks":["Keep Kyaw Moe Tun's seat by deferral until an inclusive process exists","Special Envoy engagement with the NUG, NUCC and EROs on a par with the junta","OCHA operational partnerships with local and cross-border actors","Security Council follow-up to Resolution 2669 and a briefing on airstrikes"],
  "moved":"The 2022 resolution came when the UK pushed and China chose not to veto; the seat has been kept by member-state coalitions each December. The UN follows member states, so the asks belong in capitals."},
 {"actor":"Russia and Belarus","wants":"Arms sales, a friendly vote, nuclear and port projects, and a partner outside Western sanctions.","fears":"Little; Myanmar is low-cost for Moscow.",
  "doors":["Few for the resistance; relevant mostly as targets for third-country sanctions on arms and jet fuel"],
  "asks":["Third-country action against Russian-linked aviation-fuel and arms deliveries","Documentation of Russian-supplied aircraft in civilian-casualty incidents for accountability files"],
  "moved":"Not movable; treat as a constraint and a documentation target."},
]

CALENDAR = [
 {"when":"Mid-Nov 2026","what":"ASEAN Summit in Manila under the Philippine chair","why":"First summit since Anwar's pledge on reintegration and Thailand's push to restore Myanmar's seat; watch who represents Myanmar.","tbc":True},
 {"when":"19 Nov 2026","what":"ICJ judgment in The Gambia v. Myanmar","why":"Final ruling on whether Myanmar committed genocide against the Rohingya; a binding judgment that states will be asked to act on.","tbc":False},
 {"when":"Nov 2026","what":"UN General Assembly Third Committee resolution on Myanmar","why":"Annual text; language on the election and on Rohingya return conditions is negotiated in October.","tbc":False},
 {"when":"Nov–Dec 2026","what":"UN Credentials Committee report","why":"Decides whether Kyaw Moe Tun keeps the seat for another year; needs a member-state coalition lined up beforehand.","tbc":False},
 {"when":"Dec 2026","what":"Anniversary of the first election phase (28 Dec)","why":"Junta will market one year of the 'elected' government; a moment for coordinated non-recognition statements.","tbc":False},
 {"when":"Jan 2027","what":"ASEAN Foreign Ministers' Retreat; Singapore prepares its 2027 chair year","why":"Envoy mandate and Myanmar approach for the next year are set here.","tbc":True},
 {"when":"1 Feb 2027","what":"Sixth anniversary of the coup","why":"Traditional date for coordinated Western sanctions and statements; the last round without a fresh package would signal fatigue.","tbc":False},
 {"when":"Feb–Mar 2027","what":"UN Human Rights Council 60th session","why":"Special Rapporteur's report and the annual Myanmar resolution; IIMM briefing.","tbc":False},
 {"when":"4 Apr 2027","what":"Junta by-elections in 55 constituencies","why":"Extends the election to recently retaken towns; another test of whether neighbours treat the process as legitimate.","tbc":False},
 {"when":"By 30 Apr 2027","what":"EU renewal of Myanmar restrictive measures","why":"Annual decision; the moment to propose new listings (fuel, arms, post-election revenue).","tbc":False},
 {"when":"Apr 2027","what":"Second anniversary of the Sagaing earthquake and BIMSTEC follow-up","why":"Disaster diplomacy gave the junta its 2025 openings; humanitarian access record is the counter-narrative.","tbc":True},
 {"when":"Jun–Jul 2027","what":"IIMM annual report; Human Rights Council 61st session","why":"Evidence milestones for ICJ, ICC and universal-jurisdiction cases.","tbc":False},
 {"when":"25 Aug 2027","what":"Tenth anniversary of the 2017 Rohingya expulsions","why":"Major accountability and repatriation moment; Bangladesh, OIC and Gambia will be active.","tbc":False},
 {"when":"Sep 2027","what":"UN General Assembly high-level week","why":"Speaking slots, side events and the annual test of which Myanmar the world talks to.","tbc":False},
 {"when":"Pending","what":"ICC Pre-Trial Chamber decision on the Min Aung Hlaing warrant request","why":"A public warrant would constrain his travel to Rome Statute states.","tbc":True},
]

SCENARIOS = [
 {"t":"ASEAN seats the post-election government","p":"The Philippine or Singaporean chair invites the new foreign minister to ministerial meetings, arguing the Five-Point Consensus has been 'partly implemented'.","q":["Which two ASEAN members are most likely to break first, and what do they need to hear from the resistance?","What is the minimum inclusive-dialogue benchmark the NUG and EROs could jointly table as the alternative?","Does the resistance want to be inside a flawed ASEAN process or outside a legitimised one?"]},
 {"t":"A US–China understanding on Myanmar","p":"Washington drops Myanmar from its China agenda in exchange for cooperation elsewhere; Beijing's brokered ceasefires become the only process on offer.","q":["What protections must any China-brokered arrangement contain for it to be tolerable, and who negotiates them?","Which US constituencies (Congress, Treasury, diaspora) can still act if the White House disengages?"]},
 {"t":"Thailand switches to returns","p":"Following Malaysia, Bangkok begins organised returns of Myanmar nationals and restricts cross-border aid to the Red Cross channel.","q":["What evidence and which Thai institutions could slow this?","What would liberated-area administrations need to demonstrate to be accepted as reception partners?"]},
 {"t":"An ICC warrant is issued","p":"The Pre-Trial Chamber grants the Prosecutor's request; Min Aung Hlaing cannot travel to Rome Statute states.","q":["How do you keep the junta's non-signatory hosts (China, Russia, India, Thailand) from treating the warrant as irrelevant?","What is the resistance's own accountability commitment, and is it ready to be asked about it?"]},
 {"t":"Northern EAOs enter the legislature","p":"MNDAA and later TNLA take seats and revenue-sharing deals under Chinese pressure; the war narrows to the centre, Rakhine and the southeast.","q":["What does this do to the NUG's claim to speak for the resistance internationally?","Which foreign actors would reward a unified federal-democratic platform, and what would it need to contain?"]},
]

PROMPTS = {
 "travel":["Every destination on the map is a capital that decided the cost of hosting him was acceptable. What changed the calculation in Bangkok in 2025, and could it change back?","Which of the visitors to Naypyitaw came with a message the resistance helped shape, and which came without hearing from us at all?"],
 "networks":["Thirty-one states sanction the junta and none recognises the NUG. What would a first recognition require, and from whom is it realistic?","The NUG has no office in any neighbouring country. Is that a choice, a constraint, or a gap to close through EAO and CSO channels?"],
 "pressure":["Sanctions peaked while summits were closed; summits reopened as sanctions plateaued. Which lever does the resistance actually control?","What evidence products (fuel, arms, revenue) have moved sanctioning states in the past, and who produces them now?"],
 "border":["Pick three pins. For each: who is the foreign decision-maker, what do they want, and who in the resistance already talks to them?","Which border stories give the resistance leverage (scam centres, rare earths, refugee management) rather than only grievances?"],
}

GLOSSARY = [
 {"k":"Five-Point Consensus (5PC)","v":"ASEAN's April 2021 plan: end violence, dialogue among all parties, a Special Envoy, humanitarian aid via AHA Centre, envoy visits. The reference point for every ASEAN statement since; never implemented by the junta."},
 {"k":"Non-political representative","v":"ASEAN's formula since October 2021 for Myanmar's seat at summits and ministerials; the junta refuses to send one, so the chair is empty."},
 {"k":"UNSC Resolution 2669 (Dec 2022)","v":"The first Security Council resolution on Myanmar; demands an end to violence and release of detainees. No enforcement mechanism; follow-up has been by briefings only."},
 {"k":"Credentials Committee deferral","v":"The UN procedure that has left Kyaw Moe Tun in Myanmar's seat since 2021 by postponing a decision each December."},
 {"k":"BURMA Act (Dec 2022)","v":"US law authorising non-lethal support to the NUG, EROs and PDFs, sanctions, and accountability support; authorisations run through the FY2027 cycle."},
 {"k":"IIMM","v":"UN Independent Investigative Mechanism for Myanmar, collecting evidence for the ICJ, ICC and national courts."},
 {"k":"The Gambia v. Myanmar (ICJ)","v":"Genocide Convention case on the Rohingya; jurisdiction confirmed 2022, seven Western states intervening, merits pending."},
 {"k":"ICC Bangladesh/Myanmar situation","v":"Investigation into crimes with a Bangladesh element (deportation); the Prosecutor requested a warrant for Min Aung Hlaing in November 2024."},
 {"k":"Universal jurisdiction cases","v":"Argentina (warrants issued Feb 2025), Germany (complaint 2023) and others; national courts prosecuting crimes committed in Myanmar."},
 {"k":"Haigeng agreement","v":"January 2024 China-brokered ceasefire between the junta and the Three Brotherhood Alliance; the template for later Kunming deals."},
 {"k":"Track 1.5","v":"Informal meetings mixing officials and non-officials; Thailand's and India's preferred format for engaging the junta without protocol recognition."},
 {"k":"Humanitarian corridor (Mae Sot)","v":"Thailand's March 2024 channel delivering aid via the Thai and Myanmar Red Cross; criticised for routing through junta-approved bodies."},
]

CANVAS = {
 "fields":[
  {"id":"actor","label":"Actor","hint":"Government, bloc or institution you want to move"},
  {"id":"door","label":"Door","hint":"The office, person or forum where the conversation can happen"},
  {"id":"ask","label":"Ask","hint":"One specific, time-bound request"},
  {"id":"offer","label":"What we bring","hint":"Evidence, access, guarantees or partnerships that serve their interest"},
  {"id":"messenger","label":"Messenger","hint":"Who delivers it and why they are credible to this actor"},
  {"id":"moment","label":"Moment","hint":"A date on the calendar to aim at"},
  {"id":"risk","label":"Risk","hint":"What could backfire, and the fallback"},
 ]
}

AGENDA = {
 "title":"International Relations in Federal States",
 "host":"Forum of Federations Myanmar (FOF)","where":"Chiang Mai","dates":"1–2 October 2026",
 "audience":"Interim state and regional governance bodies, including the Mandalay Region Interim Governance Council (MIGC)",
 "days":[
  {"day":"Day 1 · Thu 1 Oct 2026","sessions":[
   {"time":"10:00–11:00","title":"Junta's International Diplomatic Engagements and Implications","kind":"session",
    "use":[["since2021","Story 01 — where the junta chief has been allowed to go"],["since2021","Story 03 — sanctions and summits traded places"],["since2021","Milestone log, filtered to Junta / SAC"],["live","Live wire — this week's items tagged Foreign government positions"]],
    "points":["Three phases: isolation with Russian cover (2021–23); China's brokering opens doors (Dec 2023–2024); disaster and election diplomacy normalise contact with neighbours (2025–26).","Ten trips abroad in five and a half years, four of them to Moscow; the first ASEAN-capital summit since 2021 came only in April 2025 via BIMSTEC, not ASEAN.","Implications: legitimacy is being manufactured through process (election, 'peace' forums, MNDAA in parliament) rather than consent; the junta now asks Washington directly for sanctions relief (TIME, Sep 2026).","The counter is not only condemnation: it is being the counterpart neighbours need on the ground — border governance, humanitarian delivery, scam-centre and trafficking evidence."],
    "questions":["Which of the junta's 2025–26 openings were earned by its own diplomacy, and which were handed to it by events (earthquake, US retrenchment)?","If neighbours now treat the post-election government as normal, what does the resistance need to show to remain a necessary counterpart?"]},
   {"time":"12:00–13:00","title":"Plenary discussion","kind":"plenary","use":[["work","Scenarios — ASEAN seats the post-election government; a US–China understanding"]],"points":[],"questions":[]},
   {"time":"14:00–15:30","title":"Understanding ASEAN on Myanmar","speaker":"Lilianne Fan, Advisor to the Office of the Special Envoy of the ASEAN Chair on Myanmar 2025 (Malaysia)","kind":"session",
    "use":[["since2021","Story 02 — matrix rows for ASEAN, Malaysia, Indonesia, Thailand"],["since2021","Milestone log, search 'ASEAN'"],["work","Playbook — ASEAN and its 2026–27 chairs"],["work","Glossary — Five-Point Consensus, non-political representative"]],
    "points":["The Five-Point Consensus is the only agreed text ASEAN has; every member can quote it, none can enforce it.","2025 under Malaysia was the first chair year to engage both sides openly (Anwar met Min Aung Hlaing on 17 April and the NUG by video on 18 April); the ceasefire-and-aid-first line held through October.","Thailand's informal track and bilateral border diplomacy run in parallel and often ahead of ASEAN.","The Philippine chair's 2026 summits and Singapore's 2027 year decide whether the post-election government is seated."],
    "questions":["What did the Special Envoy's office need from the NUG, EROs and interim councils in 2025 that it did not get, and what did it get that was useful?","How did the office weigh engagement with interim state and regional bodies against engagement with the NUG as a government-in-exile?","What would a credible 'inclusive dialogue' benchmark look like to ASEAN officials, concretely enough to block normalisation?","Where is Malaysia now on returns of Myanmar nationals, and how does the envoy's office see the Rohingya element of that?"]},
   {"time":"16:30–17:00","title":"Plenary discussion","kind":"plenary","use":[["work","Strategy canvas — one row per ASEAN member you can reach"]],"points":[],"questions":[]},
  ]},
  {"day":"Day 2 · Fri 2 Oct 2026","sessions":[
   {"time":"10:00–11:00","title":"Federalism and Foreign Relations","kind":"session",
    "use":[["work","Federalism and foreign relations — comparative table and what interim councils can do now"],["since2021","Story 04 — the border is the policy (pins 1, 2, 9, 10)"]],
    "points":["In every federation foreign policy belongs to the centre, but constituent units conduct external relations within their competences: trade, education, health, culture, environment, cross-border cooperation.","Models differ: Belgium's regions sign treaties in their own fields; Germany's Länder act through a consultation agreement; Canada's Quebec runs its own international network; India's states are constitutionally excluded yet run border trade and refugee response in practice.","For Myanmar the question is twofold: what a federal constitution should allocate, and what interim councils can legitimately do now, before any constitution, as de facto authorities next to Thailand, China, India and Bangladesh.","Interim bodies gain standing abroad by being predictable counterparts: documented administration, humanitarian coordination, protection of foreign nationals and investment, and a clear line to the national level."],
    "questions":["Which external functions does an interim regional council already perform (humanitarian coordination, trade, documentation), and which of them need a national umbrella to be credible abroad?","How should interim councils and the NUG divide external engagement so that neighbours hear one position?"]},
   {"time":"13:30–15:30","title":"International Perspectives on the Spring Revolution","speaker":"Christian Lechervy, French Special Envoy on Burma","kind":"session",
    "use":[["since2021","Story 02 — where capitals stand; the NUG's network (Paris office, French Senate recognition 2021)"],["work","Playbook — European Union and member states; United States"],["work","Calendar — EU sanctions renewal by 30 April 2027; UN credentials in December"]],
    "points":["France was the first state whose legislature recognised the NUG (Senate, Oct 2021) and is an intervener in the ICJ genocide case; it appointed a dedicated envoy when most Western capitals folded Myanmar into regional desks.","Western leverage has shifted from Washington to Brussels and European capitals since the 2025 US pullback; the EU's annual renewal and new listings are now the main sanctions engine.","European governments ask the resistance three things: a unified position, a credible inclusive process, and commitments on Rohingya citizenship and accountability.","Recognition of the NUG as a government remains off the table for every state; the realistic asks are non-recognition of the election, funding through non-junta channels, and political access."],
    "questions":["What would move a European government from non-recognition of the junta to formal engagement with resistance institutions, including interim councils?","How does Paris read the post-election government, and what would make the EU add a new sanctions round in 2027?","What is the envoy's assessment of ASEAN's direction, and can Europe use EU–ASEAN channels to slow normalisation?","Which commitments by the resistance (federal charter, Rohingya, accountability) carry most weight in European capitals?"]},
   {"time":"16:30–17:00","title":"Plenary discussion and wrap-up","kind":"plenary","use":[["work","Strategy canvas — copy the plan out before leaving"]],"points":[],"questions":[]},
  ]},
 ],
}

FEDERALISM = {
 "intro":"Every federation reserves foreign policy, treaties of a political kind, defence and diplomatic representation to the centre. The differences lie in how much external action the constituent units may take in their own fields, and through which mechanism. These are the reference models most often cited in Myanmar's federal debate.",
 "models":[
  {"c":"Belgium","who":"Communities and regions have treaty-making power in their exclusive competences (education, culture, environment, trade promotion).","how":"In foro interno, in foro externo: whoever holds the power at home exercises it abroad. Regions post attachés in Belgian embassies and sit in EU Council delegations.","lesson":"The most devolved model; works because competences are listed precisely and a consultation committee settles conflicts."},
  {"c":"Germany","who":"Länder may conclude treaties with foreign states in their legislative fields, with federal consent (Basic Law art. 32).","how":"The Lindau Agreement (1957) gives Länder a standing consultation body on treaties touching their powers; Bavaria and others keep representation offices abroad.","lesson":"A strong centre plus a formal consultation procedure; the Länder's foreign role is mostly economic and cultural."},
  {"c":"Canada","who":"Provinces have no formal treaty power, but Quebec's Gérin-Lajoie doctrine (1965) asserts external action in provincial fields; Quebec runs some 30 offices abroad.","how":"Practice and political accommodation rather than constitutional text; Quebec participates in the Francophonie as a 'participating government'.","lesson":"Paradiplomacy can grow from practice when the centre tolerates it; identity-driven units push furthest."},
  {"c":"Switzerland","who":"Cantons may conclude treaties with foreign states in their areas of competence (Constitution art. 56) and deal directly with lower-level foreign authorities.","how":"Cross-border cooperation with French, German and Italian regions is routine (Basel, Geneva); the Confederation is informed, not asked.","lesson":"Border cantons as practical cross-border actors is the closest analogy for Myanmar's border states and regions."},
  {"c":"India","who":"Foreign affairs is exclusively Union (Seventh Schedule); states have no formal external powers.","how":"In practice border states run trade, refugee reception and people-to-people ties: Mizoram's handling of Chin refugees since 2021 defied Delhi's line and shaped India's Myanmar policy.","lesson":"Even without powers, a state government next to a border becomes a foreign-policy actor; informal standing precedes formal authority."},
  {"c":"Iraqi Kurdistan (KRG)","who":"The 2005 constitution gives regions a role in embassies and consulates; the KRG runs a Department of Foreign Relations and hosts foreign consulates.","how":"Standing came first from being a reliable security and humanitarian partner (2003–17), then from constitutional text.","lesson":"The most relevant precedent for interim and de facto authorities: external recognition followed administrative reliability, not the other way round."},
  {"c":"Ethiopia and Nepal","who":"Recent federations that reserve foreign affairs to the centre while allowing provinces development cooperation and sister-region links.","how":"Provinces sign MoUs with donors and foreign provinces with central notification.","lesson":"Shows the minimal, low-conflict form: development partnerships without treaty power."},
 ],
 "now":{
  "intro":"Before any constitution, an interim state or regional council is a de facto authority whose neighbours already have to deal with it. What it can do now, and what makes it credible when it does:",
  "can":[
   "Humanitarian coordination with foreign and UN agencies and with cross-border partners: needs assessments, access guarantees, deconfliction, and a single contact point.",
   "Cross-border practical cooperation with the nearest foreign sub-national authorities (Thai provinces, Yunnan prefectures, Mizoram and Manipur, Chittagong Division): trade at crossings, health referrals, disaster response, documentation.",
   "Protection and predictability for foreign nationals, traders and projects in its territory, including public rules on investment and taxation.",
   "Evidence: documenting airstrikes, conscription abductions, scam and trafficking networks in a form foreign governments and courts can use.",
   "Representation through the national umbrella: positions carried into NUG, NUCC and ERO channels so that neighbours hear one line and know who speaks for whom.",
   "People-to-people and institutional links: universities, hospitals, city and parliamentary friendship arrangements, diaspora networks.",
  ],
  "avoid":[
   "Separate political positions on recognition, elections or ceasefires that foreign capitals can play against the national level.",
   "Agreements that foreign counterparts could later cite as acceptance of the junta's constitutional framework.",
   "Commitments on natural resources, land or large projects that pre-empt a future federal settlement.",
  ],
  "charter":"The Federal Democracy Charter (2021) assigns defence and foreign affairs to the Union level while promising state constitutions and shared sovereignty; how far states and regions may act externally in their own competences is one of the questions the federal design process still has to answer. The comparative table above is the menu of answers other federations have given.",
 },
}

out = {"as_of":"2026-11-08","playbooks":PLAYBOOKS,"calendar":CALENDAR,"scenarios":SCENARIOS,"glossary":GLOSSARY,"canvas":CANVAS,"federalism":FEDERALISM,
       "note":"Forward-looking analysis for the Outlook tab: actor profiles, calendar, scenarios, federalism notes and glossary. The AGENDA and PROMPTS blocks in the source file are kept for reference and are not published. The playbooks are interpretations, not reporting; calendar items marked TBC have no confirmed date."}
dst = sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),"..","data","workshop.json")
json.dump(out, open(dst,"w"), ensure_ascii=False, indent=1)
print(len(PLAYBOOKS),"playbooks,",len(CALENDAR),"calendar items ->",dst)
