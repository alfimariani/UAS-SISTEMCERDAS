
from .knowledge_base import (
    categorize,
    RISK_RULES,
    SUPPORT_RULES
)


def forward_chaining(data):
    facts = categorize(data)

    active_risk_rules = []
    for rule in RISK_RULES:
        if rule["condition"](facts):
            active_risk_rules.append(rule)

    active_support_rules = []
    for rule in SUPPORT_RULES:
        if rule["condition"](facts):
            active_support_rules.append(rule)

    risk_count = len(active_risk_rules)

    if risk_count <= 1:
        risk_level = "Rendah"
        conclusion = (
            "Faktor risiko akademik yang teridentifikasi relatif sedikit."
        )
    elif risk_count == 2:
        risk_level = "Sedang"
        conclusion = (
            "Terdapat beberapa faktor yang perlu diperhatikan "
            "untuk mendukung performa akademik."
        )
    else:
        risk_level = "Tinggi"
        conclusion = (
            "Terdapat beberapa faktor risiko yang perlu mendapatkan "
            "perhatian dan penanganan."
        )

    recommendations = []

    for rule in active_risk_rules + active_support_rules:
        recommendations.append(rule["recommendation"])

    recommendations = list(dict.fromkeys(recommendations))

    activated_rules = []

    for rule in active_risk_rules + active_support_rules:
        activated_rules.append({
            "kode": rule["code"],
            "aturan": rule["description"],
            "kesimpulan": rule["result"]
        })

    return {
        "facts": facts,
        "risk_count": risk_count,
        "risk_level": risk_level,
        "conclusion": conclusion,
        "activated_rules": activated_rules,
        "recommendations": recommendations
    }
