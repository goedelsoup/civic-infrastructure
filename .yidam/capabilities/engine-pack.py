"""engine-pack: the corpus's models, parameters, effects and lifecycle costs, as city-engine reads them.

Writes $YIDAM_OUT/.yidam/computed/engine-pack.json against city-engine's
schema/engine-pack.schema.json (pack_format 1), and
$YIDAM_OUT/.yidam/computed/engine-pack-omissions.yml naming every parameter node and model left
out, and every lifecycle-cost node or row left out, with the reason. Standard library only; deterministic for a given input tree.

Two parts, held to one rule:
- Models and parameter sets are generated from the `parameter` class: every parameter node at
  `verified` or `inference` whose unit and distribution the schema can carry, grouped by the
  model it is a parameter-of and by its `parameter_set`. The generated half is traffic-design's,
  read against this corpus's `model_type` in place of `model_family`.
- Formulation sources and effects are curated below. No model here tags its `formulation`
  property, so each model's source is the tagged sentence of its description that states the
  form; and the corpus states its effects as prose. No scenario or fixture is curated: none of
  the figures the corpus reports can yet be run from exported parameters (see the decision).
- Lifecycle costs are curated: which nodes, in which money unit and at which tier, and what to
  quote. Each value is read from its node, and each scope is the node's cost_basis verbatim.
Every source the pack records, generated or curated, is checked as city-engine's check-spans
checks it: the span appears verbatim in the node file, a text carrying the tier's tag lies
within 600 bytes of it, and no span carries [open]. A curated entry that fails stops the run; a
generated parameter that fails is omitted and listed.

The method is in .yidam/decisions/engine-pack.yml.
"""

import json
import os
import re

CORPUS = ".yidam/corpus/"
CORPUS_NAME = "civic-infrastructure"
REACH = 600  # city-engine crates/pack/src/spans.rs TIER_SPAN_REACH, bytes

# Corpus unit → schema unit, as traffic-design maps them. A unit not here has no SI conversion
# in the engine, and its parameter is omitted rather than passed through.
UNITS = {
    "m": "m",
    "s": "s",
    "m/s": "m/s",
    "km/h": "km/h",
    "m/s²": "m/s^2",
    "dimensionless": "1",
    "s/s": "1",
    "P/m²": "1/m^2",
    "s⁻¹": "1/s",
    # Widened at city-engine 097b804: the schema spelling for each spelling a node may use. The
    # family's spellings are all listed, though only `days` and `°C` occur here at the time of
    # writing. `g/km` is left out: it maps to g/(veh*km) only where a node says per vehicle.
    "%": "%",
    "percent": "%",
    "ft": "ft",
    "mi": "mi",
    "mile": "mi",
    "d": "d",
    "days": "d",
    "yr": "yr",
    "years": "yr",
    "°C": "degC",
    "µg/m3": "ug/m^3",
    "µg/m³": "ug/m^3",
    "dB": "dB",
    "dB/°C": "dB/degC",
    "g km-1 vehicle-1": "g/(veh*km)",
    "minutes/week": "min/week",
    # Widened at the transformer-thermal-inputs phase for C57.91's winding and oil time constants.
    "min": "min",
    "minutes": "min",
    # Widened at city-engine 1dcd837. What is counted (residents, jobs, line-stops) is the
    # parameter's name, not its unit. A compound unit built on these, such as `ln ratio per unit
    # SGF`, is not mapped.
    "per inch": "1/in",
    "1/in": "1/in",
    "per ft": "1/ft",
    "1/ft": "1/ft",
    "per year": "1/yr",
    "1/yr": "1/yr",
    "kelvin": "K",
    "K": "K",
    "persons per vehicle": "persons/veh",
    "ln ratio": "ln",
    "index": "index",
    "count": "count",
    "line-stops": "count",
    "thousand residents": "thousands",
    "thousand jobs": "thousands",
    # Widened at city-engine e3b9628c for the Shamir–Howard base-year break rate, whose node gives
    # Kleiner and Rajani's km-1 year-1. The spelling maps; N(t0) stays out for its open standing.
    "per km per year": "1/(km*yr)",
    # Widened at city-engine 7f56928c and 00053a55 for HERS-ST's Table 4-9 thicknesses and the
    # AASHTO 1993 subgrade moduli. Each is a spelling: the figure stays in the node's inches or
    # psi, and the engine converts.
    "in": "in",
    "psi": "psi",
}

# Parameters whose source prints no unit. The node's unit stays `unstated`, because that is what
# the source gives. The omission names the unit the node itself reads it as, and that reading's
# standing, so city-engine sees which unit would be needed if the reading were settled. Each note
# restates the node's own prose; none is a finding of this step. The AASHTO layer coefficients
# a1–a3 left this table at the pavement-cost phase, for UNIT_READINGS, and Shamir–Howard N(t0)
# at the transformer-oil-time-constant phase, when the schema gained 1/(km*yr). It is empty, and
# kept for the next node whose unit the schema lacks.
UNSTATED = {}

# The note on the AASHTO layer coefficients a1–a3, which all rest on the same reading.
COEFFICIENT_NOTE = ("FHWA NHI-05-037 gives the coefficient no unit and the thickness in inches [verified]. "
                    "Per inch is the node's reading for the pack, so that SN is a pure number as HERS-ST "
                    "gives it [inference]; AASHTO's own reading is held open in the node. The node's unit "
                    "property is `unstated`.")

# Parameters whose unit, as paired with this value, rests on an [inference] in the node. The pack
# carries them at tier inference whatever the value's own standing: a value is no firmer than the
# unit it is read in. Each entry gives
# - `unit`: the node's reading, where the node's unit is `unstated` (B);
# - `span`: the description's sentence that states the value, in place of the property lines,
#   so the source points at the claim the value comes from;
# - `tier_span`: where given, the sentence that reads the unit, as the governing text; else the
#   first [inference] within reach;
# - `note`: what the value and the unit each rest on, with their tags.
UNIT_READINGS = {
    # The AASHTO layer coefficients, read per inch at the pavement-cost phase (decision
    # engine-pack, `pavement-cost`). The span is the value sentence and the governing text the
    # node's reading, which follows it.
    "parameter/aashto-1993-flexible-structural-number-a1.yml": {
        "unit": "1/in",
        "span": "flexible sections: a1 = 0.44.",
        "tier_span": "How the engine pack reads it: per inch (1/in), so that SN is a pure number whose logarithm\n"
                     "  the design equation takes [inference]",
        "note": COEFFICIENT_NOTE,
    },
    "parameter/aashto-1993-flexible-structural-number-a2.yml": {
        "unit": "1/in",
        "span": "flexible sections: a2 = 0.14.",
        "tier_span": "How the engine pack reads it: per inch (1/in), so that SN is a pure number whose logarithm\n"
                     "  the design equation takes [inference]",
        "note": COEFFICIENT_NOTE,
    },
    "parameter/aashto-1993-flexible-structural-number-a3.yml": {
        "unit": "1/in",
        "span": "flexible sections: a3 = 0.11.",
        "tier_span": "How the engine pack reads it: per inch (1/in), so that SN is a pure number whose logarithm\n"
                     "  the design equation takes [inference]",
        "note": COEFFICIENT_NOTE,
    },
    # NHI's design a2, beside the Road Test's in the same set: with a1 and m2 it reproduces the
    # baseline structure that Table 6-1 prices.
    "parameter/aashto-1993-flexible-structural-number-a2-base-40000-psi.yml": {
        "unit": "1/in",
        "span": "granular base: a2 = 0.18.",
        "tier_span": "The pack reads it per inch (1/in), so that SN is a pure number [inference]",
        "note": "FHWA NHI-05-037 Table 6-2 gives 0.18 with no unit [verified]; per inch is the node's reading "
                "for the pack [inference]. The node's unit property is `unstated`.",
    },
    # HERS's SN-after-improvement coefficients, in SN and SN per inch of D_f.
    "parameter/hers-pavement-improvement-newsnc1.yml": {
        "unit": "1",
        "span": "SN = NEWSNC1 + NEWSNC2 × D_f, default 1.5.",
        "tier_span": "to 6.0 (p. 5-1, note 1); read so, it is dimensionless [inference]",
        "note": "HERS-ST 2005 Eq. 4.1 gives 1.5 with no unit [verified]; in the units of SN, read as a pure "
                "number, it is dimensionless [inference]. The node's unit property is `unstated`.",
    },
    "parameter/hers-pavement-improvement-newsnc2.yml": {
        "unit": "1/in",
        "span": "SN = NEWSNC1 + NEWSNC2 × D_f, default 0.75.",
        "tier_span": "The source gives it no unit, and D_f in inches. With SN a pure number it is per inch\n"
                     "  [inference]",
        "note": "HERS-ST 2005 Eq. 4.1 gives 0.75 with no unit and D_f in inches [verified]; per inch is the "
                "node's reading [inference]. The node's unit property is `unstated`.",
    },
    "parameter/ieee-c57-91-insulation-aging-acceleration-b.yml": {
        "unit": "K",
        "span": "The source prints 15000 with no unit. That it is in kelvin follows from its division by",
        "note": "Neither restatement held (Dong, Nassif and Li 2019; Majzoobi, Mahoor and Khodaei 2017) "
                "prints a unit for B. K is the node's reading from the division by θ_H + 273 [inference]; "
                "the value itself is [verified]. The node's unit property is `unstated`.",
    },
    # Kleiner and Rajani print A per year, but not this range, which Kutyłowska prints with no
    # unit. Her quoted range lies 610 bytes from the start of the line holding the tag on her
    # unit reading, so the whole sentence is the governing text.
    "parameter/shamir-howard-exponential-break-model-a.yml": {
        "span": "\"Coefficient 'a' varies in the range of 0.05 - 0.15\"",
        "tier_span": "The source gives no unit for a. With t in years the exponent is dimensionless only if a is\n"
                     "  per year [inference]",
        "note": "The range is Kutyłowska 2015 §3 [verified]. She prints no unit; with t in years a is per "
                "year [inference]. Kleiner and Rajani 2001 and 2002 print A in year-1 [verified], but not "
                "this range, and that per year is Shamir and Howard's own unit is [inference]. No source "
                "prints the range with its unit.",
    },
}

# Unit spellings a node states but the schema has no unit for, read onto a schema unit by an
# [inference] the node itself states. Unlike UNIT_READINGS, these go by spelling, not by node:
# every parameter in the spelling is carried at tier inference, governed by the first
# [inference] within reach of its value, which is the node's own reading of the unit.
SPELLING_READINGS = {
    # A truck factor counts 18-kip standard-axle passes per vehicle pass (FHWA NHI-05-037 Eq. C.4:
    # "the number of 18 kip ESALs per truck"). Read as a ratio of counts it is dimensionless,
    # which is also how city-engine's own defaults carry it.
    "ESALs per vehicle": {
        "unit": "1",
        "note": "The source gives 18-kip ESALs per vehicle; the schema has no ESAL unit. Carried as "
                "dimensionless, a count of standard-axle passes per vehicle pass, which is the node's "
                "reading [inference]; the value itself is as its source prints it.",
    },
}

# model_type → the levels the model serves. Both types held here are closed-form relations
# evaluated per asset or pavement section, with no network loading and no agents, so the engine
# runs them citywide and analytically. hydraulic, hydrologic, electrical and statistical have no
# model yet and are left unmapped: a model of those types is omitted until the decision maps it.
FIDELITY = {
    "structural": ["macro"],
    "deterioration": ["macro"],
}

# ── curated ───────────────────────────────────────────────────────────────────

AASHTO = "model/aashto-1993-flexible-structural-number.yml"
C5791 = "model/ieee-c57-91-insulation-aging-acceleration.yml"
SHAMIR = "model/shamir-howard-exponential-break-model.yml"
PAVEMENT_LOSS = "failure-mode/flexible-pavement-serviceability-loss.yml"
INSULATION_AGING = "failure-mode/transformer-insulation-thermal-aging.yml"
UNTAGGED = "The formulation property carries no tag; this is the description's tagged statement of the form."


def src(node, span, tier_span=None, note=None):
    s = {"node": node, "span": span}
    if tier_span is not None:
        s["tier_span"] = tier_span
    if note is not None:
        s["note"] = note
    return s


# Used only where no formulation line carries a tag (all three models, at the time of writing).
FORMULATIONS = {
    AASHTO: src(AASHTO, "the 1986 Guide and carried unchanged into the 1993 Guide for new design",
                "engineering.md)) [verified]", UNTAGGED),
    C5791: src(C5791, "The thermal model of IEEE C57.91-2011 for mineral-oil-immersed transformers.",
               "1805-00630.md) [verified]", UNTAGGED),
    SHAMIR: src(SHAMIR, "restated as λ(t) = λ(t0)·e^{a·(t−t0)}",
                "[verified]. The 1979 paper itself is not held", UNTAGGED),
}

EFFECTS = [
    {"id": "axle-loading-lowers-pci", "cause": "load-condition/traffic-loading-esal.yml",
     "mechanism": PAVEMENT_LOSS, "measure": "service-level-measure/pavement-condition-index.yml",
     "sign": "decrease", "tier": "inference",
     "source": src(PAVEMENT_LOSS,
                   "The progressive loss of ride quality and structural integrity in an asphalt pavement under\n  repeated axle loading",
                   "surveys report the same deterioration as falling\n  PCI [inference]",
                   "The node's drivers name cumulative heavy-axle loading, in ESALs [inference]; no magnitude is held.")},
    {"id": "peak-load-aging-raises-saidi", "cause": "load-condition/distribution-transformer-peak-load.yml",
     "mechanism": INSULATION_AGING, "measure": "service-level-measure/saidi.yml",
     "sign": "increase", "tier": "inference",
     "source": src(INSULATION_AGING,
                   "consequence: Outage to all customers served by the unit until it is replaced; replacement cost of the unit [inference].",
                   note="Aging is accelerated when load drives the hottest-spot above reference, until the unit "
                        "is lost [inference]; the outage it causes raises SAIDI. No magnitude on SAIDI is held.")},
]

SCENARIOS = []
FIXTURES = []

# ── lifecycle costs ──────────────────────────────────────────────────────────
# Curated, in the order the decision gives. Each entry names the node, its money unit, its tier
# and what to quote; the value is read from the node — `amount_low`, or for `rows` the node's own
# table rows, each `| key | value |` — never typed here. The scope is always the node's
# `cost_basis` quoted verbatim, governed by `scope_tier_span`. Every lifecycle-cost node that is
# not here has its reason in COSTS_LEFT_OUT, and a node in neither stops the run.

LC = "lifecycle-cost/"
HERS_CITE = {"resurfacing": "§6.2, Eq. 6.3, p. 6-3) [verified]", "reconstruction": "§6.2, Eq. 6.15, p. 6-3) [verified]",
             "add-lane": "§6.2, Eq. 6.7, p. 6-3) [verified]", "realignment": "§6.3, Eq. 6.21, p. 6-3) [verified]"}
# Added at the street-build-cost phase. HERS prices no road where none was; each node says so, and
# the scope note carries that beside its quoted cost_basis.
HERS_SCOPE_NOTE = {
    "add-lane": "One lane added beside lanes priced by another column, incremental to them; not a street "
                "where none was [inference].",
    "realignment": "Every lane after improvement laid on a new alignment, right-of-way included, in place of "
                   "a road in service; the nearest HERS line to a street where none was, and not that "
                   "cost [inference].",
}
HERS_SCOPE = 'or non-construction costs" [verified]'
HERS_KEYS = ["small urban", "small urbanized", "large urbanized"]
# Added at the hers-2016-costs phase: FHWA's re-estimate in the 24th C&P Report, beside the 2002
# lines (the decision's item 4), under its own prefix so a prefix read of the 2002
# lines still finds one.
CP24_CITE = {w: f"Exhibit {e}, p. {p}) [verified]" for w, e, p in (
    ("resurfacing", "A-6", "A-8"), ("reconstruction", "A-6", "A-8"), ("add-lane", "A-8", "A-10"), ("new-alignment", "A-8", "A-10"))}
CP24_KEYS = HERS_KEYS + ["major urbanized"]
CP24_SCOPE = 'costs include or exclude [verified]'
CP24_NOTE = {
    "resurfacing": "Exhibit A-6, Resurface Existing Lane, in thousands of 2016 dollars by urban area size; the values are the exhibit's.",
    "reconstruction": "Exhibit A-6, Typical Reconstruction, Reconstruct Existing Lane; the exhibit's Total Reconstruction "
                      "head is quoted in the node and not exported, and the appendix defines neither.",
    "add-lane": "Exhibit A-8, Add Lane If No Obstacles (Normal Cost); the obstacle columns A–G are held in the node's prose.",
    "new-alignment": "Exhibit A-8, New Construction, New Alignment (Normal); New Alignment (High) is held in the node's prose.",
}
CP24_SCOPE_NOTE = {
    "add-lane": "One lane added; not a street where none was [inference].",
    "new-alignment": "Constructing on a new alignment, which the appendix does not say includes a road where none "
                     "was; the nearest 24th-edition line to a street where none was, and not that cost [inference].",
}
MD_YEAR = "That the price level is 2002's rests on the table's citation [inference]."
MD_SCOPE = "baseline built from it [inference]"
LUBBOCK_CITE = "mylubbock-us.md)) [verified]"
LUBBOCK_SCOPE = "so it would likely cost more per foot [inference]"
WALSKI_CITE = "fulltext.md) Table 5-1) [verified]"
WALSKI_SCOPE = "and profit, without specifications or inspection [verified]"
PHL = LC + "philadelphia-water-main-replacement-cost-per-mile-2018.yml"
PHL_YEAR = "Taking July 2018 as the price-year is [inference]"
FW = LC + "fort-worth-cast-iron-water-main-replacement-estimate-2023.yml"
FW_CITE = "fortworthtexas-gov-files.md) p. 2) [verified]"

COSTS = (
    [{"node": LC + f"maryland-{m}-in-place-unit-cost-2002.yml", "unit": "USD2002/lane-mi*in", "tier": "inference",
      "span": f"of thickness: ${v}", "tier_span": MD_YEAR, "scope_tier_span": MD_SCOPE,
      "note": "The price is 2002's by the table's citation, \"(MDSHA, 2002)\", not by a stated price year: "
              "the tier is held at inference for that reading.",
      "scope_note": "Materials in place only: a section priced from these lines is below what building a street costs [inference]."}
     for m, v in (("hot-mix-asphalt", "14,250"), ("graded-aggregate-base", "8,200"))]
    + [{"node": LC + f"us-hers-urban-{g}-{w}-cost-2002.yml", "unit": "1000 USD2002/lane-mi", "tier": "verified",
        "span": "in thousands of 2002 dollars per lane-mile", "tier_span": HERS_CITE[w],
        "rows": HERS_KEYS, "row_tier_span": HERS_CITE[w], "scope_tier_span": HERS_SCOPE,
        "note": "Table 6-1 gives each value in thousands of 2002 dollars, by urban area size; the values are the table's.",
        **({"scope_note": HERS_SCOPE_NOTE[w]} if w in HERS_SCOPE_NOTE else {})}
       for w in ("resurfacing", "reconstruction", "add-lane", "realignment")
       for g in ("interstate-freeway", "other-principal-arterial", "minor-arterial-collector")]
    + [{"node": LC + f"us-cp24-hers-urban-{g}-{w}-cost-2016.yml", "unit": "1000 USD2016/lane-mi", "tier": "verified",
        "span": "in thousands of 2016 dollars per lane mile", "tier_span": CP24_CITE[w],
        "rows": CP24_KEYS, "row_tier_span": CP24_CITE[w], "scope_tier_span": CP24_SCOPE,
        "note": CP24_NOTE[w],
        **({"scope_note": CP24_SCOPE_NOTE[w]} if w in CP24_SCOPE_NOTE else {})}
       for w in ("resurfacing", "reconstruction", "add-lane", "new-alignment")
       for g in ("other-principal-arterial", "minor-arterial", "major-collector", "minor-collector", "local")]
    + [{"node": LC + "florida-u18-urban-arterial-additional-lane-mill-resurface-estimate-2021.yml",
        "unit": "USD2021/lane-mi", "price_year_note": "October 2021, the model's \"October 2021 Update\"", "tier": "verified",
        "span": "$277,126.24, version 16-P, \"October 2021 Update\"",
        "tier_span": "programmanagement.md)) [verified]", "scope_tier_span": "for reference only [verified]",
        "note": "One additional lane-mile, not a whole project's; generic, not a cost anyone paid."}]
    + [{"node": LC + f"florida-{m}-urban-arterial-{slug}-new-construction-estimate-2021.yml",
        "unit": "USD2021/mi", "price_year_note": "October 2021, the model's \"October 2021 Update\"", "tier": "verified",
        "span": f"${v}, version {ver}, \"October 2021 Update\"",
        "tier_span": "programmanagement.md)) [verified]", "scope_tier_span": "for reference only [verified]",
        "note": "One mile of new road built where there was none, every lane of it; generic, not a cost anyone paid.",
        "scope_note": "No right of way, design, engineering or utility relocation, and no time to build [verified]."}
       for m, slug, v, ver in (("u01", "two-lane-undivided", "4,285,161.73", "16-P"),
                               ("u02", "three-lane-center-turn", "4,838,900.28", "16-P"),
                               ("u03", "four-lane-undivided", "5,263,198.95", "16-P"),
                               ("u07", "five-lane-center-turn", "6,106,970.11", "16-P"),
                               ("u08", "six-lane-divided", "9,009,892.98", "15-P"))]
    + [{"node": LC + f"lubbock-{d}-inch-water-main-aggregate-cost-2022.yml", "unit": "USD2022/ft",
        "price_year_note": "December 2022, the schedule's date of December 1, 2022", "tier": "verified",
        "span": f"${v} per foot", "tier_span": LUBBOCK_CITE, "scope_tier_span": LUBBOCK_SCOPE,
        "scope_note": "New main for pro rata charges, not renewal under built streets, which would likely "
                      "cost more per foot [inference]."}
       for d, v in (("4", "45.00"), ("6", "65.00"), ("8", "89.00"), ("10", "106.00"), ("12", "128.00"))]
    + [{"node": FW, "unit": "USD2023/ft", "price_year_note": "September 2023, the estimate's date", "tier": "verified",
        "span": "$350 to $900 per linear foot in September 2023, rising with diameter", "tier_span": FW_CITE,
        "rows": ["under 6 in", "6–8 in", "10–12 in", "14–16 in", "18–24 in", "over 24 in"], "row_tier_span": FW_CITE,
        "scope_tier_span": "that relaying costs more than new laying [inference]",
        "scope_note": "What the estimate includes (engineering, paving, service reconnection) is held open "
                      "in the node and is not quoted here."}]
    + [{"node": PHL, "unit": "USD2018/mi",
        "price_year_note": "July 2018, the article's date, read as the price year [inference]", "tier": "inference",
        "span": "one mile of water main replaced", "tier_span": PHL_YEAR,
        "keyed": [("distribution", "$1.75 million for 6–12 in. distribution mains", 1750000),
                  ("transmission", "$4.25 million for 16–93 in. transmission mains", 4250000)],
        "scope_tier_span": PHL_YEAR,
        "note": "The 48-inch main's $6 million a mile is left out: it is one main, inside the transmission band."}]
    + [{"node": LC + f"philadelphia-{d}-inch-water-main-relay-1982.yml", "unit": "USD1982/ft", "tier": "verified",
        "span": f"${v} per foot", "tier_span": WALSKI_CITE, "scope_tier_span": WALSKI_SCOPE,
        "note": "Walski's own adjustment to 1982 dollars with ENR for Philadelphia, not a conversion made here."}
       for d, v in (("8", "96.6"), ("12", "115.5"))]
)

PER_PROJECT = "priced per project, which none of the schema's per-units (lane-mi*in, lane-mi, ft, mi) carries"
PER_ROUNDABOUT = "priced per roundabout installation, which none of the schema's per-units (lane-mi*in, lane-mi, ft, mi) carries"
PER_YEAR = "priced per roundabout per year, which none of the schema's per-units (lane-mi*in, lane-mi, ft, mi) carries"
NATIONAL_NEED = "a national 20-year capital need, a total and not a per-unit cost"
COSTS_LEFT_OUT = {
    LC + "us-water-main-cleaning-and-lining-project-cost-1984.yml": PER_PROJECT,
    LC + "maryland-flexible-pavement-baseline-initial-construction-2002.yml":
        "the sum of the two layer prices at one structure; exported, it would carry the layer lines twice",
    LC + "us-drinking-water-transmission-distribution-need-2015.yml": NATIONAL_NEED,
    LC + "us-drinking-water-transmission-distribution-need-2021.yml": NATIONAL_NEED,
    LC + "placer-county-roundabout-illumination-annual-2023.yml": PER_YEAR,
    LC + "placer-county-roundabout-landscaping-annual-2023.yml": PER_YEAR,
    LC + "wisconsin-wis76-roundabout-annual-maintenance-2020.yml": PER_YEAR,
}
ROUNDABOUT = re.compile(r"roundabout")
PARTLY_LEFT_OUT = {PHL: "the 48-inch main's $6,000,000 a mile: one main, inside the 16–93 in. transmission band"}

# ── revenue rates ────────────────────────────────────────────────────────────
# Curated like the costs: which nodes, in which unit and at which tier, and what to quote. Values
# are read from the node — `amount_low` for a single rate, the node's own table rows for a lookup
# or for blocks — never typed here. A block's bounds are curated with its row and checked against
# the row's own text. The scope is the node's `rate_basis` verbatim, which carries its own tags.
# Every revenue-rate node not here has its reason in REVENUES_LEFT_OUT, and a node in neither
# stops the run.

RR = "revenue-rate/"
REVENUE_UNIT = re.compile(r"^(USD(19|20)[0-9]{2}/(account\*month|CCF)|USD/100 USD)$")
POINT_FIGURE = re.compile(r"[0-9][0-9,]*(?:\.[0-9]+)?")
REVENUE_PER = {"fixed": "account*month", "volumetric": "CCF", "ad-valorem": "100 USD"}
FW_RATES_CITE = "fortworthtexas-gov-files.md) p. 10) [verified]"
FW_BLOCKS = "which is [inference] from"
FT_INST = "revenue-instrument/fort-worth-property-tax.yml"
FW_CAPS = "$1.90, debt service included (p. 50) [verified]"
FW_GO_COUPONS = "carry coupon ranges of 2.0–5.0% (p. 95)\n  [verified]"
FW_USE_CITE = "monthly on average for sewer volumes\" (p. 9) [verified]"


def point(key, printed, unit, tier, span, tier_span=None, node=None, year=None):
    """A design point the source prints beside the rate. `printed` is the figure as the span
    writes it; the value is read from it, never typed, and the check holds it to the span."""
    return {"key": key, "printed": printed, "unit": unit, "tier": tier, "span": span,
            "tier_span": tier_span, "node": node, "year": year}


REVENUES = [
    {"node": RR + "fort-worth-water-service-charge-fixed-2025.yml", "unit": "USD2025/account*month", "tier": "verified",
     "span": "Fort Worth bills every water account a monthly service charge set by the size of its",
     "tier_span": FW_RATES_CITE,
     "rows": ['5/8" x 3/4"', '3/4" x 3/4"', '1"', '1 1/2"', '2"', '3"', '4"', '6"', '8"', '10"'],
     "row_tier_span": FW_RATES_CITE,
     "note": "The 2025 column of the report's table, by meter size; the 2026 recommendations in the same rows are not carried.",
     "points": [
         point("fixed_revenue_target", "30 percent", "%", "verified",
               "The utility targets water revenue\n  \"30 percent fixed to 70 percent variable\" (p. 3) [verified]"),
     ]},
    {"node": RR + "fort-worth-water-volume-rate-residential-2025.yml", "unit": "USD2025/CCF", "tier": "inference",
     "span": "CCF at $2.28, the next 12 at $3.19 — which is [inference] from",
     "blocks": [("first 6 CCF", 0, 6), (">6 to 18 CCF", 6, 18), (">18 to 30 CCF", 18, 30), (">30 CCF", 30, None)],
     "row_tier_span": FW_BLOCKS,
     "note": "Residential class only. The rates are the report's 2025 column [verified]; that each block applies to its "
             "slice of a month's use is the node's reading [inference], and the line is held there.",
     "points": [
         point("billed_water_usage", "10.09", "CCF", "verified",
               "customer was billed 10.09 CCF (7,545 gallons) monthly on average for water usage", FW_USE_CITE),
         point("billed_sewer_volume", "6.00", "CCF", "verified",
               "6.00\n  CCF (4,485 gallons) monthly on average for sewer volumes\" (p. 9) [verified]"),
     ]},
    {"node": RR + "fort-worth-property-tax-ad-valorem-2025.yml", "unit": "USD/100 USD", "tier": "verified",
     "year_note": "Fiscal year 2025, the year ended September 30, 2025, as levied",
     "span": "\"The property tax rate levied in fiscal year 2025 was $0.6725 per $100 of valuation\"",
     "tier_span": "fortworthtexas-gov-files.md) p. 50) [verified]",
     "note": "$0.5250 general operating and $0.1475 debt service, and the 7.25-cent PAYGo portion, are carried as "
             "design points of this line, not as lines of their own. So are the coupons and term of the "
             "general-obligation debt the debt-service portion services, read from the instrument node.",
     "points": [
         point("general_operating", "$0.5250", "USD/100 USD", "verified",
               "into $0.5250 for general operating and $0.1475 for", "debt service (p. 199) [verified]", year="FY2025"),
         point("debt_service", "$0.1475", "USD/100 USD", "verified",
               "into $0.5250 for general operating and $0.1475 for", "debt service (p. 199) [verified]", year="FY2025"),
         point("paygo", "$0.0725", "USD/100 USD", "inference",
               "($0.0725 per $100 of assessed value)", "is [inference] from \"remained\"", year="FY2025"),
         point("constitution_cap", "$2.50", "USD/100 USD", "verified",
               "Constitution caps the rate at $2.50 per $100 of assessed value", FW_CAPS, node=FT_INST),
         point("charter_cap", "$1.90", "USD/100 USD", "verified", FW_CAPS, node=FT_INST),
         point("lane_miles_maintained", "8,622", "lane-mi", "verified",
               "over the 8,622 lane-miles the city maintained in FY2025 (Table 30, p. 239) [verified]", year="FY2025"),
         # The terms of the general-obligation debt the debt-service portion services, read from the
         # instrument node. The coupon is what each series prints, not what the city pays to borrow,
         # which the node holds [open]; the stock and the maturity schedule stay in the node, as
         # the schema has no unit for a stock of money (see the decision).
         point("go_coupon_low", "2.0", "%/yr", "verified", FW_GO_COUPONS, node=FT_INST, year="FY2025"),
         point("go_coupon_high", "5.0%", "%/yr", "verified", FW_GO_COUPONS, node=FT_INST, year="FY2025"),
         point("go_series_2025_coupon", "5.00", "%/yr", "verified",
               "\"a fixed interest rate of 5.00 percent\" and matures each March 1 from 2026 to 2045 (p. 98)\n  [verified]",
               node=FT_INST, year="FY2025"),
         point("go_term", "20", "yr", "inference",
               "So the city's general-obligation term\n  is 20 years [inference]", node=FT_INST, year="FY2025"),
     ]},
]
REVENUES_LEFT_OUT = {}

# ── price indices ─────────────────────────────────────────────────────────────
# Curated like the costs: which series, at which tier, what the series' source quotes, and what a
# reader must know of a single value. The scope is the node's `index_scope` verbatim and the base
# its `base_period`; every value is read from the node's own `values` list, each quoted by its
# `year:`/`value:` pair as the file writes it — with the `quarter:` line between them for a quarterly
# series, keyed 2003-Q1 as the schema asks — never typed here. Held, never applied: nothing in
# this step converts a cost or a rate by an index. Every price-index node not here has its reason
# in PRICE_INDICES_LEFT_OUT, and a node in neither stops the run.

PI = "price-index/"
INDEX_VALUE = re.compile(r'^    - year: "([0-9]{4})"\n(?:      quarter: (Q[1-4])\n)?      value: ([0-9]+(?:\.[0-9]+)?)$',
                         re.M)
INDEX_KEY = {"annual-average": r"[0-9]{4}", "january": r"[0-9]{4}", "quarterly": r"[0-9]{4}-Q[1-4]"}

PRICE_INDICES = [
    {"node": PI + "bls-cpi-u-us-city-average-annual-average.yml", "tier": "verified",
     "span": "historical workbook prints its annual averages, on \"1982-84=100\"",
     "tier_span": "bls-gov-cpi-tables.md)) [verified]",
     "notes": {
         "2025": "The mean of the eleven months BLS publishes: \"The Oct 2025 data values are not available due to "
                 "the 2025 lapse in appropriations\". A figure from twelve months would differ, by an amount the "
                 "node holds open.",
     }},
    {"node": PI + "enr-construction-cost-index-20-city-annual-average.yml", "tier": "verified",
     "span": "Engineering News-Record's Construction Cost Index, the 20-city series, as ENR's history",
     "tier_span": "enr-com-economics.md)) [verified]",
     "note": "The values are as ENR prints them, verified. The jurisdiction is a 20-city average of United States "
             "cities, which the node's measured-in edge holds at inference.",
     "base_note": "The base is not printed on the page read. That it is 1913=100 is commonly stated and open in the "
                  "node; a ratio of two years of the series needs no base.",
     "notes": {
         "1996": "The recipe changes this year: the steel is \"the fabricated 20-city price\" from 1996 and \"the "
                 "mill price\" before. A ratio across 1996 spans the change.",
         "2021": "Printed \"12,133\", with a thousands separator, and held as 12133.",
     }},
    # Added at the nhcci phase. Quarterly, as FHWA prints it: no annual value is computed here.
    {"node": PI + "fhwa-national-highway-construction-cost-index-quarterly.yml", "tier": "verified",
     "span": "The Federal Highway Administration's National Highway Construction Cost Index, the quarterly",
     "tier_span": "data-transportation-gov-api.md)) [verified]",
     "note": "The values are as FHWA's dataset prints them, verified, in the release whose rows were updated on "
             "2026-01-06; a later release may revise them. Quarterly only: no annual average and no month is "
             "printed, so no year has one value, 2025 included, which has Q1 and Q2. Nothing before 2003 Q1: it "
             "cannot carry a 2002 line. Highway construction, which the node does not hold to be a city's. The "
             "jurisdiction is read from the index's name, at inference.",
     "base_note": "The base is not printed in the dataset read. The index is 1 at 2003 Q1, which the node reads as its "
                  "base at inference; a ratio of two quarters of the series needs no base.",
     "notes": {
         "2003-Q1": "1, the value the node reads as the series' base, at inference.",
         "2019-Q2": "The first value printed to nine decimal places; through 2019 Q1 the series is printed to six.",
         "2024-Q4": "Printed 3.232905682 in a 2025 release and 3.232646078 in this one: values are revised as "
                    "quarters are added.",
     }},
]
PRICE_INDICES_LEFT_OUT = {}

# ── the graph ─────────────────────────────────────────────────────────────────


def unescape(s):
    return re.sub(r"\\(.)", lambda m: {"t": "\t", "n": "\n", "r": "\r"}.get(m.group(1), m.group(1)), s)


def read_graph():
    path = os.environ.get("YIDAM_GRAPH")
    if not path:
        raise SystemExit("engine-pack: $YIDAM_GRAPH not set; the step's reads must admit the corpus nodes")
    nodes = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            f = [unescape(x) for x in line.rstrip("\n").split("\t")]
            if f[0] == "node":
                nodes[short(f[1])] = {"class": f[2], "label": f[3], "props": {}, "links": []}
            elif f[0] == "prop":
                kind, raw = f[3], f[4]
                value = int(raw) if kind == "int" else float(raw) if kind == "float" else raw
                nodes[short(f[1])]["props"][f[2]] = value
            elif f[0] == "link":
                nodes[short(f[1])]["links"].append((f[3], f[4], f[5], f[6] == "true"))
    return nodes


def short(path):
    return path[len(CORPUS):] if path.startswith(CORPUS) else path


_bodies = {}


def body(node):
    if node not in _bodies:
        with open(CORPUS + node, "rb") as fh:
            _bodies[node] = fh.read()
    return _bodies[node]


# ── span checking, as city-engine's check-spans does it ───────────────────────


def positions(haystack, needle):
    out, i = [], haystack.find(needle)
    while i >= 0:
        out.append(i)
        i = haystack.find(needle, i + 1)
    return out


def span_problem(source, tier):
    """None if the source holds; else what is wrong. `tier` None means either tag will do."""
    try:
        text = body(source["node"])
    except FileNotFoundError:
        return f"{source['node']} is not in the input tree"
    span = source["span"]
    governing = source.get("tier_span", span)
    if "[open]" in span or "[open]" in governing:
        return "a span carries [open]"
    at = positions(text, span.encode())
    if not at:
        return f"span not verbatim: {span!r}"
    gov = positions(text, governing.encode())
    if not gov:
        return f"tier_span not verbatim: {governing!r}"
    if not any(abs(s - g) <= REACH for s in at for g in gov):
        return f"tier_span more than {REACH} bytes from its span: {governing!r}"
    tags = [f"[{tier}]"] if tier else ["[verified]", "[inference]"]
    if not any(t in governing for t in tags):
        return f"governing text carries no {' or '.join(tags)}: {governing!r}"
    return None


def cited(pack):
    for m in pack["models"]:
        yield f"{m['node']} formulation", m["formulation"], None
        for s in m["parameter_sets"]:
            for p in s["parameters"]:
                yield from cited_param(f"{m['node']}#{s['id']}/{p['name']}", p)
    for s in pack["scenarios"]:
        for p in s["parameters"]:
            yield from cited_param(f"scenario/{s['id']}/{p['name']}", p)
    for e in pack["effects"]:
        yield f"effect/{e['id']}", e["source"], e["tier"]
    for c in pack.get("costs", []):
        yield f"cost/{c['node']}", c["source"], c["tier"]
        yield f"cost/{c['node']}/scope", c["scope"], None
        for r in c.get("by_key", []):
            yield f"cost/{c['node']}/{r['key']}", r["source"], c["tier"]
    for r in pack.get("revenues", []):
        yield f"revenue/{r['node']}", r["source"], r["tier"]
        yield f"revenue/{r['node']}/scope", r["scope"], None
        for k in r.get("by_key", []):
            yield f"revenue/{r['node']}/{k['key']}", k["source"], r["tier"]
        for b in r.get("blocks", []):
            yield f"revenue/{r['node']}/from {b['from']}", b["source"], r["tier"]
        for d in r.get("design_points", []):
            yield f"revenue/{r['node']}/point {d['key']}", d["source"], d["tier"]
    for i in pack.get("price_indices", []):
        yield f"price-index/{i['node']}", i["source"], i["tier"]
    for f in pack["fixtures"]:
        t = f["target"]
        yield f"fixture/{f['id']}/target", t["source"], t["tier"]
        if "band_source" in t:
            yield f"fixture/{f['id']}/band", t["band_source"], t["tier"]
        if "source" in f.get("tolerance", {}):
            yield f"fixture/{f['id']}/tolerance", f["tolerance"]["source"], None


def cited_param(location, p):
    yield location, p["source"], p["tier"]
    if "valid_range" in p:
        yield location + "/valid_range", p["valid_range"]["source"], p["valid_range"]["tier"]


# ── generated: models and parameter sets ──────────────────────────────────────


def raw_line(text, prop):
    """The `prop: value` line of a node's properties block, as the file writes it."""
    m = re.search(rb"^  " + prop.encode() + rb": .*$", text, re.M)
    return m


def value_span(text, props):
    """The verbatim properties text from the first to the last of `props`."""
    found = [raw_line(text, p) for p in props]
    if not all(found):
        return None
    start = min(m.start() for m in found)
    end = max(m.end() for m in found)
    return text[start:end].decode().strip()


def tag_span(text, tier, span):
    """The first line carrying [tier] within reach of the span, cut through the tag. The first,
    because a parameter node's description opens with the sentence that states the value."""
    tag = f"[{tier}]".encode()
    anchor = text.find(span.encode())
    for i in positions(text, tag):
        line_start = text.rfind(b"\n", 0, i) + 1
        cut = text[line_start:i + len(tag)].decode().strip()
        if len(cut) >= 3 and abs(text.find(cut.encode()) - anchor) <= REACH:
            return cut
    return None


def catalog_stem(links):
    for rel, raw, _, _ in links:
        if rel == "cites" and "/catalog/" in raw:
            return os.path.splitext(os.path.basename(raw))[0]
    return None


def set_id_from_catalog(stem):
    """A catalog stem through its year — `weidmann-1993-transporttechnik-…` → `weidmann-1993`."""
    m = re.match(r"^(.*?-(?:19|20)\d\d[a-z]?)(?:-|$)", stem)
    return m.group(1) if m else stem


def slug(text):
    """`Table I` → `table-i`; the signs kept, so `e = +0.02` and `e = −0.02` stay apart."""
    text = text.replace("+", " plus ").replace("−", " minus ")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def parameter(path, node):
    """(model, set key, set label, entry) or (None, reason)."""
    props, links = node["props"], node["links"]
    models = [short(resolved) for rel, _, resolved, ok in links if rel == "parameter-of" and ok]
    if len(models) != 1:
        return None, f"parameter-of resolves to {len(models)} models"
    model = models[0]
    # Every reason that holds is named, not only the first: the omissions file is how city-engine
    # decides what to add next, and a value out for two reasons needs both settled.
    reasons = []
    tier = props.get("standing")
    if tier not in ("verified", "inference"):
        reasons.append(f"standing is {tier or 'unstated'}")
    unit = UNITS.get(props.get("unit"))
    reading = UNIT_READINGS.get(path) or SPELLING_READINGS.get(props.get("unit"))
    if reading is not None:
        if unit is None:
            unit = reading.get("unit")
        if tier in ("verified", "inference"):
            tier = "inference"  # a value is no firmer than the unit it is read in
    if unit is None:
        reason = f"unit {props.get('unit')!r} has no engine unit"
        if path in UNSTATED:
            reason += f": {UNSTATED[path]}"
        reasons.append(reason)
    if reasons:
        return None, "; ".join(reasons)
    stem = os.path.splitext(os.path.basename(path))[0]
    model_stem = os.path.splitext(os.path.basename(model))[0]
    name = stem[len(model_stem) + 1:] if stem.startswith(model_stem + "-") else stem
    # `tau-2000` in the `2000 body-force` set is its `tau`. A stem may run on past the year with
    # words of its set, so two sets of one source and year can name one parameter alike:
    # `tf-class-9-1993-sn-5` in the `Florida DOT 1993 WIM, flexible SN 5` set is its `tf_class_9`.
    set_words = set(slug(str(props.get("parameter_set", ""))).split("-"))
    year = re.search(r"-((?:19|20)\d\d)((?:-[a-z0-9]+)*)$", name)
    if year and year.group(1) in set_words and set(year.group(2).split("-")[1:]) <= set_words:
        name = name[:year.start()]
    name = name.replace("-", "_")
    if not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        return None, f"name {name!r} does not fit the schema's pattern"

    dist = props.get("distribution")
    entry = {"name": name, "symbol": props["symbol"]} if "symbol" in props else {"name": name}
    text = body(path)
    if dist == "point" and "value" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    elif dist == "normal" and "value" in props and "spread" in props:
        entry["distribution"] = {"kind": "normal", "mean": props["value"], "sd": props["spread"]}
        span = value_span(text, ["value", "spread"])
    elif dist == "uniform" and "lower" in props and "upper" in props:
        entry["distribution"] = {"kind": "uniform", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "observed-range" and "lower" in props and "upper" in props:
        # Bounds only: the engine never samples them. A node's design value beside the range (S_0's
        # 0.45) is not carried, as the schema takes a value or a distribution, not both.
        entry["distribution"] = {"kind": "observed-range", "min": props["lower"], "max": props["upper"]}
        span = value_span(text, ["lower", "upper"])
    elif dist == "swept" and "value" in props and "lower" in props and "upper" in props:
        entry["value"] = props["value"]
        span = value_span(text, ["value"])
    else:
        return None, f"distribution {dist} without the values the schema needs for it"
    if span is None:
        return None, "its values are not on lines of their own"
    if reading is not None and "span" in reading:
        span = reading["span"]
    governing = reading.get("tier_span") if reading is not None else None
    if governing is None:
        governing = tag_span(text, tier, span)
    if governing is None:
        return None, f"no [{tier}] within {REACH} bytes of its value"
    note = reading["note"] if reading is not None else None
    if dist == "observed-range" and "value" in props:
        note = (f"The node also gives {props['value']} as the value commonly used; the schema takes a "
                "value or a distribution, not both, so only the observed range is carried.")
    entry.update({"unit": unit, "tier": tier, "source": src(path, span, governing, note)})
    if dist == "swept":
        range_span = value_span(text, ["lower", "upper"])
        entry["valid_range"] = {"min": props["lower"], "max": props["upper"], "tier": tier,
                                "source": src(path, range_span, tag_span(text, tier, range_span),
                                              "The range the authors swept in simulation, not a calibration.")}
    problem = span_problem(entry["source"], tier)
    if problem is None and "valid_range" in entry:
        problem = span_problem(entry["valid_range"]["source"], tier)
    if problem:
        return None, problem

    named = props.get("parameter_set")
    stem_c = catalog_stem(links)
    if named:
        key, label = slug(named), f"{named} ({stem_c})" if stem_c else named
    elif stem_c:
        key, label = set_id_from_catalog(stem_c), stem_c
    else:
        return None, "no parameter_set and no cited catalog entry to name its set"
    return (model, key, label, named is not None, entry), None


def formulation(model, node):
    text = body(model)
    lines = [l.strip() for l in node["props"].get("formulation", "").splitlines() if l.strip()]
    if not lines:
        return None, "no formulation"
    # The first line, governed by the first tag near it; failing that, the first tagged line,
    # which carries its own tag.
    first = lines[0].split("[open]")[0].strip()
    tagged = []
    for l in lines:
        hits = [l.index(t) + len(t) for t in ("[verified]", "[inference]") if t in l]
        if hits and "[open]" not in l[:min(hits)]:
            tagged.append(l[:min(hits)])
    for cut in tagged:
        s = src(model, first, None if cut == first else cut)
        if span_problem(s, None) is None:
            return s, None
    if tagged and span_problem(src(model, tagged[0]), None) is None:
        return src(model, tagged[0]), None
    curated = FORMULATIONS.get(model)
    if curated is not None:
        problem = span_problem(curated, None)
        if problem:
            raise SystemExit(f"engine-pack: curated formulation source for {model} does not hold: {problem}")
        return curated, None
    return None, "no formulation line carries [verified] or [inference], and none is curated"


def models(graph, omitted):
    sets = {}  # model → key → {"label", "named", "params": {name: (path, entry)}}
    loose = {}  # model → [(path, entry)] from parameters with no parameter_set
    for path in sorted(p for p, n in graph.items() if n["class"] == "parameter"):
        result, reason = parameter(path, graph[path])
        if result is None:
            omitted["parameters"].append({"node": path, "reason": reason})
            continue
        model, key, label, named, entry = result
        s = sets.setdefault(model, {}).setdefault(key, {"label": label, "named": named, "params": {}})
        if entry["name"] in s["params"]:
            omitted["parameters"].append({"node": path, "reason": f"set {key} already has {entry['name']}"})
            continue
        s["params"][entry["name"]] = (path, entry)
        if not named:
            loose.setdefault(model, []).append((key, path, entry))

    # A parameter with no parameter_set, in a model that has named sets, is common to them.
    for model, items in loose.items():
        named_keys = [k for k, s in sets[model].items() if s["named"]]
        if not named_keys:
            continue
        for key, path, entry in items:
            del sets[model][key]["params"][entry["name"]]
            for k in named_keys:
                if entry["name"] in sets[model][k]["params"]:
                    omitted["parameters"].append({"node": path, "reason": f"set {k} already has {entry['name']}"})
                else:
                    sets[model][k]["params"][entry["name"]] = (path, entry)
        for key in [k for k, s in sets[model].items() if not s["params"]]:
            del sets[model][key]

    out = []
    exported = set(sets)
    for model in sorted(p for p, n in graph.items() if n["class"] == "model" and p not in exported):
        omitted["models"].append({"node": model, "reason": "no parameter node of it is exported"})
    for model in sorted(exported):
        node = graph.get(model)
        if node is None:
            omitted["models"].append({"node": model, "reason": "not in the input tree"})
            continue
        fidelity = FIDELITY.get(node["props"].get("model_type"))
        if fidelity is None:
            omitted["models"].append({"node": model, "reason": f"model_type {node['props'].get('model_type')!r} has no fidelity"})
            continue
        form, reason = formulation(model, node)
        if form is None:
            omitted["models"].append({"node": model, "reason": reason})
            continue
        parameter_sets = [
            {"id": key, "label": s["label"], "parameters": [e for _, e in s["params"].values()]}
            for key, s in sets.get(model, {}).items()
        ]
        out.append({"node": model, "label": node["label"], "fidelity": fidelity, "formulation": form,
                    "parameter_sets": parameter_sets})
    return out


# ── assembling and checking ───────────────────────────────────────────────────


MONEY_UNIT = re.compile(r"^(1000 )?USD(19|20)[0-9]{2}/(lane-mi\*in|lane-mi|ft|mi)$")  # $defs/moneyUnit


def number(v):
    return int(v) if isinstance(v, float) and v.is_integer() else v


def jurisdiction(path, node, graph):
    names = []
    for rel, raw, _, _ in node["links"]:
        if rel == "measured-in":
            target = os.path.normpath(os.path.join(os.path.dirname(path), raw))
            if target in graph:
                names.append(graph[target]["label"])
    return names


def cost_rows(path, keys, tier_span):
    """The node's own `| key | value | …` rows, each value as the table prints it."""
    text = body(path).decode("utf-8")
    out = []
    for key in keys:
        m = re.search(r"^  \| " + re.escape(key) + r" \| ([0-9][0-9,]*(?:\.[0-9]+)?) \|", text, re.M)
        if not m:
            raise SystemExit(f"engine-pack: {path} has no table row for {key!r}")
        row = m.group(0).strip()
        out.append({"key": key, "value": float(m.group(1).replace(",", "")),
                    "source": src(path, row, tier_span)})
    return out


# The schema's cost-line `component` (city-engine 10ed2314): the node's cost_component, as held.
COST_COMPONENTS = ("capital", "operation", "maintenance", "renewal", "debt-service")


def costs(graph, omitted):
    out = []
    for c in COSTS:
        path = c["node"]
        node = graph.get(path)
        if node is None:
            raise SystemExit(f"engine-pack: curated cost {path} is not in the input tree")
        props = node["props"]
        places = jurisdiction(path, node, graph)
        if len(places) != 1:
            raise SystemExit(f"engine-pack: {path} is measured-in {len(places)} jurisdictions in the input tree")
        entry = {"node": path, "label": node["label"], "component": props["cost_component"]}
        if "rows" in c:
            entry["by_key"] = cost_rows(path, c["rows"], c["row_tier_span"])
        elif "keyed" in c:
            entry["by_key"] = [{"key": k, "value": v, "source": src(path, span, c["tier_span"])}
                               for k, span, v in c["keyed"]]
        else:
            entry["value"] = props["amount_low"]
        entry["unit"] = c["unit"]
        if "price_year_note" in c:
            entry["price_year_note"] = c["price_year_note"]
        entry["tier"] = c["tier"]
        entry["source"] = src(path, c["span"], c["tier_span"], c.get("note"))
        entry["scope"] = src(path, props["cost_basis"], c["scope_tier_span"], c.get("scope_note"))
        entry["jurisdiction"] = places[0]
        if "value" in entry:
            entry["value"] = number(entry["value"])
        for row in entry.get("by_key", []):
            row["value"] = number(row["value"])
        out.append(entry)
    exported = {c["node"] for c in COSTS}
    for path in sorted(p for p, n in graph.items() if n["class"] == "lifecycle-cost" and p not in exported):
        reason = COSTS_LEFT_OUT.get(path) or (PER_ROUNDABOUT if ROUNDABOUT.search(path) else None)
        if reason is None:
            raise SystemExit(f"engine-pack: {path} is neither exported nor given a reason to leave it out")
        omitted["costs"].append({"node": path, "reason": reason})
    for path, what in PARTLY_LEFT_OUT.items():
        omitted["cost_rows"].append({"node": path, "reason": what})
    return out


def linked(path, node, graph, relationship):
    out = []
    for rel, raw, _, _ in node["links"]:
        if rel == relationship:
            target = os.path.normpath(os.path.join(os.path.dirname(path), raw))
            if target in graph:
                out.append(target)
    return out


def revenues(graph, omitted):
    out = []
    for c in REVENUES:
        path = c["node"]
        node = graph.get(path)
        if node is None:
            raise SystemExit(f"engine-pack: curated revenue {path} is not in the input tree")
        props = node["props"]
        places = jurisdiction(path, node, graph)
        instruments = linked(path, node, graph, "rate-of")
        if len(places) != 1 or len(instruments) != 1:
            raise SystemExit(f"engine-pack: {path} needs one jurisdiction and one instrument in the input tree")
        entry = {"node": path, "label": node["label"], "instrument": instruments[0],
                 "component": props["charge_component"]}
        if "rows" in c:
            entry["by_key"] = cost_rows(path, c["rows"], c["row_tier_span"])
        elif "blocks" in c:
            rows = cost_rows(path, [k for k, _, _ in c["blocks"]], c["row_tier_span"])
            entry["blocks"] = []
            for (key, lo, hi), row in zip(c["blocks"], rows):
                b = {"from": lo}
                if hi is not None:
                    b["to"] = hi
                b["value"] = number(row["value"])
                b["source"] = row["source"]
                entry["blocks"].append(b)
        else:
            entry["value"] = number(props["amount_low"])
        for row in entry.get("by_key", []):
            row["value"] = number(row["value"])
        entry["unit"] = c["unit"]
        if "year_note" in c:
            entry["year_note"] = c["year_note"]
        if c.get("points"):
            entry["design_points"] = []
            for pt in c["points"]:
                d = {"key": pt["key"], "value": number(float(POINT_FIGURE.search(pt["printed"]).group(0).replace(",", ""))),
                     "unit": pt["unit"]}
                if pt["year"] is not None:
                    d["year"] = pt["year"]
                d["tier"] = pt["tier"]
                d["source"] = src(pt["node"] or path, pt["span"], pt["tier_span"])
                if pt["printed"] not in pt["span"]:
                    raise SystemExit(f"engine-pack: {path} point {pt['key']}: {pt['printed']!r} is not in its span")
                entry["design_points"].append(d)
        entry["tier"] = c["tier"]
        entry["source"] = src(path, c["span"], c.get("tier_span"), c.get("note"))
        entry["scope"] = src(path, props["rate_basis"], c.get("scope_tier_span"), c.get("scope_note"))
        entry["jurisdiction"] = places[0]
        out.append(entry)
    exported = {c["node"] for c in REVENUES}
    for path in sorted(p for p, n in graph.items() if n["class"] == "revenue-rate" and p not in exported):
        reason = REVENUES_LEFT_OUT.get(path)
        if reason is None:
            raise SystemExit(f"engine-pack: {path} is neither exported nor given a reason to leave it out")
        omitted["revenues"].append({"node": path, "reason": reason})
    return out


def index_values(path, period, notes):
    """The node's own `values` list, each entry quoted as the file writes it."""
    text = body(path).decode("utf-8")
    matches = list(INDEX_VALUE.finditer(text))
    if len(matches) != len(re.findall(r"^    - year: ", text, re.M)):
        raise SystemExit(f"engine-pack: {path} has a values entry not written as year, quarter and value")
    quartered = {m.group(2) is not None for m in matches}
    if quartered != {period == "quarterly"}:
        raise SystemExit(f"engine-pack: {path} is {period} and its entries do not all carry a quarter or all omit one")
    out = [{"year": m.group(1) + ("-" + m.group(2) if m.group(2) else ""),
            "value": number(float(m.group(3))), "span": m.group(0).strip()}
           for m in matches]
    years = [v["year"] for v in out]
    for year, note in notes.items():
        if year not in years:
            raise SystemExit(f"engine-pack: {path} has no value for {year}, which a note names")
        out[years.index(year)]["note"] = note
    return out


def price_indices(graph, omitted):
    out = []
    for c in PRICE_INDICES:
        path = c["node"]
        node = graph.get(path)
        if node is None:
            raise SystemExit(f"engine-pack: curated price index {path} is not in the input tree")
        props = node["props"]
        places = jurisdiction(path, node, graph)
        if len(places) != 1:
            raise SystemExit(f"engine-pack: {path} is measured-in {len(places)} jurisdictions in the input tree")
        entry = {"node": path, "label": node["label"], "publisher": props["publisher"],
                 "scope": props["index_scope"]}
        if "base_period" in props:
            entry["base"] = props["base_period"]
        else:
            entry["base_note"] = c["base_note"]
        entry["period"] = props["period"]
        entry["unit"] = "index"
        entry["values"] = index_values(path, props["period"], c.get("notes", {}))
        entry["tier"] = c["tier"]
        entry["source"] = src(path, c["span"], c["tier_span"], c.get("note"))
        entry["jurisdiction"] = places[0]
        out.append(entry)
    exported = {c["node"] for c in PRICE_INDICES}
    for path in sorted(p for p, n in graph.items() if n["class"] == "price-index" and p not in exported):
        reason = PRICE_INDICES_LEFT_OUT.get(path)
        if reason is None:
            raise SystemExit(f"engine-pack: {path} is neither exported nor given a reason to leave it out")
        omitted["price_indices"].append({"node": path, "reason": reason})
    return out


def check_revenues(pack, graph):
    problems = []
    for r in pack.get("revenues", []):
        where = r["node"]
        node = graph.get(where)
        if node is None or node["class"] != "revenue-rate":
            problems.append(f"{where}: not a revenue-rate node in the input tree")
            continue
        props = node["props"]
        inst = graph.get(r["instrument"])
        if inst is None or inst["class"] != "revenue-instrument":
            problems.append(f"{where}: instrument {r['instrument']} is not a revenue-instrument node")
        if r["component"] != props.get("charge_component"):
            problems.append(f"{where}: component is not the node's charge_component")
        if not REVENUE_UNIT.match(r["unit"]):
            problems.append(f"{where}: unit {r['unit']!r} does not fit the schema's revenueUnit")
        if not r["unit"].endswith("/" + REVENUE_PER[r["component"]]):
            problems.append(f"{where}: unit {r['unit']!r} does not fit a {r['component']} rate")
        year = re.match(r"USD(\d{4})/", r["unit"])
        if year and not str(props.get("price_year", "")).startswith(year.group(1)):
            problems.append(f"{where}: unit year {year.group(1)} is not the node's price_year {props.get('price_year')!r}")
        if r["component"] == "ad-valorem" and not r.get("year_note"):
            problems.append(f"{where}: an ad-valorem rate needs a year_note")
        if r["scope"]["span"] != props.get("rate_basis"):
            problems.append(f"{where}: scope is not the node's rate_basis verbatim")
        shapes = [k for k in ("value", "by_key", "blocks") if k in r]
        if len(shapes) != 1:
            problems.append(f"{where}: carries {shapes}, not exactly one of value, by_key, blocks")
            continue
        lo, hi = props["amount_low"], props["amount_high"]
        values = [r["value"]] if "value" in r else [x["value"] for x in r[shapes[0]]]
        if any(v < 0 for v in values):
            problems.append(f"{where}: a rate is below zero")
        if "value" in r and not (r["value"] == lo == hi):
            problems.append(f"{where}: value {r['value']} is not the node's amount {lo}–{hi}")
        if "value" not in r:
            if len(values) < 2 or min(values) != lo or max(values) != hi:
                problems.append(f"{where}: {shapes[0]} values {values} do not run from the node's {lo} to its {hi}")
        if "by_key" in r:
            keys = [x["key"] for x in r["by_key"]]
            if len(set(keys)) != len(keys):
                problems.append(f"{where}: a key appears twice")
        if "blocks" in r:
            if r["component"] != "volumetric":
                problems.append(f"{where}: only a volumetric rate goes by blocks")
            if r["tier"] != "inference":
                problems.append(f"{where}: a rate by blocks rests on the slice-by-slice reading, so it is inference")
            bs = r["blocks"]
            joined = all("to" in b and b["to"] > b["from"] and b["to"] == n["from"] for b, n in zip(bs, bs[1:]))
            if bs[0]["from"] != 0 or not joined or "to" in bs[-1]:
                problems.append(f"{where}: blocks must start at 0, join end to start, and leave only the last open")
            for b in bs:
                bounds = [str(x) for x in (b["from"], b.get("to")) if x not in (None, 0)]
                if not all(re.search(r"\b" + x + r"\b", b["source"]["span"]) for x in bounds):
                    problems.append(f"{where}: block from {b['from']} has bounds its row does not print")
        points = r.get("design_points", [])
        if "design_points" in r and not points:
            problems.append(f"{where}: design_points is empty")
        keys = [d["key"] for d in points]
        if len(set(keys)) != len(keys):
            problems.append(f"{where}: a design point's key appears twice")
        for d in points:
            at = f"{where} point {d['key']}"
            if d["value"] < 0:
                problems.append(f"{at}: below zero")
            if d["tier"] not in ("verified", "inference"):
                problems.append(f"{at}: tier {d['tier']!r} is not one a point may carry")
            if REVENUE_UNIT.match(d["unit"]) and d["unit"] != r["unit"]:
                problems.append(f"{at}: a rate unit other than the line's {r['unit']!r}")
            if re.match(r"^(1000 )?USD(19|20)[0-9]{2}/", d["unit"]) and "year" in d:
                problems.append(f"{at}: a year in its unit and again as year")
            if "year" in d and not re.fullmatch(r"(FY)?(19|20)[0-9]{2}", d["year"]):
                problems.append(f"{at}: year {d['year']!r} is not 2025 or FY2025")
            printed = [number(float(f.replace(",", ""))) for f in POINT_FIGURE.findall(d["source"]["span"])]
            if d["value"] not in printed:
                problems.append(f"{at}: value {d['value']} is not a figure its span prints")
    nodes = [r["node"] for r in pack.get("revenues", [])]
    problems += [f"revenue {n} appears twice" for n in sorted(set(nodes)) if nodes.count(n) > 1]
    return problems


def check_indices(pack, graph):
    problems = []
    for i in pack.get("price_indices", []):
        where = i["node"]
        node = graph.get(where)
        if node is None or node["class"] != "price-index":
            problems.append(f"{where}: not a price-index node in the input tree")
            continue
        props = node["props"]
        text = body(where).decode("utf-8")
        if i["scope"] != props.get("index_scope"):
            problems.append(f"{where}: scope is not the node's index_scope verbatim")
        if ("base" in i) == ("base_note" in i):
            problems.append(f"{where}: carries both or neither of base and base_note")
        if "base" in i and i["base"] != props.get("base_period"):
            problems.append(f"{where}: base is not the node's base_period")
        quoted = [("scope", i["scope"])] + ([("base", i["base"])] if "base" in i else [])
        quoted += [(v["year"], v["span"]) for v in i["values"]]
        for what, span in quoted:
            if span not in text:
                problems.append(f"{where} {what}: span not verbatim: {span!r}")
        if i["period"] not in INDEX_KEY:
            problems.append(f"{where}: period {i['period']!r} is not one this step reads")
            continue
        if i["period"] != props.get("period"):
            problems.append(f"{where}: period is not the node's")
        years = [v["year"] for v in i["values"]]
        if not years or len(set(years)) != len(years) or any(not re.fullmatch(INDEX_KEY[i["period"]], y) for y in years):
            problems.append(f"{where}: keys are not distinct and in the form its period takes")
        for v in i["values"]:
            if not v["value"] > 0:
                problems.append(f"{where} {v['year']}: an index value is not above zero")
            if float(v["span"].rsplit(" ", 1)[1]) != v["value"]:
                problems.append(f"{where} {v['year']}: value is not the one its span prints")
    nodes = [i["node"] for i in pack.get("price_indices", [])]
    problems += [f"price index {n} appears twice" for n in sorted(set(nodes)) if nodes.count(n) > 1]
    return problems


def check_costs(pack, graph):
    problems = []
    for c in pack.get("costs", []):
        where = c["node"]
        node = graph.get(where)
        if node is None or node["class"] != "lifecycle-cost":
            problems.append(f"{where}: not a lifecycle-cost node in the input tree")
            continue
        props = node["props"]
        if not MONEY_UNIT.match(c["unit"]):
            problems.append(f"{where}: unit {c['unit']!r} does not fit the schema's moneyUnit")
        year = re.search(r"USD(\d{4})/", c["unit"]).group(1)
        if not str(props.get("price_year", "")).startswith(year):
            problems.append(f"{where}: unit year {year} is not the node's price_year {props.get('price_year')!r}")
        if c["scope"]["span"] != props.get("cost_basis"):
            problems.append(f"{where}: scope is not the node's cost_basis verbatim")
        if c.get("component") != props.get("cost_component"):
            problems.append(f"{where}: component is not the node's cost_component")
        if c.get("component") not in COST_COMPONENTS:
            problems.append(f"{where}: component {c.get('component')!r} is not one the schema's cost line takes")
        shapes = [k for k in ("value", "distribution", "by_key") if k in c]
        if len(shapes) != 1:
            problems.append(f"{where}: carries {shapes}, not exactly one of value, distribution, by_key")
            continue
        scale = 1000 if c["unit"].startswith("1000 ") else 1
        values = [c["value"]] if "value" in c else [r["value"] for r in c["by_key"]]
        if any(v < 0 for v in values):
            problems.append(f"{where}: a value is below zero")
        lo, hi = props["amount_low"], props["amount_high"]
        if "value" in c and not (c["value"] * scale == lo == hi):
            problems.append(f"{where}: value {c['value']} is not the node's amount {lo}–{hi}")
        if "by_key" in c:
            keys = [r["key"] for r in c["by_key"]]
            if len(keys) < 2 or len(set(keys)) != len(keys):
                problems.append(f"{where}: by_key needs two or more distinct keys")
            scaled = [v * scale for v in values]
            if min(scaled) != lo or not max(scaled) <= hi:
                problems.append(f"{where}: by_key values {scaled} do not span the node's {lo}–{hi} from its low end")
            if max(scaled) != hi and where not in PARTLY_LEFT_OUT:
                problems.append(f"{where}: by_key leaves out the node's high {hi} without a reason")
    nodes = [c["node"] for c in pack.get("costs", [])]
    problems += [f"cost {n} appears twice" for n in sorted(set(nodes)) if nodes.count(n) > 1]
    return problems


def check(pack, graph):
    problems = []
    for location, source, tier in cited(pack):
        problem = span_problem(source, tier)
        if problem:
            problems.append(f"{location} ({source['node']}): {problem}")
    named = {m["node"] for m in pack["models"]}
    for e in pack["effects"]:
        named |= {e["cause"], e["mechanism"], e["measure"], e["source"]["node"]}
    for f in pack["fixtures"]:
        named |= {f["finding"], f["model"]}
    problems += [f"{n}: not a node in the input tree" for n in sorted(named) if n not in graph]
    sets = {m["node"]: {s["id"] for s in m["parameter_sets"]} for m in pack["models"]}
    scenarios = {s["id"] for s in pack["scenarios"]}
    for f in pack["fixtures"]:
        if f["model"] not in sets:
            problems.append(f"fixture {f['id']}: model {f['model']} is not in the pack")
        for s in f["parameter_sets"]:
            if s not in sets.get(f["model"], set()):
                problems.append(f"fixture {f['id']}: {f['model']} has no parameter set {s}")
        if f["scenario"] not in scenarios:
            problems.append(f"fixture {f['id']}: scenario {f['scenario']} is not in the pack")
    ids = [f["id"] for f in pack["fixtures"]]
    problems += [f"fixture id {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    for m in pack["models"]:
        for s in m["parameter_sets"]:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", s["id"]):
                problems.append(f"{m['node']}: set id {s['id']!r} does not fit the schema's pattern")
            names = [p["name"] for p in s["parameters"]]
            problems += [f"{m['node']}#{s['id']}: {n} appears twice" for n in sorted(set(names)) if names.count(n) > 1]
            for p in s["parameters"]:
                r = p.get("valid_range")
                if r and "value" in p and not r["min"] <= p["value"] <= r["max"]:
                    problems.append(f"{m['node']}#{s['id']}/{p['name']}: value outside its valid range")
        ids = [s["id"] for s in m["parameter_sets"]]
        problems += [f"{m['node']}: set {i} appears twice" for i in sorted(set(ids)) if ids.count(i) > 1]
    return problems + check_costs(pack, graph) + check_revenues(pack, graph) + check_indices(pack, graph)


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    graph = read_graph()
    commit = os.environ.get("YIDAM_INPUT_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("engine-pack: $YIDAM_INPUT_COMMIT is not a commit; run this step with `yidam run`")
    omitted = {"parameters": [], "models": [], "costs": [], "cost_rows": [], "revenues": [], "price_indices": []}
    pack = {
        "pack_format": 1,
        "corpus": CORPUS_NAME,
        "corpus_commit": commit,
        "produced_by": {
            "kind": "capability",
            "name": CORPUS_NAME + "/.yidam/capabilities/engine-pack.py",
            "note": (
                "Models and parameter sets are generated from the parameter class; formulation sources, "
                "effects and which lifecycle costs, revenue rates and price indices to export are curated in the "
                "capability, each cost's, rate's and index's values read from its node, no index applied to "
                "any line, and no scenario or fixture is yet supported by the corpus. "
                "Every span is checked against the corpus at corpus_commit before the pack "
                "is written. Omissions are listed in .yidam/computed/engine-pack-omissions.yml."
            ),
        },
        "models": models(graph, omitted),
        "effects": EFFECTS,
        "scenarios": SCENARIOS,
        "fixtures": FIXTURES,
    }
    pack["costs"] = costs(graph, omitted)
    pack["revenues"] = revenues(graph, omitted)
    pack["price_indices"] = price_indices(graph, omitted)
    problems = check(pack, graph)
    if problems:
        raise SystemExit("engine-pack: refusing to write a pack whose sources do not hold:\n  " + "\n  ".join(problems))

    out = os.path.join(os.environ["YIDAM_OUT"], ".yidam", "computed")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "engine-pack.json"), "w", encoding="utf-8") as fh:
        json.dump(pack, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    n_params = sum(len(s["parameters"]) for m in pack["models"] for s in m["parameter_sets"])
    lines = [
        "# What engine-pack left out of .yidam/computed/engine-pack.json, and why. Written by",
        "# .yidam/capabilities/engine-pack.py; see .yidam/decisions/engine-pack.yml.",
        f"input_commit: {commit}",
        "exported:",
        f"  models: {len(pack['models'])}",
        f"  parameter_sets: {sum(len(m['parameter_sets']) for m in pack['models'])}",
        f"  parameters: {n_params}",
        f"  scenarios: {len(pack['scenarios'])}",
        f"  fixtures: {len(pack['fixtures'])}",
        f"  effects: {len(pack['effects'])}",
        f"  costs: {len(pack['costs'])}",
        f"  revenues: {len(pack['revenues'])}",
        f"  price_indices: {len(pack['price_indices'])}",
        "models:",
    ]
    lines += [f"  - model: {m['node']}\n    sets: [{', '.join(s['id'] for s in m['parameter_sets'])}]"
              for m in pack["models"]]
    for kind in ("models", "parameters", "costs", "cost_rows", "revenues", "price_indices"):
        lines.append(f"omitted_{kind}:" + ("" if omitted[kind] else " []"))
        lines += [f"  - node: {o['node']}\n    reason: {yaml_str(o['reason'])}" for o in omitted[kind]]
    with open(os.path.join(out, "engine-pack-omissions.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
