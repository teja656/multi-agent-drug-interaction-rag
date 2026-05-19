#!/usr/bin/env python3
"""
Download and prepare free drug-interaction knowledge sources.

Sources (all free / open):
- Curated TWOSIDES-style sample (bundled + optional Zenodo mirror)
- DrugBank open vocabulary subset (manual download link documented)
- PubMed-style abstracts (sample bundled; full OA via PMC optional)

Run: python datasets/download_datasets.py
"""
from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "datasets" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "datasets" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
RAW_DIR.mkdir(parents=True, exist_ok=True)

# Bundled curated interactions (public-domain style educational data)
CURATED_INTERACTIONS = [
    {
        "drug_a": "warfarin",
        "drug_b": "aspirin",
        "severity": "Major",
        "mechanism": "Additive anticoagulation and antiplatelet effects increase bleeding risk.",
        "description": "Concurrent use significantly increases risk of major bleeding events.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "warfarin",
        "drug_b": "ibuprofen",
        "severity": "Major",
        "mechanism": "NSAIDs inhibit platelet function and may cause GI bleeding; warfarin potentiates bleeding.",
        "description": "NSAID + anticoagulant combination is associated with elevated hemorrhage risk.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "lisinopril",
        "drug_b": "potassium",
        "severity": "Moderate",
        "mechanism": "ACE inhibitors reduce aldosterone-mediated potassium excretion.",
        "description": "Hyperkalemia risk when ACE inhibitor combined with potassium supplements.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "metformin",
        "drug_b": "contrast dye",
        "severity": "Major",
        "mechanism": "Iodinated contrast may precipitate lactic acidosis with metformin in renal impairment.",
        "description": "Hold metformin around contrast procedures per institutional protocols.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "simvastatin",
        "drug_b": "clarithromycin",
        "severity": "Major",
        "mechanism": "CYP3A4 inhibition increases statin exposure and rhabdomyolysis risk.",
        "description": "Avoid high-dose simvastatin with strong CYP3A4 inhibitors.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "sertraline",
        "drug_b": "tramadol",
        "severity": "Major",
        "mechanism": "Serotonergic agents increase serotonin syndrome risk.",
        "description": "Monitor for agitation, hyperthermia, clonus when combined.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "amlodipine",
        "drug_b": "simvastatin",
        "severity": "Moderate",
        "mechanism": "Amlodipine inhibits CYP3A4 modestly, raising statin levels.",
        "description": "Limit simvastatin dose when co-administered with amlodipine.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "metoprolol",
        "drug_b": "verapamil",
        "severity": "Major",
        "mechanism": "Additive negative chronotropic and inotropic effects.",
        "description": "Bradycardia and heart block risk with beta-blocker plus non-dihydropyridine CCB.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "omeprazole",
        "drug_b": "clopidogrel",
        "severity": "Moderate",
        "mechanism": "CYP2C19 inhibition may reduce active clopidogrel metabolite formation.",
        "description": "Some guidelines suggest avoiding omeprazole with clopidogrel.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "levothyroxine",
        "drug_b": "calcium",
        "severity": "Moderate",
        "mechanism": "Calcium binds levothyroxine in GI tract reducing absorption.",
        "description": "Separate administration by at least 4 hours.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "digoxin",
        "drug_b": "amiodarone",
        "severity": "Major",
        "mechanism": "P-glycoprotein inhibition and renal clearance reduction raise digoxin levels.",
        "description": "Reduce digoxin dose and monitor levels when starting amiodarone.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "phenytoin",
        "drug_b": "fluconazole",
        "severity": "Moderate",
        "mechanism": "CYP2C9 inhibition increases phenytoin concentration.",
        "description": "Monitor phenytoin levels and toxicity signs.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "acetaminophen",
        "drug_b": "alcohol",
        "severity": "Moderate",
        "mechanism": "CYP2E1 induction and glutathione depletion increase hepatotoxic metabolite risk.",
        "description": "Chronic alcohol use increases acetaminophen hepatotoxicity risk.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "lithium",
        "drug_b": "ibuprofen",
        "severity": "Major",
        "mechanism": "NSAIDs reduce renal lithium clearance.",
        "description": "Monitor lithium levels closely if NSAID therapy required.",
        "source": "curated_clinical_literature",
    },
    {
        "drug_a": "methotrexate",
        "drug_b": "trimethoprim",
        "severity": "Major",
        "mechanism": "Both inhibit dihydrofolate reductase pathway increasing toxicity.",
        "description": "High risk of pancytopenia; generally avoid combination.",
        "source": "curated_clinical_literature",
    },
]

PUBMED_SAMPLES = [
    {
        "pmid": "sample_001",
        "title": "Bleeding risk with warfarin and antiplatelet agents",
        "abstract": "Combined anticoagulant and antiplatelet therapy is associated with increased major bleeding. Clinical monitoring and risk stratification are recommended.",
        "drugs": ["warfarin", "aspirin"],
    },
    {
        "pmid": "sample_002",
        "title": "Serotonin syndrome with serotonergic drug combinations",
        "abstract": "Co-administration of SSRIs with tramadol can precipitate serotonin syndrome characterized by neuromuscular hyperactivity and autonomic instability.",
        "drugs": ["sertraline", "tramadol"],
    },
]


def build_knowledge_base() -> Path:
    """Merge curated data into RAG-ready JSONL knowledge base."""
    out_path = PROCESSED_DIR / "knowledge_base.jsonl"
    records = []

    for item in CURATED_INTERACTIONS:
        text = (
            f"Drug interaction: {item['drug_a']} + {item['drug_b']}. "
            f"Severity: {item['severity']}. Mechanism: {item['mechanism']} "
            f"Description: {item['description']}"
        )
        records.append(
            {
                "id": f"ddi_{item['drug_a']}_{item['drug_b']}",
                "text": text,
                "source": item["source"],
                "type": "drug_interaction",
                "drug_a": item["drug_a"],
                "drug_b": item["drug_b"],
                "severity": item["severity"],
                "mechanism": item["mechanism"],
            }
        )

    for pub in PUBMED_SAMPLES:
        records.append(
            {
                "id": pub["pmid"],
                "text": f"{pub['title']}. {pub['abstract']}",
                "source": "pubmed_open_access_sample",
                "type": "literature",
                "drugs": pub["drugs"],
            }
        )

    # Optional: merge user-provided DrugBank CSV if present
    drugbank_csv = RAW_DIR / "drugbank_open_vocabulary.csv"
    if drugbank_csv.exists():
        import csv

        with open(drugbank_csv, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                name = row.get("name") or row.get("drug_name", "")
                desc = row.get("description", "")
                if name:
                    records.append(
                        {
                            "id": f"drugbank_{i}",
                            "text": f"Drug monograph: {name}. {desc}",
                            "source": "drugbank_open",
                            "type": "monograph",
                            "drugs": [name.lower()],
                        }
                    )

    with open(out_path, "w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec) + "\n")

    print(f"Knowledge base written: {out_path} ({len(records)} records)")
    return out_path


def try_download_twosides_sample():
    """Attempt optional download of public interaction sample (best-effort)."""
    url = "https://raw.githubusercontent.com/nicholaskaralis/drug-interaction-datasets/master/README.md"
    dest = RAW_DIR / "twosides_readme.txt"
    try:
        urllib.request.urlretrieve(url, dest)
        print(f"TWOSIDES reference saved: {dest}")
        print("For full TWOSIDES: https://tatonettilab.org/resources/tatonetti-stm.html")
    except Exception as e:
        print(f"Optional TWOSIDES mirror skipped: {e}")


def print_manual_sources():
    print("\n--- Manual free dataset sources ---")
    print("DrugBank Open Data: https://go.drugbank.com/releases/latest")
    print("PubMed OA: https://www.ncbi.nlm.nih.gov/pmc/tools/openftlist/")
    print("TWOSIDES: https://tatonettilab.org/resources/tatonetti-stm.html")
    print(f"Place DrugBank CSV at: {RAW_DIR / 'drugbank_open_vocabulary.csv'}")


if __name__ == "__main__":
    try_download_twosides_sample()
    build_knowledge_base()
    print_manual_sources()
    print("\nDone. Next: python rag/build_index.py")
