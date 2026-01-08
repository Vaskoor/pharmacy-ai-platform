# Drug interaction screening — rule table over common interacting classes.
# Severity model: contraindicated > major > moderate > minor.

from dataclasses import dataclass


@dataclass
class Interaction:
    drug_a: str
    drug_b: str
    severity: str
    mechanism: str
    action: str


INTERACTION_TABLE = [
    Interaction("warfarin", "aspirin", "major", "additive bleeding risk", "avoid combination; use paracetamol"),
    Interaction("warfarin", "ibuprofen", "major", "antiplatelet effect plus GI injury", "avoid combination"),
    Interaction("metformin", "alcohol", "major", "lactic acidosis risk", "avoid binge drinking"),
    Interaction("ciprofloxacin", "calcium", "moderate", "chelation reduces absorption", "separate doses by 2 hours"),
    Interaction("levodopa", "iron", "moderate", "reduced levodopa absorption", "separate doses"),
    Interaction("amlodipine", "grapefruit", "moderate", "cyp3a4 inhibition raises levels", "avoid grapefruit juice"),
    Interaction("sertraline", "tramadol", "major", "serotonin syndrome risk", "monitor or avoid combination"),
    Interaction("methotrexate", "nsaid", "major", "reduced clearance, toxicity", "avoid combination"),
    Interaction("fluconazole", "statin", "moderate", "raised statin levels", "cap statin dose or switch"),
    Interaction("digoxin", "furosemide", "minor", "hypokalemia sensitizes digoxin", "monitor potassium"),
]


def normalize(name):
    return (name or "").strip().lower()


def check_pair(a, b):
    na, nb = normalize(a), normalize(b)
    for it in INTERACTION_TABLE:
        pair = {normalize(it.drug_a), normalize(it.drug_b)}
        if na and nb and {na, nb} == pair:
            return it
    return None


def screen(meds):
    # Screen a medication list; returns ordered findings, worst first.
    order = {"contraindicated": 0, "major": 1, "moderate": 2, "minor": 3}
    findings = []
    seen = set()
    cleaned = [normalize(m) for m in meds if normalize(m)]
    for i in range(len(cleaned)):
        for j in range(i + 1, len(cleaned)):
            hit = check_pair(cleaned[i], cleaned[j])
            if hit and (hit.drug_a, hit.drug_b) not in seen:
                seen.add((hit.drug_a, hit.drug_b))
                findings.append({
                    "drugs": sorted([hit.drug_a, hit.drug_b]),
                    "severity": hit.severity,
                    "mechanism": hit.mechanism,
                    "action": hit.action,
                })
    findings.sort(key=lambda f: order.get(f["severity"], 9))
    return findings
