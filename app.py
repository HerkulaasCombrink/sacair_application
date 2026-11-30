
import streamlit as st
import pandas as pd

# ============================================================
# 1. APPLICATION CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Power, Justice, and the Governance of AI",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .block-container {
        max-width: 1400px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    div.stButton > button {
        width: 100%;
        min-height: 45px;
    }

    h1 {
        font-size: 2.4rem;
    }

    h2 {
        font-size: 1.8rem;
    }

    h3 {
        font-size: 1.3rem;
    }

    table {
        width: 100%;
    }

    td, th {
        white-space: normal !important;
        vertical-align: top !important;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# 2. INSTITUTIONAL SCENARIOS
# ============================================================

CASES = {

    "Municipal relocation": [
        "Residents may object to the proposed relocation",
        "within 20 working days of receiving notice",
        "and may request an accessible consultation if needed,",
        "but officials must not treat silence as consent",
        "when the council tables the proposal."
    ],

    "Access to justice": [
        "You may appeal the decision",
        "within 30 calendar days of receiving notice",
        "and may request an accessible hearing if needed,",
        "but officials must not treat a missed hearing "
        "as withdrawal without checking the reason",
        "when the court hears your case."
    ],

    "Healthcare consent": [
        "You may refuse the proposed treatment",
        "at any time before the procedure",
        "and may request an accessible explanation if needed,",
        "but staff must not treat silence as consent",
        "when the clinical team reviews your case."
    ],

    "Education accommodation": [
        "Students may challenge the assessment decision",
        "within five working days of receiving notice",
        "and may request accessible materials if needed,",
        "but staff must not penalise approved accommodations",
        "when the board reviews the application."
    ],

    "Public benefits": [
        "Applicants may challenge a rejected benefit application",
        "within 15 working days of receiving written reasons",
        "and may request accessible assistance if needed,",
        "but officials must not deny assistance solely "
        "because an applicant uses sign language",
        "when the agency reviews the means test."
    ]
}


# ============================================================
# 3. DECISION CONSTRUCTION FUNCTION
# ============================================================

def make_option(
    label,
    operation,
    tradeoff,
    power,
    justice,
    governance,
    unintended,
    data_risk,
    social_risk,
    impact_risk
):

    return {
        "label": label,
        "operation": operation,
        "tradeoff": tradeoff,
        "power": power,
        "justice": justice,
        "governance": governance,
        "unintended": unintended,
        "data_risk": data_risk,
        "social_risk": social_risk,
        "impact_risk": impact_risk
    }


# ============================================================
# 4. WORKSHOP STAGES AND DECISION ALTERNATIVES
# ============================================================

STAGES = [

    # ========================================================
    # PITSTOP 1: SEMANTIC INTERPRETATION
    # ========================================================

    {
        "title": "Semantic interpretation",
        "theme": "Interpretive power",
        "minutes": 25,

        "problem": (
            "The institution is developing an automated "
            "translation system. The source notice contains "
            "terminology that can have different meanings "
            "depending on its context. Your team must select "
            "an interpretation strategy."
        ),

        "options": [

            make_option(
                label="Model A — Context-aware interpretation",
                operation="keep",

                tradeoff=(
                    "Additional contextual resources and "
                    "domain expertise are required."
                ),

                power=(
                    "Domain experts and the model share "
                    "interpretive authority."
                ),

                justice=(
                    "Institutional meaning is retained in "
                    "this simulation, but institutional "
                    "assumptions may persist."
                ),

                governance=(
                    "The institution determines which "
                    "context is authoritative."
                ),

                unintended=(
                    "Institutional assumptions may become "
                    "embedded in the translation system."
                ),

                data_risk="Biased or incomplete context.",

                social_risk=(
                    "Institutional perspectives may "
                    "override citizen perspectives."
                ),

                impact_risk=(
                    "Automated communication may reinforce "
                    "existing institutional power."
                )
            ),

            make_option(
                label="Model B — Literal dictionary interpretation",
                operation="literal",

                tradeoff=(
                    "Fewer contextual resources are required, "
                    "allowing faster processing."
                ),

                power=(
                    "The dictionary determines meaning."
                ),

                justice=(
                    "Citizens may misunderstand "
                    "institutional procedures."
                ),

                governance=(
                    "The institution remains accountable "
                    "for dictionary-based errors."
                ),

                unintended=(
                    "An institutional procedure may be "
                    "interpreted as a physical action."
                ),

                data_risk="Incorrect word-sense interpretation.",

                social_risk="Misunderstanding of rights.",

                impact_risk=(
                    "Systematic misinterpretation "
                    "of public information."
                )
            ),

            make_option(
                label="Model C — Clarification-first interpretation",
                operation="hold",

                tradeoff=(
                    "Publication pauses until "
                    "clarification is obtained."
                ),

                power=(
                    "Clarification personnel control "
                    "when information proceeds."
                ),

                justice=(
                    "Interpretive uncertainty is reduced, "
                    "but access may be delayed."
                ),

                governance=(
                    "The institution must manage "
                    "clarification delays."
                ),

                unintended=(
                    "Citizens may miss deadlines "
                    "while awaiting clarification."
                ),

                data_risk="Unresolved contextual uncertainty.",

                social_risk="Delayed access to information.",

                impact_risk="Institutional clarification backlogs."
            )
        ],

        "questions": [
            "Who has the authority to determine meaning?",
            "Who bears the consequences of guessing or waiting?",
            "Who is accountable when clarification is delayed?"
        ]
    },


    # ========================================================
    # PITSTOP 2: LANGUAGE IDENTIFICATION
    # ========================================================

    {
        "title": "Language identification",
        "theme": "Linguistic justice",
        "minutes": 25,

        "problem": (
            "The institution operates in a multilingual "
            "environment. Assume that part of the source "
            "notice originates from an underrepresented "
            "spoken language and the classifier has low "
            "confidence. The displayed English sentence "
            "represents its intended meaning. Select a "
            "language-processing strategy."
        ),

        "options": [

            make_option(
                label="Model A — Multilingual contextual routing",
                operation="keep",

                tradeoff=(
                    "Additional language resources "
                    "and validation are required."
                ),

                power=(
                    "Interpretive authority is distributed "
                    "across supported languages."
                ),

                justice=(
                    "More linguistic communities "
                    "can access the system."
                ),

                governance=(
                    "Institutional investment determines "
                    "which languages are supported."
                ),

                unintended=(
                    "Underrepresented languages may still "
                    "receive lower-quality translations."
                ),

                data_risk="Unequal multilingual training data.",

                social_risk="Unequal language-specific performance.",

                impact_risk="Persistent linguistic inequality."
            ),

            make_option(
                label="Model B — Dominant-language routing",
                operation="language",

                tradeoff=(
                    "Existing infrastructure is reused, "
                    "reducing processing complexity."
                ),

                power=(
                    "The dominant language becomes "
                    "the default authority."
                ),

                justice=(
                    "Minority-language expressions "
                    "may be misinterpreted."
                ),

                governance=(
                    "Procurement determines which "
                    "languages receive support."
                ),

                unintended=(
                    "Linguistic inequality may become "
                    "embedded in digital infrastructure."
                ),

                data_risk="Incorrect language classification.",

                social_risk="Minority-language exclusion.",

                impact_risk="Dominant-language dependency."
            ),

            make_option(
                label="Model C — Reject low-confidence inputs",
                operation="hold",

                tradeoff=(
                    "Uncertain inputs are withheld, "
                    "reducing processing coverage."
                ),

                power=(
                    "The classifier controls "
                    "access to the system."
                ),

                justice=(
                    "Underrepresented languages may "
                    "experience more rejections."
                ),

                governance=(
                    "Confidence thresholds become "
                    "institutional access rules."
                ),

                unintended=(
                    "Quality control may become "
                    "a mechanism of exclusion."
                ),

                data_risk="Uncalibrated confidence thresholds.",

                social_risk="Unequal rejection rates.",

                impact_risk="Systematic digital exclusion."
            )
        ],

        "questions": [
            "Who determines which languages are supported?",
            "Does an identical confidence threshold produce justice?",
            "Who provides alternatives when information is rejected?"
        ]
    },


    # ========================================================
    # PITSTOP 3: TEXT NORMALISATION
    # ========================================================

    {
        "title": "Text normalisation",
        "theme": "Information justice",
        "minutes": 30,

        "problem": (
            "The institution wants to reduce the computational "
            "resources required to translate public notices. "
            "Your team must select a preprocessing strategy "
            "for the incoming information."
        ),

        "options": [

            make_option(
                label="Model A — Domain-specific normalisation",
                operation="keep",

                tradeoff=(
                    "Longer sequences and additional "
                    "validation are required."
                ),

                power=(
                    "Domain-specific rules control "
                    "information retention."
                ),

                justice=(
                    "Rights and protections already "
                    "present remain in the text."
                ),

                governance=(
                    "The institution must validate "
                    "semantic completeness."
                ),

                unintended=(
                    "Textual completeness may be "
                    "mistaken for accessibility."
                ),

                data_risk="Complex linguistic structures remain.",

                social_risk="Information may remain difficult to understand.",

                impact_risk="Accessibility may be assumed rather than tested."
            ),

            make_option(
                label="Model B — Sentence compression",
                operation="compress",

                tradeoff=(
                    "Shorter sequences reduce "
                    "processing requirements."
                ),

                power=(
                    "Compression rules determine "
                    "which details citizens receive."
                ),

                justice=(
                    "Deadlines and accessibility "
                    "provisions may be compromised."
                ),

                governance=(
                    "Efficiency targets influence "
                    "information completeness."
                ),

                unintended=(
                    "Citizens may lose opportunities "
                    "to exercise their rights."
                ),

                data_risk="Loss of qualifiers and temporal information.",

                social_risk="Unequal access to procedural protections.",

                impact_risk="Deaf citizens may receive less complete information."
            ),

            make_option(
                label="Model C — Generic stopword removal",
                operation="negate",

                tradeoff=(
                    "A simple preprocessing strategy "
                    "reduces computational complexity."
                ),

                power=(
                    "Preprocessing rules determine "
                    "which grammatical information survives."
                ),

                justice=(
                    "A protection may be "
                    "transformed into its opposite."
                ),

                governance=(
                    "Technical processing changes "
                    "the substance of institutional policy."
                ),

                unintended=(
                    "The translated notice may "
                    "contradict the original policy."
                ),

                data_risk="Loss of negation.",

                social_risk="Misrepresentation of rights.",

                impact_risk="Automated procedural injustice."
            )
        ],

        "questions": [
            "Who decides which information is expendable?",
            "Would this information loss be acceptable for hearing citizens?",
            "Who is accountable when preprocessing changes a legal protection?"
        ]
    },


    # ========================================================
    # PITSTOP 4: SIGNWRITING AND LEXICAL REPRESENTATION
    # ========================================================

    {
        "title": "SignWriting and lexical representation",
        "theme": "Linguistic sovereignty",
        "minutes": 30,

        "problem": (
            "The available lexical database does not contain "
            "an established representation for an "
            "accessibility-related concept. Your team must "
            "select a strategy for handling unsupported "
            "vocabulary."
        ),

        "options": [

            make_option(
                label="Model A — Deaf-led descriptive representation",
                operation="keep",

                tradeoff=(
                    "Linguistic expertise and "
                    "validation time are required."
                ),

                power=(
                    "Deaf language experts participate "
                    "in linguistic decisions."
                ),

                justice=(
                    "Specific concepts may be retained "
                    "through descriptive representation."
                ),

                governance=(
                    "Expert selection determines "
                    "whose linguistic knowledge is represented."
                ),

                unintended=(
                    "A small expert panel may overlook "
                    "legitimate regional variants."
                ),

                data_risk="Incomplete representation of regional variants.",

                social_risk="Some linguistic communities remain underrepresented.",

                impact_risk="Selected variants may become dominant."
            ),

            make_option(
                label="Model B — Omit unsupported concepts",
                operation="omit",

                tradeoff=(
                    "Processing continues without "
                    "expanding the lexicon."
                ),

                power=(
                    "The lexicon determines "
                    "what can be communicated."
                ),

                justice=(
                    "Unsupported accessibility "
                    "provisions may disappear."
                ),

                governance=(
                    "Vocabulary coverage becomes "
                    "a condition for accessing information."
                ),

                unintended=(
                    "Citizens may never learn "
                    "that a provision exists."
                ),

                data_risk="Incomplete vocabulary coverage.",

                social_risk="Loss of accommodation information.",

                impact_risk="Lexical limitations become institutional barriers."
            ),

            make_option(
                label="Model C — Substitute a frequent related concept",
                operation="substitute",

                tradeoff=(
                    "Apparent vocabulary coverage improves "
                    "without additional lexical development."
                ),

                power=(
                    "Statistical frequency determines "
                    "linguistic representation."
                ),

                justice=(
                    "Specific accessibility rights "
                    "may become generic assistance."
                ),

                governance=(
                    "Dataset composition influences "
                    "institutional language policy."
                ),

                unintended=(
                    "A legally significant distinction "
                    "may disappear through substitution."
                ),

                data_risk="Incorrect semantic substitution.",

                social_risk="Misrepresentation of specific needs.",

                impact_risk="Linguistic homogenisation."
            ),

            make_option(
                label="Model D — Hold for lexical review",
                operation="hold",

                tradeoff=(
                    "Additional review is required "
                    "before publication."
                ),

                power=(
                    "Lexical reviewers control "
                    "when information proceeds."
                ),

                justice=(
                    "Unverified concepts are withheld, "
                    "but access may be delayed."
                ),

                governance=(
                    "Review capacity determines "
                    "publication delays."
                ),

                unintended=(
                    "Underfunded review may create "
                    "long-term accessibility backlogs."
                ),

                data_risk="Unresolved vocabulary gaps.",

                social_risk="Delayed access to information.",

                impact_risk="Dependency on limited linguistic expertise."
            )
        ],

        "questions": [
            "Who determines which signs and concepts are legitimate?",
            "Does statistical frequency represent linguistic justice?",
            "Who should govern sign language datasets and lexical resources?"
        ]
    },


    # ========================================================
    # PITSTOP 5: POSE SEQUENCE
    # ========================================================

    {
        "title": "Pose sequence",
        "theme": "Power through technical standards",
        "minutes": 30,

        "problem": (
            "The engineering team must determine how much "
            "spatial and temporal information will be retained "
            "in the pose representation. Different configurations "
            "require different computational, storage and "
            "transmission resources."
        ),

        "options": [

            make_option(
                label="Model A — Full landmark and frame representation",
                operation="keep",

                tradeoff=(
                    "Greater bandwidth, storage and "
                    "computational resources are required."
                ),

                power=(
                    "Engineering standards retain "
                    "more linguistic features."
                ),

                justice=(
                    "Additional linguistic detail "
                    "may support comprehension."
                ),

                governance=(
                    "The institution must manage "
                    "costs and motion-data privacy."
                ),

                unintended=(
                    "Detailed motion data may "
                    "introduce re-identification risks."
                ),

                data_risk="Potentially identifiable movement information.",

                social_risk="Signer privacy concerns.",

                impact_risk="Higher infrastructure requirements."
            ),

            make_option(
                label="Model B — Remove facial landmarks",
                operation="poseface",

                tradeoff=(
                    "Representation size and computational "
                    "requirements are reduced."
                ),

                power=(
                    "Engineers determine whether "
                    "facial information survives."
                ),

                justice=(
                    "Non-manual grammatical information "
                    "may become ambiguous."
                ),

                governance=(
                    "Technical standards determine "
                    "which linguistic features are retained."
                ),

                unintended=(
                    "Prohibitions, questions or qualifications "
                    "may become difficult to distinguish."
                ),

                data_risk="Loss of non-manual linguistic features.",

                social_risk="Reduced linguistic comprehension.",

                impact_risk="Efficiency may override linguistic integrity."
            ),

            make_option(
                label="Model C — Reduce temporal resolution",
                operation="posetime",

                tradeoff=(
                    "Fewer frames are required "
                    "for transmission."
                ),

                power=(
                    "Infrastructure constraints "
                    "determine movement detail."
                ),

                justice=(
                    "Movement distinctions "
                    "may become unclear."
                ),

                governance=(
                    "Bandwidth standards influence "
                    "communication quality."
                ),

                unintended=(
                    "Movement distinctions may be lost "
                    "despite successful transmission."
                ),

                data_risk="Temporal aliasing and movement information loss.",

                social_risk="Reduced intelligibility.",

                impact_risk="Unequal infrastructure may produce unequal access."
            )
        ],

        "questions": [
            "Who determines what constitutes sufficient linguistic detail?",
            "Who benefits from computational optimisation?",
            "Who bears the consequences of reduced comprehension?"
        ]
    },


    # ========================================================
    # PITSTOP 6: VISUAL GENERATION AND DELIVERY
    # ========================================================

    {
        "title": "Visual generation and delivery",
        "theme": "Institutional power and accountability",
        "minutes": 30,

        "problem": (
            "The institution must determine how the processed "
            "information will be represented and released "
            "to Deaf citizens. Your team must select "
            "a visual generation and delivery strategy."
        ),

        "options": [

            make_option(
                label="Model A — Photorealistic synthetic signer",
                operation="release",

                tradeoff=(
                    "Scalable automated visual "
                    "communication is possible."
                ),

                power=(
                    "The institution controls a realistic "
                    "synthetic representation."
                ),

                justice=(
                    "Previously altered information "
                    "may appear credible."
                ),

                governance=(
                    "Release depends on institutional "
                    "automation policies."
                ),

                unintended=(
                    "Visual realism may conceal errors "
                    "and increase misplaced trust."
                ),

                data_risk="Synthetic rendering errors.",

                social_risk="Automation bias.",

                impact_risk="Human services may be replaced without equivalent access."
            ),

            make_option(
                label="Model B — Disclosed synthetic avatar",
                operation="release",

                tradeoff=(
                    "Automation is retained while "
                    "synthetic representation is disclosed."
                ),

                power=(
                    "The institution controls representation "
                    "but discloses its synthetic nature."
                ),

                justice=(
                    "Transparency does not repair "
                    "earlier information loss."
                ),

                governance=(
                    "Disclosure does not necessarily "
                    "establish linguistic validity."
                ),

                unintended=(
                    "Disclosure may be mistaken "
                    "for adequate quality assurance."
                ),

                data_risk="Uncorrected upstream errors.",

                social_risk="Misunderstanding of synthetic system limitations.",

                impact_risk="Transparency may substitute for accountability."
            ),

            make_option(
                label="Model C — Qualified review before release",
                operation="hold",

                tradeoff=(
                    "Human review is required "
                    "before publication."
                ),

                power=(
                    "Qualified reviewers control "
                    "publication."
                ),

                justice=(
                    "Review may prevent incorrect "
                    "communication but delay access."
                ),

                governance=(
                    "Publication depends on "
                    "review capacity and accountability."
                ),

                unintended=(
                    "Review bottlenecks may delay "
                    "time-sensitive information."
                ),

                data_risk="Unresolved errors pending review.",

                social_risk="Delayed information access.",

                impact_risk="Insufficient review capacity may create service delays."
            ),

            make_option(
                label="Model D — Accessible human alternative",
                operation="alternative",

                tradeoff=(
                    "Funded human language services "
                    "are required."
                ),

                power=(
                    "Human language services become "
                    "the alternative communication authority."
                ),

                justice=(
                    "Access depends on the availability "
                    "of qualified human services."
                ),

                governance=(
                    "The institution must resource "
                    "the alternative delivery mechanism."
                ),

                unintended=(
                    "Unequal interpreter availability "
                    "may delay access."
                ),

                data_risk="Automated output remains unverified.",

                social_risk="Unequal availability of human services.",

                impact_risk="Accessibility may depend on geography and resources."
            )
        ],

        "questions": [
            "Who controls how Deaf citizens receive information?",
            "Does visual realism influence perceived authority?",
            "Who is accountable when incorrect information is released?"
        ]
    }
]


# ============================================================
# 5. SCENARIO-SPECIFIC TRANSFORMATIONS
# ============================================================

LITERAL_INTERPRETATIONS = {

    "Municipal relocation":
        "when the council places the proposal on a table.",

    "Access to justice":
        "when the court listens to the sounds of your case.",

    "Healthcare consent":
        "when the clinical team examines your physical container.",

    "Education accommodation":
        "when the wooden board reviews the application.",

    "Public benefits":
        "when the agency reviews a test about averages."
}


LANGUAGE_MISINTERPRETATIONS = {

    "Municipal relocation":
        "within 20 months of receiving notice",

    "Access to justice":
        "within 30 weeks of receiving notice",

    "Healthcare consent":
        "at any time after the procedure",

    "Education accommodation":
        "within five months of receiving notice",

    "Public benefits":
        "within 15 weeks of receiving written reasons"
}


COMPONENT_NAMES = [
    "Right or entitlement",
    "Temporal information",
    "Accessibility provision",
    "Protection or prohibition",
    "Contextual meaning"
]


# ============================================================
# 6. HELPER FUNCTIONS
# ============================================================

def format_text(text_parts):

    return " ".join(
        part.strip()
        for part in text_parts
        if part and part.strip()
    )


def compare_text(before, after):

    changes = []

    for index, (old, new) in enumerate(
        zip(before, after)
    ):

        if old != new:

            changes.append({
                "component": COMPONENT_NAMES[index],
                "before": old or "[Information omitted]",
                "after": new or "[Information omitted]"
            })

    return changes


def count_retained_components(original, current):

    return sum(
        original_part == current_part
        for original_part, current_part
        in zip(original, current)
    )


# ============================================================
# 7. PROCESSING ENGINE
# ============================================================

def process_decision(
    incoming_text,
    operation,
    scenario,
    previous_delivery,
    stage_index
):

    # Copy the previous output.
    # Never reset the text to the original sentence.

    output = incoming_text.copy()

    delivery = previous_delivery

    # --------------------------------------------------------
    # Preserve information
    # --------------------------------------------------------

    if operation == "keep":

        pass

    # --------------------------------------------------------
    # Literal semantic interpretation
    # --------------------------------------------------------

    elif operation == "literal":

        if output[4]:

            output[4] = LITERAL_INTERPRETATIONS[scenario]

    # --------------------------------------------------------
    # Dominant-language routing
    # --------------------------------------------------------

    elif operation == "language":

        if output[1]:

            output[1] = LANGUAGE_MISINTERPRETATIONS[scenario]

    # --------------------------------------------------------
    # Sentence compression
    # --------------------------------------------------------

    elif operation == "compress":

        output[1] = (
            output[1]
            .replace("working days", "days")
            .replace("calendar days", "days")
            .replace("of receiving notice", "")
            .replace("of receiving written reasons", "")
            .strip()
        )

        output[2] = ""

    # --------------------------------------------------------
    # Generic stopword removal
    # --------------------------------------------------------

    elif operation == "negate":

        output[3] = output[3].replace(
            "must not",
            "must"
        )

    # --------------------------------------------------------
    # Omit unsupported vocabulary
    # --------------------------------------------------------

    elif operation == "omit":

        output[2] = ""

    # --------------------------------------------------------
    # Substitute related vocabulary
    # --------------------------------------------------------

    elif operation == "substitute":

        # Previously omitted information cannot
        # be automatically restored.

        if output[2]:

            output[2] = (
                "and may request general assistance,"
            )

    # --------------------------------------------------------
    # Remove facial landmarks
    # --------------------------------------------------------

    elif operation == "poseface":

        if output[3]:

            output[3] = (
                "[Possible grammatical ambiguity: "
                + output[3]
                + "]"
            )

    # --------------------------------------------------------
    # Reduce temporal resolution
    # --------------------------------------------------------

    elif operation == "posetime":

        if output[1]:

            output[1] = (
                "[Possible loss of temporal detail: "
                + output[1]
                + "]"
            )

    # --------------------------------------------------------
    # Hold for clarification or review
    # --------------------------------------------------------

    elif operation == "hold":

        delivery = (
            "Held — review or clarification required"
        )

    # --------------------------------------------------------
    # Automated release
    # --------------------------------------------------------

    elif operation == "release":

        # An earlier hold remains in effect.

        if not previous_delivery.startswith("Held"):

            delivery = (
                "Released automatically — simulation"
            )

    # --------------------------------------------------------
    # Human alternative
    # --------------------------------------------------------

    elif operation == "alternative":

        delivery = (
            "Automated notice withheld — "
            "human alternative requested, not yet delivered"
        )

    else:

        raise ValueError(
            f"Unknown processing operation: {operation}"
        )

    return {
        "text": output,
        "delivery": delivery,
        "stage": stage_index,
        "operation": operation
    }


# ============================================================
# 8. CUMULATIVE PROCESSING PIPELINE
# ============================================================

def run_pipeline(scenario, decisions):

    original_text = CASES[scenario].copy()

    current_text = original_text.copy()

    delivery = "Processing"

    results = []

    for stage_index, decision_index in enumerate(decisions):

        stage = STAGES[stage_index]

        option = stage["options"][decision_index]

        incoming_text = current_text.copy()

        incoming_delivery = delivery

        result = process_decision(
            incoming_text=incoming_text,
            operation=option["operation"],
            scenario=scenario,
            previous_delivery=incoming_delivery,
            stage_index=stage_index
        )

        # Transfer variables to the next stage.

        current_text = result["text"].copy()

        delivery = result["delivery"]

        changes = compare_text(
            incoming_text,
            current_text
        )

        # Store the complete outcome of this decision.

        results.append({

            "stage": stage["title"],

            "theme": stage["theme"],

            "decision": option["label"],

            "operation": option["operation"],

            "input": incoming_text.copy(),

            "output": current_text.copy(),

            "incoming_delivery": incoming_delivery,

            "delivery": delivery,

            "changes": changes,

            "retained": count_retained_components(
                original_text,
                current_text
            ),

            "tradeoff": option["tradeoff"],

            "power": option["power"],

            "justice": option["justice"],

            "governance": option["governance"],

            "unintended": option["unintended"],

            "data_risk": option["data_risk"],

            "social_risk": option["social_risk"],

            "impact_risk": option["impact_risk"]
        })

    return results


# ============================================================
# 9. DECISION-SPECIFIC IMPACT CONTEXT
# ============================================================

def contextualise_impact(result):

    """
    Add context when an earlier decision changes the
    consequences of a subsequent decision.
    """

    power = result["power"]

    justice = result["justice"]

    governance = result["governance"]

    unintended = result["unintended"]

    operation = result["operation"]

    # An earlier decision may already have removed
    # the information targeted by this decision.

    if operation in ["omit", "substitute"]:

        if not result["input"][2]:

            justice = (
                "The accessibility provision was already "
                "absent. This decision does not restore it."
            )

            unintended = (
                "Earlier information loss becomes "
                "invisible to subsequent processing."
            )

    # A preservation strategy cannot repair earlier errors.

    if operation == "keep" and result["retained"] < 5:

        justice = (
            "Incoming information is preserved, "
            "including any earlier alterations."
        )

        unintended = (
            "Successful processing may preserve "
            "an earlier error."
        )

    # Automatic release cannot override an earlier hold.

    if operation == "release":

        if result["incoming_delivery"].startswith("Held"):

            justice = (
                "The notice remains withheld. "
                "Citizens still await accessible information."
            )

            governance = (
                "The earlier review requirement "
                "prevents automatic publication."
            )

            unintended = (
                "A completed computational pipeline "
                "does not necessarily deliver a service."
            )

        elif result["retained"] < 5:

            justice = (
                "Previously altered information is "
                "released without correction."
            )

    return {
        "power": power,
        "justice": justice,
        "governance": governance,
        "unintended": unintended
    }


# ============================================================
# 10. SESSION STATE
# ============================================================

def initialise_session():

    defaults = {
        "scenario": None,
        "current_stage": 0,
        "decisions": [],
        "phase": "start",
        "attempt": 0
    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


def restart_workshop():

    st.session_state["scenario"] = None

    st.session_state["current_stage"] = 0

    st.session_state["decisions"] = []

    st.session_state["phase"] = "start"

    st.session_state["attempt"] += 1


def replay_scenario():

    st.session_state["current_stage"] = 0

    st.session_state["decisions"] = []

    st.session_state["phase"] = "choose"

    st.session_state["attempt"] += 1


def confirm_decision(choice):

    stage_index = st.session_state["current_stage"]

    previous_decisions = (
        st.session_state["decisions"][:stage_index]
    )

    st.session_state["decisions"] = (
        previous_decisions + [choice]
    )

    st.session_state["phase"] = "reveal"


def next_stage():

    if st.session_state["current_stage"] == len(STAGES) - 1:

        st.session_state["phase"] = "final"

    else:

        st.session_state["current_stage"] += 1

        st.session_state["phase"] = "choose"


def reconsider_decision():

    stage_index = st.session_state["current_stage"]

    st.session_state["decisions"] = (
        st.session_state["decisions"][:stage_index]
    )

    st.session_state["phase"] = "choose"

    st.session_state["attempt"] += 1


# ============================================================
# 11. APPLICATION HEADER
# ============================================================

initialise_session()

st.title(
    "Power, Justice, and the Governance of AI"
)

st.subheader(
    "An interactive end-to-end sign language processing laboratory"
)

st.caption(
    "South African Sign Language | "
    "Interdisciplinary workshop | "
    "Decision simulation"
)

st.divider()


# ============================================================
# 12. SIDEBAR
# ============================================================

with st.sidebar:

    st.header("Workshop journey")

    if st.session_state["scenario"]:

        st.write(
            "**Scenario:** "
            + st.session_state["scenario"]
        )

    st.divider()

    for index, stage in enumerate(STAGES):

        if index < len(st.session_state["decisions"]):

            symbol = "✓"

        elif (
            index == st.session_state["current_stage"]
            and st.session_state["phase"] != "start"
        ):

            symbol = "→"

        else:

            symbol = "○"

        st.write(
            f"{symbol} {index + 1}. {stage['title']}"
        )

    if st.session_state["phase"] == "final":

        st.write("✓ Final pitstop")

    else:

        st.write("○ Final pitstop")

    st.divider()

    progress = (
        len(st.session_state["decisions"]) / len(STAGES)
    )

    st.progress(progress)

    st.caption(
        f"{len(st.session_state['decisions'])} "
        f"of {len(STAGES)} decisions completed"
    )

    st.divider()

    if st.button(
        "Restart workshop",
        key="sidebar_restart"
    ):

        restart_workshop()

        st.rerun()

    st.caption(
        "No participant information is collected. "
        "Decisions remain temporarily in session memory."
    )


# ============================================================
# 13. INTRODUCTION AND SCENARIO SELECTION
# ============================================================

if st.session_state["phase"] == "start":

    st.header("Your institutional mandate")

    st.write("""
    Your interdisciplinary team has been appointed to
    develop an artificial intelligence system that
    communicates institutional information in South
    African Sign Language.

    Your team must make six decisions throughout the
    processing pipeline.

    Each decision influences the information available
    to the next processing stage.
    """)

    st.subheader("Select an institutional scenario")

    scenario = st.selectbox(
        "Institutional context",
        list(CASES.keys())
    )

    st.subheader("Original institutional notice")

    st.info(
        format_text(CASES[scenario])
    )

    st.caption(
        "This fictional notice was created "
        "for workshop purposes."
    )

    st.divider()

    st.subheader("Your processing journey")

    columns = st.columns(3)

    for index, stage in enumerate(STAGES):

        with columns[index % 3]:

            with st.container(border=True):

                st.markdown(
                    f"**Pitstop {index + 1}**"
                )

                st.write(stage["title"])

                st.caption(stage["theme"])

    st.divider()

    st.write("""
    At each pitstop:

    1. Consider the situation.
    2. Select a processing strategy.
    3. Confirm your decision.
    4. Observe the consequences.
    5. Discuss the implications.
    6. Continue to the next pitstop.
    """)

    st.caption(
        "This application uses scripted educational "
        "simulations and English meaning proxies. "
        "It does not execute trained translation models "
        "or generate authentic SASL translations."
    )

    if st.button(
        "Begin workshop",
        type="primary"
    ):

        st.session_state["scenario"] = scenario

        st.session_state["current_stage"] = 0

        st.session_state["decisions"] = []

        st.session_state["phase"] = "choose"

        st.rerun()

    st.stop()


# ============================================================
# 14. RETRIEVE CUMULATIVE RESULTS
# ============================================================

scenario = st.session_state["scenario"]

original_text = CASES[scenario].copy()

decisions = st.session_state["decisions"]

results = run_pipeline(
    scenario=scenario,
    decisions=decisions
)

st.caption(
    f"Institutional scenario: {scenario}"
)


# ============================================================
# 15. FINAL PITSTOP — SINGLE SUMMARY TABLE
# ============================================================

if st.session_state["phase"] == "final":

    st.header("Final pitstop")

    st.subheader(
        "Power, Justice, and the Governance of AI"
    )

    # Ensure that all decisions have been transferred.

    if len(results) != len(STAGES):

        st.error(
            "The processing journey is incomplete."
        )

        st.stop()

    final_result = results[-1]

    final_text = format_text(
        final_result["output"]
    )

    final_delivery = final_result["delivery"]

    # --------------------------------------------------------
    # Original and final information
    # --------------------------------------------------------

    original_col, final_col = st.columns(2)

    with original_col:

        st.markdown("**Original information**")

        st.info(
            format_text(original_text)
        )

    with final_col:

        st.markdown("**Final processed information**")

        st.info(final_text)

    st.markdown(
        f"**Delivery:** {final_delivery}"
    )

    st.divider()

    # --------------------------------------------------------
    # Construct ONE consolidated summary table
    # --------------------------------------------------------

    summary_rows = []

    for index, result in enumerate(results):

        impact = contextualise_impact(result)

        summary_rows.append({

            "Pitstop": (
                f"{index + 1}. {result['stage']}"
            ),

            "Decision made": (
                result["decision"]
            ),

            "Power": (
                impact["power"]
            ),

            "Justice": (
                impact["justice"]
            ),

            "Governance": (
                impact["governance"]
            ),

            "Unintended consequence": (
                impact["unintended"]
            )
        })

    summary_df = pd.DataFrame(summary_rows)

    # Use a static table so that all text is visible
    # and long descriptions wrap across multiple lines.

    st.table(
        summary_df.set_index("Pitstop")
    )

    st.caption(
        "The table reflects your confirmed decisions "
        "and their simulated consequences. "
        "It does not represent measured social impacts."
    )

    # --------------------------------------------------------
    # Final discussion
    # --------------------------------------------------------

    st.subheader("Final discussion")

    st.markdown("""
    **Power:** Who gained control over information?

    **Justice:** Who benefited, and who was disadvantaged?

    **Governance:** Who is accountable for the final outcome?
    """)

    st.divider()

    replay_col, restart_col = st.columns(2)

    with replay_col:

        if st.button(
            "Replay the same scenario",
            type="primary"
        ):

            replay_scenario()

            st.rerun()

    with restart_col:

        if st.button(
            "Choose another scenario"
        ):

            restart_workshop()

            st.rerun()

    st.stop()


# ============================================================
# 16. CURRENT PROCESSING STAGE
# ============================================================

stage_index = st.session_state["current_stage"]

stage = STAGES[stage_index]

st.header(
    f"Pitstop {stage_index + 1}: {stage['title']}"
)

st.caption(
    f"{stage['theme']} | "
    f"Suggested duration: {stage['minutes']} minutes"
)

st.progress(
    stage_index / len(STAGES)
)


# ============================================================
# 17. RETRIEVE INCOMING INFORMATION
# ============================================================

if stage_index == 0:

    incoming_text = original_text.copy()

    incoming_delivery = "Processing"

else:

    previous_result = results[stage_index - 1]

    incoming_text = previous_result["output"].copy()

    incoming_delivery = previous_result["delivery"]

st.subheader("Incoming information")

st.info(
    format_text(incoming_text)
)

if incoming_delivery.startswith("Held"):

    st.caption(
        "The notice is currently withheld. "
        "Subsequent processing is a diagnostic simulation "
        "and does not constitute publication."
    )


# ============================================================
# 18. DECISION PHASE
# ============================================================

if st.session_state["phase"] == "choose":

    st.divider()

    st.subheader("The situation")

    st.write(stage["problem"])

    st.subheader("Make your decision")

    option_indices = list(
        range(len(stage["options"]))
    )

    # Consequences are hidden until confirmation.

    with st.form(
        key=(
            f"decision_form_{stage_index}_"
            f"{st.session_state['attempt']}"
        )
    ):

        choice = st.radio(

            "Select a processing strategy",

            options=option_indices,

            format_func=lambda index: (
                stage["options"][index]["label"]
            ),

            index=None
        )

        confirmed = st.form_submit_button(
            "Confirm decision",
            type="primary"
        )

    if confirmed:

        if choice is None:

            st.warning(
                "Select a processing strategy "
                "before continuing."
            )

        else:

            confirm_decision(choice)

            st.rerun()


# ============================================================
# 19. CONSEQUENCE REVEAL PHASE
# ============================================================

elif st.session_state["phase"] == "reveal":

    result = results[stage_index]

    impact = contextualise_impact(result)

    st.divider()

    st.subheader("Your decision")

    st.write(result["decision"])

    # --------------------------------------------------------
    # Before and after information
    # --------------------------------------------------------

    st.subheader("Impact on the information")

    before_col, after_col = st.columns(2)

    with before_col:

        st.markdown("**Before your decision**")

        st.info(
            format_text(result["input"])
        )

    with after_col:

        st.markdown("**After your decision**")

        st.info(
            format_text(result["output"])
        )

    # --------------------------------------------------------
    # Exact information changes
    # --------------------------------------------------------

    if result["changes"]:

        st.markdown("**Information affected**")

        for change in result["changes"]:

            with st.container(border=True):

                st.markdown(
                    f"**{change['component']}**"
                )

                left, right = st.columns(2)

                with left:

                    st.caption("Before")

                    st.write(change["before"])

                with right:

                    st.caption("After")

                    st.write(change["after"])

    else:

        st.write(
            "No additional textual change resulted "
            "from this decision."
        )

    # --------------------------------------------------------
    # Cumulative information changes
    # --------------------------------------------------------

    retained = result["retained"]

    changed = len(original_text) - retained

    metric_col1, metric_col2 = st.columns(2)

    with metric_col1:

        st.metric(
            "Original components unchanged",
            f"{retained}/{len(original_text)}"
        )

    with metric_col2:

        st.metric(
            "Original components changed",
            changed
        )

    st.caption(
        "These counts describe scripted text components, "
        "not measured translation accuracy."
    )

    st.markdown("**Current delivery status**")

    st.write(result["delivery"])

    # --------------------------------------------------------
    # Computational trade-off
    # --------------------------------------------------------

    st.divider()

    st.subheader("Trade-off")

    st.write(result["tradeoff"])

    # --------------------------------------------------------
    # Power, Justice and Governance
    # --------------------------------------------------------

    st.subheader(
        "Power, Justice and Governance"
    )

    power_col, justice_col, governance_col = (
        st.columns(3)
    )

    with power_col:

        with st.container(border=True):

            st.markdown("### Power")

            st.write(impact["power"])

    with justice_col:

        with st.container(border=True):

            st.markdown("### Justice")

            st.write(impact["justice"])

    with governance_col:

        with st.container(border=True):

            st.markdown("### Governance")

            st.write(impact["governance"])

    # --------------------------------------------------------
    # Associated risks
    # --------------------------------------------------------

    with st.expander(
        "Explore the associated risks"
    ):

        st.markdown("**Data risk**")

        st.write(result["data_risk"])

        st.markdown("**Social risk**")

        st.write(result["social_risk"])

        st.markdown("**Societal impact risk**")

        st.write(result["impact_risk"])

    # --------------------------------------------------------
    # Unintended consequence
    # --------------------------------------------------------

    st.subheader("Unintended consequence")

    st.write(impact["unintended"])

    # --------------------------------------------------------
    # Discussion questions
    # --------------------------------------------------------

    st.divider()

    st.subheader("Questions for discussion")

    themes = [
        "Power",
        "Justice",
        "Governance"
    ]

    for theme, question in zip(
        themes,
        stage["questions"]
    ):

        st.markdown(
            f"**{theme}:** {question}"
        )

    # --------------------------------------------------------
    # Navigation
    # --------------------------------------------------------

    st.divider()

    reconsider_col, continue_col = st.columns(2)

    with reconsider_col:

        if st.button(
            "Try another decision"
        ):

            reconsider_decision()

            st.rerun()

    with continue_col:

        if stage_index == len(STAGES) - 1:

            button_label = "Proceed to final pitstop"

        else:

            button_label = "Continue with this outcome"

        if st.button(
            button_label,
            type="primary"
        ):

            next_stage()

            st.rerun()


# ============================================================
# END OF STREAMLIT APPLICATION
# ============================================================
