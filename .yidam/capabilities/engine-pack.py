"""engine-pack: the corpus's models, parameters and effects, as city-engine reads them.

Writes $YIDAM_OUT/.yidam/computed/engine-pack.json against city-engine's
schema/engine-pack.schema.json (pack_format 1), and
$YIDAM_OUT/.yidam/computed/engine-pack-omissions.yml naming every parameter node and model left
out, with the reason. Standard library only; deterministic for a given input tree.

Two parts, held to one rule:
- Models and parameter sets are generated from the `parameter` class: every parameter node at
  `verified` or `inference` whose unit and distribution the schema can carry, grouped by the
  model it is a parameter-of and by its `parameter_set`. The generated half is traffic-design's,
  read against this corpus's `model_type` in place of `model_family`.
- Formulation sources and effects are curated below. No model here tags its `formulation`
  property, so each model's source is the tagged sentence of its description that states the
  form; and the corpus states its effects as prose. No scenario or fixture is curated: none of
  the figures the corpus reports can yet be run from exported parameters (see the decision).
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
    return problems


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    graph = read_graph()
    commit = os.environ.get("YIDAM_INPUT_COMMIT", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SystemExit("engine-pack: $YIDAM_INPUT_COMMIT is not a commit; run this step with `yidam run`")
    omitted = {"parameters": [], "models": []}
    pack = {
        "pack_format": 1,
        "corpus": CORPUS_NAME,
        "corpus_commit": commit,
        "produced_by": {
            "kind": "capability",
            "name": CORPUS_NAME + "/.yidam/capabilities/engine-pack.py",
            "note": (
                "Models and parameter sets are generated from the parameter class; formulation sources "
                "and effects are curated in the capability, and no scenario or fixture is yet supported "
                "by the corpus. Every span is checked against the corpus at corpus_commit before the pack "
                "is written. Omissions are listed in .yidam/computed/engine-pack-omissions.yml."
            ),
        },
        "models": models(graph, omitted),
        "effects": EFFECTS,
        "scenarios": SCENARIOS,
        "fixtures": FIXTURES,
    }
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
        "models:",
    ]
    lines += [f"  - model: {m['node']}\n    sets: [{', '.join(s['id'] for s in m['parameter_sets'])}]"
              for m in pack["models"]]
    for kind in ("models", "parameters"):
        lines.append(f"omitted_{kind}:" + ("" if omitted[kind] else " []"))
        lines += [f"  - node: {o['node']}\n    reason: {yaml_str(o['reason'])}" for o in omitted[kind]]
    with open(os.path.join(out, "engine-pack-omissions.yml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
