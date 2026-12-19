{
  "case_metadata": {
    "case_id": "HR360-CASE-001",
    "name": "Dosje Koromačno (Holcim Hrvatska d.o.o.)",
    "location": "Koromačno, Općina Raša, Istarska županija",
    "status": "AKTIVAN",
    "last_updated": "2026-12-19T03:00:00Z",
    "pilot_phase": "Istra 360 - Faza 1"
  },
  "entities": [
    {
      "name": "Holcim (Hrvatska) d.o.o.",
      "role": "Operater postrojenja",
      "oib": "92644489543",
      "risk_level": "VISOK"
    },
    {
      "name": "Općina Raša",
      "role": "Nadležna JLS (Prostorni plan)",
      "risk_level": "SREDNJI"
    },
    {
      "name": "MZOZT",
      "role": "Nadležno ministarstvo (Okolišne dozvole)",
      "risk_level": "NADZOR"
    }
  ],
  "forensic_modules": {
    "environmental": {
      "iszz_station_id": 40,
      "cems_source": "nzzjziz.hr/mjerenje/cems/",
      "cems_raw_interval_min": 1,
      "cems_public_interval_min": 15,
      "key_pollutants": ["SO2", "NOx", "CO", "TOC", "NH3", "Hg", "PM"],
      "alerts": [
        {
          "date": "2026-12-17",
          "pollutant": "NH3",
          "max_value_mg_m3": 240.72,
          "status": "INDIKACIJA",
          "note": "Potrebna korekcija na mg/Nm3 za usporedbu s GVE"
        }
      ]
    },
    "financial": {
      "public_procurement": {
        "total_value_eur": 0,
        "contracts_above_threshold": 0,
        "annex_ratio_alerts": 0
      },
      "eu_funding": [
        {
          "program": "CINEA / Innovation Fund",
          "grant_id": "101133120",
          "amount_eur": 116926000,
          "status": "OTVORENO",
          "note": "Praćenje FID roka do 30.06.2027."
        },
        {
          "program": "EEA Grants",
          "project_id": "2023/363890",
          "amount_eur": 1068624,
          "status": "DOKAZANO",
          "linked_e_id": "E-026"
        }
      ]
    },
    "legal_administrative": {
      "zppi_requests": 29,
      "active_deadlines": [
        {
          "e_id": "E-345",
          "subject": "Vanjski plan CZ",
          "responsible_body": "Istarska županija",
          "deadline_date": "2027-01-02",
          "status": "OTVORENO"
        }
      ],
      "key_documents": [
        {
          "e_id": "E-342",
          "type": "Prostorni plan",
          "urbroj": "SN 12/11–7/25",
          "hash": "db4f2433d0df1905e9eb318ca66a151f75f0c9de2837f1fdb1d022cbb0644d4b"
        }
      ]
    }
  },
  "semafor_status": {
    "overall": "ŽUTO",
    "reason": "Link-rot na E-332, CEMS jedinice zahtijevaju korekciju, rok IŽ istječe 02.01.2027."
  }
}