"""Every assumption a SEA sales leader might want to argue with lives here, in one place.

Change a weight, re-run `python -m radar.build`, and the ranking and dashboard update.
"""

# How the 0-100 score is split. Must add up to 100.
WEIGHTS = {
    "segment_fit": 25,      # how close the firm is to Aikido's proven buyer: engineering-led teams shipping code daily
    "scale": 20,            # size of the engineering org = deal size and expansion room
    "timing": 20,           # recent public triggers (funding, licence, expansion, security hiring), decayed by age
    "compliance": 15,       # regulator or audit pressure that forces proof of secure development (MAS TRM, OJK, BNM RMiT...)
    "market_priority": 10,  # Singapore hub first, then markets with live Aikido references
    "reference_pull": 10,   # a named Aikido customer in the same market and segment makes the next deal easier
}

SEGMENT_FIT = {
    "fintech": 1.00,        # payments, digital banks, lenders, brokers: regulated and shipping fast
    "digital_native": 0.95, # marketplaces, super-apps, travel, proptech: big dev teams, multi-tool sprawl
    "b2b_saas": 0.90,       # SaaS selling to enterprises: SOC 2 / ISO 27001 questionnaires on every deal
    "crypto": 0.85,         # licensed exchanges and digital-asset firms: high attack surface, MAS DPT rules
    "enterprise": 0.70,     # telcos and conglomerate digital arms: bigger cycles, procurement, cloud posture
}

SEGMENT_LABEL = {
    "fintech": "Fintech / digital bank",
    "digital_native": "Digital native / marketplace",
    "b2b_saas": "B2B SaaS",
    "crypto": "Crypto / digital assets",
    "enterprise": "Telco / enterprise digital",
}

# Singapore is Aikido's APAC HQ. Indonesia has two public case studies (Faspay, Petrosea);
# the Philippines has Globe Telecom. The rest are open ground.
MARKET_PRIORITY = {"SG": 1.00, "ID": 0.90, "PH": 0.85, "MY": 0.80, "TH": 0.75, "VN": 0.70}
MARKET_LABEL = {"SG": "Singapore", "ID": "Indonesia", "MY": "Malaysia", "PH": "Philippines", "TH": "Thailand", "VN": "Vietnam"}

# Compliance pressure by regime. 1.0 = a regulator expects documented secure development and testing.
COMPLIANCE = {
    "mas_trm": 1.00,    # MAS Technology Risk Management Guidelines (Singapore FIs)
    "ojk_bi": 1.00,     # OJK and Bank Indonesia IT risk rules (Indonesian banks, payments, brokers)
    "bnm_rmit": 1.00,   # BNM Risk Management in Technology (Malaysian FIs)
    "bsp": 0.95,        # BSP IT risk circulars (Philippine banks and e-money issuers)
    "bot": 0.95,        # Bank of Thailand IT risk rules
    "sbv": 0.90,        # State Bank of Vietnam information system security rules
    "mas_dpt": 0.90,    # MAS digital payment token / crypto licensing
    "soc2_iso": 0.70,   # selling to enterprises: SOC 2 / ISO 27001 asked on every deal
    "listed": 0.65,     # listed company: board-level cyber disclosure and audit
    "pdpa": 0.50,       # consumer data under SG PDPA, ID PDP Law, TH PDPA, VN PDPL
}
COMPLIANCE_LABEL = {
    "mas_trm": "MAS TRM Guidelines",
    "ojk_bi": "OJK / Bank Indonesia IT risk rules",
    "bnm_rmit": "BNM RMiT",
    "bsp": "BSP IT risk circulars",
    "bot": "Bank of Thailand IT risk rules",
    "sbv": "State Bank of Vietnam IT security rules",
    "mas_dpt": "MAS DPT licensing (crypto)",
    "soc2_iso": "SOC 2 / ISO 27001 for enterprise buyers",
    "listed": "Listed-company cyber governance",
    "pdpa": "Personal data law (PDPA / PDP Law / PDPL)",
}

# Trigger weights. A trigger's value halves every HALF_LIFE_DAYS.
TRIGGER_WEIGHT = {
    "funding": 1.0,            # new money = more engineers, more code, a security budget line
    "regulatory": 0.8,         # new licence, new rule or audit finding: proof of secure SDLC needed
    "security_hiring": 0.8,    # open AppSec / DevSecOps / security engineer roles: a sponsor exists
    "expansion": 0.6,          # new market, product line, IPO or listing: more surface, more scrutiny
    "leadership_change": 0.6,  # new CTO / CISO / VP Eng: first 100 days are when tools get chosen
    "aikido_reference": 0.5,   # named Aikido customer: expansion signal
    "competitor_signal": 0.5,  # mentions Snyk, Checkmarx, Veracode, SonarQube, GHAS, Wiz, Semgrep
    "security_incident": 0.4,  # public incident in the sector: use the risk category, never the event, in outreach
}
HALF_LIFE_DAYS = 120
TIMING_CAP = 1.6

# Fit by engineering scale band. Aikido wins fastest with 100-500 developers: big enough for a real deal,
# small enough to skip a year of procurement. The very largest often run in-house tooling, so they score a little lower.
SCALE_FIT = {1: 0.35, 2: 0.60, 3: 0.85, 4: 1.00, 5: 0.85}

# Rough developers per scale band (engineering headcount in the region), for pipeline sizing only.
DEVS_BY_SCALE = {1: 15, 2: 40, 3: 120, 4: 400, 5: 1200}
# Effective USD per developer per year for pipeline maths. Planning assumption: Aikido sells flat tiers
# (Pro is $600 a month for 10 users at list, Dec 2026), and enterprise deals land lower per head.
DEFAULT_DEV_PRICE_USD = 360

TIERS = [(72, "A"), (62, "B"), (0, "C")]


def route_for(scale_band: int, status: str) -> str:
    """Who works the account. Small teams start on the free tier; the AE owns the upgrade."""
    if status.startswith("customer"):
        return "Account Manager (expand)"
    if scale_band >= 4:
        return "SEA AE + Solutions Engineer"
    if scale_band == 3:
        return "SEA AE"
    return "Free tier -> AE upgrade"


# Entry personas by segment: titles only, never named people.
PERSONAS = {
    "fintech": ["CISO / Head of Technology Risk", "VP Engineering", "Head of Platform / DevOps"],
    "digital_native": ["VP Engineering / CTO", "Head of Security / AppSec lead", "Engineering Manager, Platform"],
    "b2b_saas": ["CTO / co-founder", "Head of Security & Compliance", "VP Engineering"],
    "crypto": ["CISO", "CTO", "Head of Compliance (MAS / SC licence)"],
    "enterprise": ["Group CISO", "Head of Digital / DevOps CoE", "Head of Cloud Platform"],
}

# What to lead with (the entry wedge), by segment. Aikido modules from its public product pages.
WEDGE = {
    "fintech": "Code + Cloud: SAST, SCA, secrets and IaC in every pull request, with audit-ready reports mapped to the local regulator. Add the AI pentest before the next licence or audit cycle.",
    "digital_native": "Consolidation: one platform for SAST, SCA, secrets, containers and cloud posture, with reachability and auto-triage cutting the noise. AutoFix pull requests win the developers.",
    "b2b_saas": "Compliance wedge: Aikido feeds SOC 2 / ISO 27001 evidence tools and answers the security questionnaire. Start on the free tier, upgrade when the first enterprise deal asks.",
    "crypto": "Supply chain first: malware and secrets detection in dependencies, runtime protection (Zen) on public APIs, and continuous AI pentesting for the licence file.",
    "enterprise": "Land one digital unit or app team on cloud posture and container scanning, prove the noise cut against the incumbent, then expand by business unit.",
}

DISPLACE = {
    "fintech": "Usually Checkmarx or Veracode for SAST plus Snyk for open source. Faspay (Jakarta) tried both before Aikido: lead with one bill, faster scans and fewer false positives.",
    "digital_native": "Snyk per-developer pricing grows with headcount; GitHub Advanced Security is billed per committer and stops at code. Show the flat tier and the cloud and container coverage they lack.",
    "b2b_saas": "Often SonarQube plus a free scanner, or nothing. Aikido sits next to SonarQube on day one and replaces its security rules later (Petrosea's path).",
    "crypto": "Semgrep or in-house tooling plus a yearly manual pentest. Pitch continuous AI pentesting and runtime protection as cheaper than the next manual test.",
    "enterprise": "Wiz or Prisma Cloud at the top, legacy SAST in the app teams. Do not fight Wiz on cloud; win the code-to-cloud developer workflow they don't cover.",
}

TRIGGER_ANGLE = {
    "funding": "New money: engineering headcount grows faster than the security team. Aikido covers the gap without a hire.",
    "regulatory": "Regulator pressure: they need proof of secure development before the next audit.",
    "security_hiring": "Hiring AppSec / DevSecOps: a sponsor exists and budget is forming. Get in before the tool choice.",
    "expansion": "Expanding: more markets and products mean more code, more cloud and more scrutiny.",
    "leadership_change": "New technology leader: first 100 days are when the security stack is reviewed.",
    "aikido_reference": "Existing Aikido customer: expand to more teams, repos and modules.",
    "competitor_signal": "Using or reviewing a competing tool: offer a side-by-side on their own repos.",
    "security_incident": "Sector risk is in the news: talk about the risk category, never the event itself.",
}

# Public regulator sites to confirm a firm's licence before outreach (firm-level only).
REGULATOR_REGISTER = {
    "SG": "https://eservices.mas.gov.sg/fid",
    "ID": "https://www.ojk.go.id/",
    "MY": "https://www.bnm.gov.my/",
    "PH": "https://www.bsp.gov.ph/",
    "TH": "https://www.bot.or.th/",
    "VN": "https://www.sbv.gov.vn/",
}

# News keywords that tag a headline with a trigger type (used by the live collector).
NEWS_RULES = [
    ("funding", ["raises", "series a", "series b", "series c", "series d", "funding round", "secures $", "secures us$", "investment from"]),
    ("regulatory", ["licence", "license", "mas ", "ojk", "bank negara", "bsp ", "bank of thailand", "state bank of vietnam", "regulator", "compliance"]),
    ("expansion", ["ipo", "listing", "expands to", "launches in", "enters", "acquires", "acquisition", "new market"]),
    ("leadership_change", ["appoints", "names new", "new cto", "new ciso", "chief technology officer", "chief information security"]),
    ("competitor_signal", ["snyk", "checkmarx", "veracode", "sonarqube", "wiz", "semgrep", "github advanced security", "prisma cloud"]),
    ("security_incident", ["breach", "data leak", "cyberattack", "ransomware", "hacked", "vulnerability exploited"]),
]

SECURITY_JOB_KEYWORDS = ["security", "appsec", "devsecops", "application security", "cloud security", "penetration", "pentest", "sre", "platform engineer"]
