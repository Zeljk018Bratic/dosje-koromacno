# 🔬 ECOCIDE KOROMAČNO · Interactive Research Dossier & Legal Tool

## 🔄 Dossier update — December 12, 2026

The evidence matrix now includes requests E-181 and E-182, the FZOEU response E-183, and MUP records E-184 and E-185. Public copies of two MUP PDFs were removed; their private local paths remain marked in the matrix. The multilingual portal is available from `index.html`.

---


> **⚡ KOROMAČNO DOSSIER — FORENSIC DOCUMENTATION**
> ## 🚨 EPPO update (November 11, 2026)

**The EPPO has officially received the submission.**
*   **Reference Number:** `PP.02503_2026_EN`
*   **Status:** Received (Acknowledgement of receipt). Note: This does not mean an investigation has been officially opened; rather, it indicates that the case has entered the EPPO system.
*   **Matrix Update:** Added evidence items E-139 (EPPO confirmation) and E-140 (EU Funding Fact Sheet for KOdeCO).
*   **Security:** The police report and personal data have been removed from the public repository. Details regarding SHA-256 hashes are available in `docs/evidence/MANIFEST-SHA256.txt`.

---
>
> This dossier documents the cross-border flow of waste from Italy (Zoffoli Metalli, Gifema, Stena Recycling, Intercommercio, Tellfer) through Slovenia to Croatia, with focus on the Gospić storage site, the Pazin processing hub, and incineration at the Holcim cement plant in Koromačno.
>
> **Key facts:**
> - 576 waste shipments from Italy to Croatia (2022–2024), approx. 12,338 tonnes
> - 148 exceedances of the TOC limit (35 mg/Nm³ instead of 10 mg/Nm³) at the Koromačno plant
> - EUR 116.9 million from the EU Innovation Fund (KOdeCO net zero, Project ID: 101133120)
> - USKOK investigation into C.I.O.S. (Petar Pripuz) for illegal waste trafficking
>
> **Legal status:** Open case at OLAF (Ares(2026)9536412), EPPO and DORH (Croatian State Attorney's Office).
>
> **Key evidence repository:** https://github.com/Zeljk018Bratic/dosje-koromacno

**Complete forensic, chemical and legal dossier on the Holcim Koromačno case and the Raša Bay.**

> **[🇭🇷 Pročitaj ovaj README na hrvatskom →](README.md)** · **[🇩🇪 Auf Deutsch lesen →](README-de.md)** · **[🇮🇹 Leggi in italiano →](README-it.md)**

---

## 📑 Table of Contents
- [⚖️ Chronology of Permits – The Illusion of Continuity and Legal Templates](dozvole.html)
- [Quick access to documents](#-quick-access-to-legal-and-technical-documents-docs)
- [Interactive system](#️-how-to-use-this-interactive-system)
- [FOIA template](#-updated-foia-template)
- [Where to send the complaint](#-where-to-send-the-completed-and-signed-criminal-complaint)
- [Instructions for EEA](#-instructions-for-forwarding-to-the-european-environment-agency-eea)
- [Official sources](#-official-sources-and-evidentiary-documentation)
- [Multilingual versions](#-multilingual-versions)
- [Manifesto](#-manifesto)
- [License](#-license)

---

## 📂 Quick access to legal and technical documents (`/docs/`)

| Document / Act | Format | Purpose |
| :--- | :---: | :--- |
| [**Criminal complaint to DORH Pula**](docs/pravni-akti/POGLAVLJE_VI_PREDLOZAK_KAZNENE_PRIJAVE_ZA_DORH_(PULA).pdf) | `PDF` | Submission to ODO Pula against responsible persons |
| [**Minutes and conclusion of Raša Council 21.09.2026**](docs/pravni-akti/OV_RASA_21_09_2026.pdf) | `PDF` | Evidence of double TOC exceedance |
| [**Application for party status (Aarhus)**](docs/pravni-akti/zahtjev-status-stranke-arhus.md) | `MD` | Submission to Municipality/County for formal participation |
| [**RDF/SRF waste forensics**](docs/forenzika/poglavlje-vii-prekogranicni-promet-rdf-srf-otpada.pdf) | `PDF` | Analysis of imports and the *End-of-Waste* loophole |
| [**Transcripts and evidentiary conclusion of Raša Council**](docs/pravni-akti/POGLAVLJE_V_TRANSKRIPTI_I_DOKAZNI_ZAKLJUCAK_OPCINSKOG_VIJECA_RASA.md) | `MD` | Original statements of the president, mayor and Koromačno Local Committee |
| [**Comparative evidence report**](docs/forenzika/usporedni-dokazni-elaborat.md) | `MD` | Link between Chapter VII and the minutes of Raša Council |
| [**Sisak vs. Koromačno – comparative model**](docs/forenzika/sisak-vs-koromacno-elaborat.md) | `MD` | Institutional capture comparison |
| [**FOIA request ZPPI-01 (Raša / Environment)**](docs/ZPPI-01/zahtjev-zppi-rasa-okolis-kodeco.md) | `MD` | Request for raw AMS data and decision of 2 September |
| [**FOIA request ZPPI-02 (Labin / Budget)**](docs/ZPPI-02/ZAHTJEV_ZA_PRISTUP_INFORMACIJAMA_GRAD_LABIN.md) | `MD` | Request for contracts and audit logs (CityX) |
| [**FOIA request ZPPI-03 (Ubaš / Plans)**](docs/ZPPI-03/zahtjev-zppi-prostorni-plan-ubas-koromacno.html) | `HTML` | Request for Amendments V of the spatial plan and concession until 2045 |
| [📐 Site Plan and Cadastral Plot](docs/02_PRILOZI/tlocrt_holcim_katastarska_cestica.pdf) | PDF | Spatial scope of the intervention and location of the CO2 storage tank |
| [⚙️ Process Flow Diagram](docs/02_PRILOZI/procesni_dijagram_holcim.pdf) | PDF | Technological process, waste streams, and measurement points |

---

## 🖥️ How to use this interactive system

This repository was created with the aim of full transparency and arming the citizens of Labinština and Istria with irrefutable engineering and legal facts.

### 1. Running the interactive page live

The complete research dossier, chronology, underwater ecocide calculations and interactive criminal complaint form are active in real time:

> **[OPEN THE KOROMAČNO DOSSIER LIVE](https://zeljk018bratic.github.io/dosje-koromacno/)**

### 2. How to automatically generate a physical leaflet and complaint (Ctrl + P)

The page is programmatically optimised for printing and street distribution:

1. Press **Ctrl + P** (or *Cmd + P* on Mac) or click the red **"Print Leaflet"** button at the top of the page.
2. The system automatically hides all digital navigation buttons, menus and dark backgrounds.
3. A clean, black-and-white legal document and formal criminal complaint form for DORH is sent to the printer – ready for printing, signature and distribution on the ground.

### 3. How to download the source code for your own use

For local use without internet access:

1. Open [index.html](https://github.com/Zeljk018Bratic/dosje-koromacno/blob/main/index.html) on GitHub.
2. In the top-right corner click **Download raw file**.
3. Save the file to your device and open it in any browser (Chrome, Safari, Firefox).

### 4. Legal invocation of the Aarhus Convention and the right of access to information

In accordance with the **Aarhus Convention** (Convention on Access to Information, Public Participation in Decision-making and Access to Justice in Environmental Matters) and the **Croatian Act on the Right of Access to Information (OG 25/13)**, public authorities are obliged to provide citizens and associations with complete, timely and non-erasable insight into all relevant environmental parameters, without the obligation to prove legal interest.

Any denial, manipulation or delayed validation of raw data (RAW DATA) on emissions to air and sea, as well as the concealment of trial operation of the plant that has been running since November 2025, constitutes a direct violation of international and constitutional law.

---

## 📝 Updated FOIA template

**Subject:** Request for access to information – EWC codes, input analyses, AMS data, weighbridge records and supervision status

> **[Download the full template →](docs/pravni-akti/dopunjeni-zppi-predlozak.md)**

Dear Sir/Madam,

Pursuant to the Croatian Act on the Right of Access to Information (OG 25/13, 85/15, 69/22), I hereby submit a request for delivery of:

**1. EWC codes and input analyses**
- An exact list of all EWC (catalogue) waste codes taken over or planned to be taken over from the location Bilajska 50, Gospić (big-bag bags) for recovery at Holcim Hrvatska d.o.o. Koromačno.
- For each EWC code: quantity (tonnes), date/time of takeover, results of all input chemical and physical analyses (calorific value, chlorine content, fluorine, heavy metals – especially Hg, Cd, Tl, Sb, Co, As, Pb, Cr, Cu, Mn, Ni, V – moisture, ash, granulometry).
- Confirmation that each listed EWC code is explicitly permitted by the valid waste management permit and environmental permit of Holcim Hrvatska d.o.o.
- A copy of the relevant parts of the valid waste management permit and environmental permit containing the list of permitted EWC codes for the R1 procedure.

**2. Weighbridge records / delivery records**
- All weighbridge records, delivery notes and records of quantities taken over (EWC code, mass, date, time, vehicle registration) from 10 September 2026 to the date of the request.

**3. Raw AMS data**
- Raw data from continuous emission measurement (TOC, HCl, HF, Hg, NOx, SO₂, dust and other continuously measured parameters) from 1 January 2026 to the date of the request, in the form of half-hourly and daily mean values (Excel/CSV).

**4. Air quality supervision status and exceedances**
- A list of parameters that are continuously and periodically measured (including dioxins/furans and heavy metals).
- Whether the data are publicly available in real time and at what address.
- All recorded exceedances of limit values in 2026 (date, time, parameter, value).

Please deliver in electronic form within the statutory deadline.

Yours faithfully,
**[Name and surname]**
**[Address / e-mail]**

**You can send it in parallel to:**
- Ministry of Environment and Green Transition
- State Inspectorate
- Istria County
- Holcim Croatia
- If necessary [tajnistvo@dorh.hr](mailto:tajnistvo@dorh.hr) together with the criminal complaint

---

## 📬 Where to send the completed and signed criminal complaint?

Once you download, fill in and personally sign (or stamp with the association's seal) the criminal complaint template, it must legally be sent to the official addresses:

| Institution | Email | Purpose |
| :--- | :--- | :--- |
| **State Attorney's Office of the Republic of Croatia (DORH)** | [tajnistvo@dorh.hr](mailto:tajnistvo@dorh.hr) | Main address for receiving criminal complaints |
| **MZOZT** | [javnost@mzozt.hr](mailto:javnost@mzozt.hr), [press@mzozt.hr](mailto:press@mzozt.hr) | Requests for insight and pollution reports |
| **State Inspectorate (DIRH)** | [prijave@dirh.hr](mailto:prijave@dirh.hr) | Urgent action and unannounced inspection |
| **FZOEU** | [kontakt@fzoeu.hr](mailto:kontakt@fzoeu.hr) | Queries related to remediation contracts |
| **ODO Pula-Pola** | [tajnistvo@odopu.dorh.hr](mailto:tajnistvo@odopu.dorh.hr) | Criminal complaint – **must state INJURED PARTY status** |
| **USKOK** | [pisarnica@uskok.dorh.hr](mailto:pisarnica@uskok.dorh.hr) | Cc copy of the complaint |
| **Municipality of Raša** | [protokol@rasa.hr](mailto:protokol@rasa.hr) | Requests for environment and plans |
| **City of Labin** | [pisarnica@labin.hr](mailto:pisarnica@labin.hr) | Requests for budget and CityX |
| **Istria County Assembly** | [skupstina@istra-istria.hr](mailto:skupstina@istra-istria.hr), [strucna.sluzba@istra-istria.hr](mailto:strucna.sluzba@istra-istria.hr) | Committee for Petitions and Complaints (chairman Dalibor Macan) |

---

## 🇪🇺 Instructions for forwarding to the European Environment Agency (EEA)

The text of the report (together with the attached PDF documents on waste transport forensics, the official FOIA request and the minutes of Raša Council) is sent to:

- **EEA:** [eea.enquiries@eea.europa.eu](mailto:eea.enquiries@eea.europa.eu)
- **European Commission – Environment:** [env-info@ec.europa.eu](mailto:env-info@ec.europa.eu)
- **Aarhus Compliance:** [env-aarhus@ec.europa.eu](mailto:env-aarhus@ec.europa.eu)
- **UNECE:** [public.participation@un.org](mailto:public.participation@un.org)

---

## 📚 Official sources and evidentiary documentation

All documents, transcripts, audio recordings, forensic reports and legal templates are permanently stored in this repository and are available in the [docs/](docs/) and [audio/](audio/) folders.

---

## 🌐 Multilingual versions

| Language | Page |
| :--- | :--- |
| 🇭🇷 Croatian | [forenzika.html](forenzika.html) |
| 🇬🇧 English | [forenzika-en.html](forenzika-en.html) |
| 🇩🇪 German | [forenzika-de.html](forenzika-de.html) |
| 🇮🇹 Italian | [forenzika-it.html](forenzika-it.html) |

---

## 📜 Manifesto

[Read the manifesto](manifest.html) – "THEY DIDN'T BREAK US"

---
⚖️📜 LEGAL NOTICE AND DISCLAIMER

1. Informative nature of the content and public interest
All content published on this website (Koromačno File) serves the sole purpose of informing the public about issues of exceptional public interest: environmental protection, citizens' health, transparency of waste management and the legality of the operation of industrial plants. The content is based on publicly available data, official documents, laws and own research.

2. Accuracy and verification of data
The author undertakes to act with due care so that all information is accurate and complete at the time of publication. However, the content is based on third-party documents, and no responsibility is assumed for any unintentional errors, omissions or inaccuracies in data taken from official registers, the media or by third parties.

3. Exclusion of liability for damages
In accordance with the Law on Obligatory Relations (Art. 154) and the Law on Media (Art. 4, Paragraph 4), the author is not responsible for any damage that may arise from the use or interpretation of information from this page, except in the case of proven intent or gross negligence. The content on this page is for informational purposes only and does not constitute legal, medical or financial advice under any circumstances. For making decisions based on this data, please consult authorized experts.

4. Right to correction and reply
Pursuant to the Law on Media, any natural or legal person who believes that the published information is incorrect or that their rights have been violated, has the right to publish corrections or answers. Please send correction requests directly to e-mail: zeljkobratic@[domain].com. In the case of a well-founded request, the correction will be published as soon as possible.

5. Copyright and Use
All published documents, analyzes and forensic materials are available for public use for the purpose of protecting the environment, health and public interest. Please be sure to mention the source (link to this page) when using the content.

6. External links
This page contains links to external websites (eg official registries, media portals, GitHub). The author does not control the content of those pages and assumes no responsibility for their content.
***
The content of this repository serves exclusively to inform, document and protect the public interest. All documents and data are collected from public sources and/or own records. This is not legal advice. Consult a qualified attorney to take legal action.   ***

---


## © License

Open content. All documents and analyses are available for public use, verification and further distribution for the purpose of protecting the environment, health and public interest.

---

*Last updated: December 12, 2026.*

### Evidence Status Update (2026-12-18 · E-216 – E-221)
- **Labinština Health Indicators (1999–2025):** Consolidated 22-year NZZJZIŽ series (`data/mohorovic_iozs_final.json`) confirms continuous natural population deficit (−2,391 residents, 2000–2019) and 31.0% Labin share in IDZ inpatient admissions in 2025 (`E-217`, `E-221`).
- **FOIA / ZPPI Disclosure (2026-12-17):** NZZJZIŽ officially confirmed it does not produce comparative indicators for Labin vs. Istria County/Croatia (`E-216`); 15-day statutory deadline active for DZS and HZJZ.
- **Koromačno Air Quality QA/QC Audit:** Analysis of ISZZ (`id=40`) and mobile station shows 0 statutory exceedances in autumn 2026, but documents 46 negative hourly NO₂ readings (down to −0.552 µg/m³) and a 17-hour synchronized blackout across all 6 channels on 2026-10-24 (`E-219`, `E-220`).
