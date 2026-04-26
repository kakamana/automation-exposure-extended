"""Synthetic occupation × task panel for automation-exposure analysis.

Builds ≥ 30,000 rows: 200 occupations × ~150 task templates, with calibration
anchors from Frey-Osborne (2017), Felten et al. (2023) and Eloundou et al. (2023).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
RAW = DATA_DIR / "raw"
PROCESSED = DATA_DIR / "processed"

OCCUPATION_FAMILIES = {
    "clerical": [
        "Bookkeeper", "Payroll Clerk", "File Clerk", "General Office Clerk",
        "Receptionist", "Typist", "Data Entry Operator", "Order Clerk",
        "Mail Clerk", "Records Clerk", "Insurance Claims Clerk",
        "Library Assistant", "Hotel Desk Clerk", "Switchboard Operator",
        "Procurement Clerk",
    ],
    "production": [
        "Assembler", "Machine Operator", "Welder", "Forklift Operator",
        "Quality Inspector", "Press Operator", "Packer", "Painter",
        "Tool Maker", "Mill Operator", "Lathe Operator", "Grinder",
        "Material Handler", "Plater", "Foundry Worker",
    ],
    "construction": [
        "Carpenter", "Electrician", "Plumber", "Mason", "Roofer",
        "Heavy Equipment Operator", "Construction Laborer", "Glazier",
        "Insulation Worker", "Drywall Installer", "Concrete Finisher",
        "Surveyor", "Pipefitter", "Sheet Metal Worker", "Crane Operator",
    ],
    "service": [
        "Cashier", "Waiter", "Bartender", "Hairdresser", "Janitor",
        "Security Guard", "Childcare Worker", "Personal Care Aide",
        "Cook", "Dishwasher", "Bellhop", "Driver", "Concierge",
        "Tour Guide", "Housekeeping Cleaner",
    ],
    "professional_cognitive": [
        "Software Engineer", "Data Scientist", "Financial Analyst",
        "Lawyer", "Architect", "Civil Engineer", "Statistician",
        "Economist", "Operations Research Analyst", "Marketing Manager",
        "Management Consultant", "Investment Banker", "Actuary",
        "Accountant", "Tax Specialist",
    ],
    "education_health": [
        "Teacher", "Professor", "School Counselor", "Librarian",
        "Registered Nurse", "Physician", "Dentist", "Pharmacist",
        "Physical Therapist", "Speech Therapist", "Psychologist",
        "Social Worker", "Veterinarian", "Optometrist", "Chiropractor",
    ],
    "creative": [
        "Graphic Designer", "Photographer", "Writer", "Editor",
        "Translator", "Musician", "Actor", "Director",
        "Animator", "Industrial Designer", "Fashion Designer",
        "Interior Designer", "UX Designer", "Producer", "Curator",
    ],
    "sales": [
        "Retail Salesperson", "Real Estate Agent", "Insurance Agent",
        "Sales Engineer", "Travel Agent", "Wholesale Sales Rep",
        "Telemarketer", "Sales Manager", "Account Executive",
        "Brand Ambassador", "Auctioneer", "Cashier-Sales",
        "Demonstrator", "Inside Sales Rep", "Field Sales Rep",
    ],
    "transport_logistics": [
        "Truck Driver", "Bus Driver", "Taxi Driver", "Pilot",
        "Air Traffic Controller", "Logistics Coordinator",
        "Warehouse Worker", "Courier", "Train Conductor",
        "Ship Captain", "Crane Driver", "Customs Inspector",
        "Postal Carrier", "Dispatcher", "Yardmaster",
    ],
    "ict_support": [
        "IT Support Specialist", "Network Administrator",
        "Systems Analyst", "Database Administrator",
        "Security Analyst", "DevOps Engineer", "Cloud Engineer",
        "QA Tester", "Mobile Developer", "Game Developer",
        "Frontend Developer", "Backend Developer", "Data Engineer",
        "ML Engineer", "Site Reliability Engineer",
    ],
    "regulatory_admin": [
        "Compliance Officer", "Auditor", "Tax Inspector",
        "Customs Officer", "Court Reporter", "Paralegal",
        "Procurement Officer", "Public Administrator",
        "Policy Analyst", "Urban Planner", "Health Inspector",
        "Building Inspector", "Risk Manager", "Internal Auditor",
        "Compensation Analyst",
    ],
    "agriculture_extraction": [
        "Farmer", "Agricultural Worker", "Forester", "Logger",
        "Fisher", "Mining Engineer", "Petroleum Engineer",
        "Drilling Operator", "Oilfield Roustabout", "Geologist",
        "Surveyor-Mining", "Quarry Worker", "Greenhouse Worker",
        "Hatchery Technician", "Beekeeper",
    ],
    "managerial": [
        "Operations Manager", "Project Manager", "HR Manager",
        "Finance Manager", "IT Manager", "R&D Manager",
        "Plant Manager", "Store Manager", "Logistics Manager",
        "Sales Director", "Chief Executive", "Chief Financial Officer",
        "Chief Operating Officer", "Department Head", "Branch Manager",
    ],
    "public_safety": [
        "Police Officer", "Firefighter", "Paramedic", "Emergency Dispatcher",
        "Correctional Officer",
    ],
}

OCCUPATIONS = sum(OCCUPATION_FAMILIES.values(), [])

OCC_TO_FAMILY = {occ: fam for fam, occs in OCCUPATION_FAMILIES.items() for occ in occs}

# Calibration: family -> (mean fo prob, mean llm exposure)
FAMILY_BASELINE = {
    "clerical":               (0.85, 0.78),
    "production":             (0.78, 0.32),
    "construction":           (0.42, 0.18),
    "service":                (0.55, 0.38),
    "professional_cognitive": (0.18, 0.72),
    "education_health":       (0.20, 0.45),
    "creative":               (0.15, 0.58),
    "sales":                  (0.45, 0.55),
    "transport_logistics":    (0.78, 0.22),
    "ict_support":            (0.30, 0.65),
    "regulatory_admin":       (0.55, 0.62),
    "agriculture_extraction": (0.55, 0.20),
    "managerial":             (0.20, 0.55),
    "public_safety":          (0.30, 0.30),
}

TASK_TEMPLATES = [
    "process invoices", "draft contracts", "answer customer queries",
    "operate machinery", "schedule appointments", "review documents",
    "diagnose issues", "design layouts", "write reports", "analyze data",
    "negotiate prices", "supervise staff", "deliver presentations",
    "transport materials", "test products", "compile records",
    "compose correspondence", "monitor systems", "configure software",
    "interpret regulations", "collect samples", "conduct surveys",
    "translate texts", "edit photos", "tune instruments",
    "plan logistics", "manage inventory", "lead training",
    "perform inspections", "handle complaints", "audit accounts",
    "assess risk", "draft policies", "calibrate equipment",
    "code applications", "debug systems", "deploy releases",
    "research literature", "model outcomes", "forecast demand",
    "interview applicants", "evaluate performance", "settle disputes",
    "issue permits", "process payroll", "reconcile balances",
    "draft proposals", "moderate forums", "curate collections",
    "compose music", "prepare meals", "clean facilities",
    "secure premises", "respond to emergencies", "operate vehicles",
    "navigate routes", "weld components", "assemble parts",
    "stitch fabrics", "sort packages", "load cargo",
    "polish surfaces", "frame walls", "install fixtures",
    "lay tiles", "wire circuits", "vent ducts",
    "treat patients", "advise clients", "tutor students",
    "explain results", "summarize sources", "annotate datasets",
    "label samples", "tag images", "transcribe audio",
    "operate cranes", "guide visitors", "stock shelves",
    "scan barcodes", "approve claims", "underwrite policies",
    "broker deals", "schedule shifts", "approve budgets",
    "draft slides", "prepare briefings", "negotiate terms",
    "audit code", "verify identity", "cross-check records",
    "quantify damage", "compile evidence", "test water samples",
    "inspect food", "calibrate sensors", "tune algorithms",
    "supervise robots", "operate drones", "design interfaces",
    "compose campaigns", "draft press releases", "produce videos",
    "render animations", "tag metadata", "translate manuals",
    "screen candidates", "match resumes", "rank suppliers",
    "issue tickets", "verify visas", "stamp passports",
    "validate orders", "check shipments", "track deliveries",
    "tune engines", "rotate tires", "patch roofs",
    "service elevators", "maintain pumps", "test alarms",
    "explain coverage", "demonstrate features", "test prototypes",
    "set prices", "approve credit", "review applications",
    "issue licenses", "register entities", "stamp permits",
    "respond to incidents", "rescue victims", "secure perimeters",
    "calibrate gauges", "service hydraulics", "test valves",
    "inspect rigs", "monitor pressure", "log telemetry",
    "tune furnaces", "anneal metal", "draw wire",
    "press steel", "weld pipelines", "lay pipes",
    "harvest crops", "feed livestock", "prune trees",
]
TASK_TEMPLATES = TASK_TEMPLATES[:150]


def _sample_task_score(family_mean: float, rng: np.random.Generator) -> float:
    val = rng.normal(family_mean, 0.12)
    return float(np.clip(val, 0.0, 1.0))


def make_panel(seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for occ in OCCUPATIONS:
        fam = OCC_TO_FAMILY[occ]
        fo_mean, llm_mean = FAMILY_BASELINE[fam]
        emp = int(rng.integers(2_000, 250_000))
        wage = float(rng.normal(60_000 if fam in ("professional_cognitive", "ict_support", "managerial") else 38_000, 8_000))
        for task in TASK_TEMPLATES:
            rows.append(
                {
                    "occupation": occ,
                    "task": task,
                    "fo_automation_prob": _sample_task_score(fo_mean, rng),
                    "llm_exposure_score": _sample_task_score(llm_mean, rng),
                    "employment_count": emp,
                    "wage": max(wage, 12_000.0),
                }
            )
    return pd.DataFrame(rows)


def make_skill_matrix(seed: int = 100) -> pd.DataFrame:
    """16-dim skill-cluster summary per occupation, used by the pathway recommender."""
    rng = np.random.default_rng(seed)
    cluster_names = [
        "math_quant", "linguistic", "creative", "mechanical", "interpersonal",
        "leadership", "manual_dexterity", "spatial", "perception", "memory",
        "complex_problem", "social_perceptiveness", "negotiation",
        "instructing", "operations_analysis", "programming",
    ]
    rows = []
    for occ in OCCUPATIONS:
        fam = OCC_TO_FAMILY[occ]
        # Family-conditioned base vector
        base = {c: float(rng.normal(0.5, 0.1)) for c in cluster_names}
        if fam == "professional_cognitive":
            base["math_quant"] += 0.3; base["complex_problem"] += 0.3
        elif fam == "creative":
            base["creative"] += 0.4; base["linguistic"] += 0.2
        elif fam == "ict_support":
            base["programming"] += 0.4; base["operations_analysis"] += 0.2
        elif fam == "production" or fam == "construction":
            base["mechanical"] += 0.3; base["manual_dexterity"] += 0.3
        elif fam == "service":
            base["interpersonal"] += 0.2
        elif fam == "managerial":
            base["leadership"] += 0.3; base["negotiation"] += 0.2
        elif fam == "education_health":
            base["instructing"] += 0.3; base["social_perceptiveness"] += 0.3
        for k in base:
            base[k] = float(np.clip(base[k] + rng.normal(0, 0.05), 0, 1))
        rows.append({"occupation": occ, **base})
    return pd.DataFrame(rows)


def write_processed() -> tuple[pd.DataFrame, pd.DataFrame]:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    panel = make_panel()
    skill = make_skill_matrix()
    panel.to_parquet(PROCESSED / "occupation_task_panel.parquet", index=False)
    skill.to_parquet(PROCESSED / "skill_matrix.parquet", index=False)
    return panel, skill


if __name__ == "__main__":
    panel, skill = write_processed()
    print(f"wrote {len(panel):,} rows -> data/processed/occupation_task_panel.parquet")
    print(f"wrote {len(skill):,} rows -> data/processed/skill_matrix.parquet")
