import streamlit as st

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
        max-width: 1200px;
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
</style>
""", unsafe_allow_html=True)


# ============================================================
# 2. WORKSHOP SCENARIOS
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
# 3. WORKSHOP PROCESSING STAGES
# ============================================================

STAGES = [

    # --------------------------------------------------------
    # STAGE 1: SEMANTIC INTERPRETATION
    # --------------------------------------------------------

    {
        "title": "Semantic interpretation",
        "theme": "Interpretive power",
        "minutes": 25,

        "problem": (
            "The institution is developing an automated "
            "translation system. The source notice contains "
            "terminology that may have different meanings "
            "depending on its institutional context. "
            "Your team must select an interpretation strategy."
        ),

        "options": [

            {
                "label": "Model A — Context-aware interpretation",
                "operation": "keep",

                "tradeoff": (
                    "Requires contextual information, domain "
                    "expertise and additional processing."
                ),

                "power": (
                    "Authority over meaning is shared between "
                    "the model and institutional domain experts."
                ),

                "justice": (
                    "Procedural meaning may be preserved, "
                    "although institutional assumptions can remain."
                ),

                "governance": (
                    "The institution determines which contextual "
                    "information is considered authoritative."
                ),

                "unintended": (
                    "The model may reproduce institutional "
                    "assumptions that citizens cannot challenge."
                ),

                "data_risk": (
                    "Incomplete or biased contextual information."
                ),

                "social_risk": (
                    "Institutional interpretations may override "
                    "individual experiences."
                ),

                "impact_risk": (
                    "Institutional perspectives may become "
                    "embedded in automated communication."
                )
            },

            {
                "label": "Model B — Literal dictionary interpretation",
                "operation": "literal",

                "tradeoff": (
                    "Requires fewer contextual resources and "
                    "supports rapid processing."
                ),

                "power": (
                    "The dictionary determines the meaning "
                    "communicated to the citizen."
                ),

                "justice": (
                    "Citizens may receive an incorrect "
                    "interpretation of an institutional procedure."
                ),

                "governance": (
                    "Responsibility for dictionary-based "
                    "interpretation remains with the institution."
                ),

                "unintended": (
                    "An institutional procedure may be interpreted "
                    "as an unrelated physical action."
                ),

                "data_risk": (
                    "Incorrect word-sense disambiguation."
                ),

                "social_risk": (
                    "Citizens may misunderstand their rights."
                ),

                "impact_risk": (
                    "Systematic misinterpretation of public notices."
                )
            },

            {
                "label": "Model C — Clarification-first interpretation",
                "operation": "hold",

                "tradeoff": (
                    "Processing pauses until additional "
                    "information becomes available."
                ),

                "power": (
                    "Clarification personnel control when "
                    "the information can proceed."
                ),

                "justice": (
                    "Avoiding incorrect interpretation may "
                    "come at the expense of timely access."
                ),

                "governance": (
                    "The institution becomes responsible for "
                    "providing clarification within relevant deadlines."
                ),

                "unintended": (
                    "A citizen may miss an opportunity to exercise "
                    "a right while awaiting clarification."
                ),

                "data_risk": (
                    "Incomplete information prevents processing."
                ),

                "social_risk": (
                    "Delayed access to essential information."
                ),

                "impact_risk": (
                    "Clarification backlogs may become "
                    "institutional barriers."
                )
            }
        ],

        "questions": [
            "Who has the authority to determine meaning?",
            "Who bears the consequences of guessing or waiting?",
            "Who is accountable when clarification is delayed?"
        ]
    },


    # --------------------------------------------------------
    # STAGE 2: LANGUAGE IDENTIFICATION
    # --------------------------------------------------------

    {
        "title": "Language identification",
        "theme": "Linguistic justice",
        "minutes": 25,

        "problem": (
            "The institution operates in a multilingual "
            "environment. Assume that the source notice contains "
            "an expression from an underrepresented language "
            "and that the language classifier has low confidence. "
            "The English text displayed is a meaning proxy. "
            "Choose how the system will process the input."
        ),

        "options": [

            {
                "label": "Model A — Multilingual contextual routing",
                "operation": "keep",

                "tradeoff": (
                    "Requires additional language resources "
                    "and validation."
                ),

                "power": (
                    "Interpretive authority is distributed "
                    "across supported languages."
                ),

                "justice": (
                    "More linguistic communities may be included, "
                    "although resource inequalities remain."
                ),

                "governance": (
                    "The institution determines which languages "
                    "receive investment and support."
                ),

                "unintended": (
                    "Underrepresented languages may still "
                    "receive lower-quality translations."
                ),

                "data_risk": (
                    "Unequal multilingual training resources."
                ),

                "social_risk": (
                    "Unequal language-specific performance."
                ),

                "impact_risk": (
                    "Existing language inequalities may persist."
                )
            },

            {
                "label": "Model B — Dominant-language routing",
                "operation": "language",

                "tradeoff": (
                    "Uses existing infrastructure and "
                    "reduces processing complexity."
                ),

                "power": (
                    "The dominant language becomes the "
                    "default interpretive authority."
                ),

                "justice": (
                    "Minority-language expressions may "
                    "be incorrectly interpreted."
                ),

                "governance": (
                    "Procurement decisions determine which "
                    "languages receive adequate support."
                ),

                "unintended": (
                    "Linguistic inequality may become "
                    "embedded in public digital infrastructure."
                ),

                "data_risk": (
                    "Incorrect language classification."
                ),

                "social_risk": (
                    "Exclusion of minority-language users."
                ),

                "impact_risk": (
                    "Dominant-language dependency."
                )
            },

            {
                "label": "Model C — Reject low-confidence inputs",
                "operation": "hold",

                "tradeoff": (
                    "Avoids uncertain processing but "
                    "reduces the number of accepted inputs."
                ),

                "power": (
                    "The classifier determines which "
                    "information enters the system."
                ),

                "justice": (
                    "Citizens associated with underrepresented "
                    "languages may experience more rejections."
                ),

                "governance": (
                    "Threshold policies become mechanisms "
                    "for controlling access."
                ),

                "unintended": (
                    "A quality assurance mechanism may "
                    "become a mechanism of social exclusion."
                ),

                "data_risk": (
                    "Uncalibrated classification thresholds."
                ),

                "social_risk": (
                    "Unequal rejection rates."
                ),

                "impact_risk": (
                    "Systematic exclusion from digital services."
                )
            }
        ],

        "questions": [
            "Who determines which languages are supported?",
            "Does an identical confidence threshold produce justice?",
            "Who provides alternatives when the system rejects information?"
        ]
    },


    # --------------------------------------------------------
    # STAGE 3: TEXT NORMALISATION
    # --------------------------------------------------------

    {
        "title": "Text normalisation",
        "theme": "Information justice",
        "minutes": 30,

        "problem": (
            "The institution wants to reduce the computational "
            "resources required to process public notices. "
            "Your team must select a text preprocessing strategy."
        ),

        "options": [

            {
                "label": "Model A — Domain-specific normalisation",
                "operation": "keep",

                "tradeoff": (
                    "Retains longer sequences and requires "
                    "additional domain-specific validation."
                ),

                "power": (
                    "Domain-specific processing rules determine "
                    "which information is retained."
                ),

                "justice": (
                    "Rights, conditions and protections already "
                    "present in the text remain available."
                ),

                "governance": (
                    "The institution bears responsibility "
                    "for validating the retained information."
                ),

                "unintended": (
                    "Preserving written information may "
                    "be mistaken for ensuring comprehension."
                ),

                "data_risk": (
                    "Complex information may remain difficult "
                    "to represent linguistically."
                ),

                "social_risk": (
                    "Information may remain inaccessible "
                    "despite textual completeness."
                ),

                "impact_risk": (
                    "Institutions may equate completeness "
                    "with accessibility."
                )
            },

            {
                "label": "Model B — Sentence compression",
                "operation": "compress",

                "tradeoff": (
                    "Reduces sequence length and "
                    "computational requirements."
                ),

                "power": (
                    "Compression rules determine which "
                    "details citizens receive."
                ),

                "justice": (
                    "Procedural deadlines and accessibility "
                    "provisions may be compromised."
                ),

                "governance": (
                    "Institutional efficiency targets influence "
                    "the completeness of public communication."
                ),

                "unintended": (
                    "Citizens may lose opportunities to "
                    "exercise rights or request accommodation."
                ),

                "data_risk": (
                    "Loss of qualifiers and temporal information."
                ),

                "social_risk": (
                    "Unequal access to procedural protections."
                ),

                "impact_risk": (
                    "Deaf citizens may receive less complete "
                    "information than hearing citizens."
                )
            },

            {
                "label": "Model C — Generic stopword removal",
                "operation": "negate",

                "tradeoff": (
                    "Uses a simple and computationally "
                    "inexpensive preprocessing strategy."
                ),

                "power": (
                    "Generic preprocessing rules determine "
                    "which grammatical information survives."
                ),

                "justice": (
                    "A prohibition protecting citizens "
                    "may become its opposite."
                ),

                "governance": (
                    "A technical preprocessing decision "
                    "changes the substance of institutional communication."
                ),

                "unintended": (
                    "The institution may communicate an "
                    "instruction that contradicts its original policy."
                ),

                "data_risk": (
                    "Loss of negation and grammatical polarity."
                ),

                "social_risk": (
                    "Misrepresentation of rights and obligations."
                ),

                "impact_risk": (
                    "Automated communication may undermine "
                    "procedural justice."
                )
            }
        ],

        "questions": [
            "Who decides which information is expendable?",
            "Would the same information loss be acceptable for hearing citizens?",
            "Who is accountable when preprocessing changes a legal protection?"
        ]
    },


    # --------------------------------------------------------
    # STAGE 4: SIGNWRITING AND LEXICAL REPRESENTATION
    # --------------------------------------------------------

    {
        "title": "SignWriting and lexical representation",
        "theme": "Linguistic sovereignty",
        "minutes": 30,

        "problem": (
            "The lexical database does not contain an established "
            "representation for an accessibility-related concept. "
            "Your team must select a strategy for handling "
            "unsupported vocabulary."
        ),

        "options": [

            {
                "label": "Model A — Deaf-led descriptive representation",
                "operation": "keep",

                "tradeoff": (
                    "Requires linguistic expertise and "
                    "additional validation time."
                ),

                "power": (
                    "Deaf language experts participate "
                    "in determining linguistic representation."
                ),

                "justice": (
                    "Specific concepts may be retained "
                    "through descriptive representation."
                ),

                "governance": (
                    "Validation depends on who participates "
                    "and how linguistic experts are selected."
                ),

                "unintended": (
                    "A small expert panel may overlook "
                    "legitimate regional variants."
                ),

                "data_risk": (
                    "Limited representation of linguistic diversity."
                ),

                "social_risk": (
                    "Some community variants may remain excluded."
                ),

                "impact_risk": (
                    "Selected variants may become dominant."
                )
            },

            {
                "label": "Model B — Omit unsupported concepts",
                "operation": "omit",

                "tradeoff": (
                    "Maintains processing continuity "
                    "without expanding the lexicon."
                ),

                "power": (
                    "The available lexicon determines "
                    "what can be communicated."
                ),

                "justice": (
                    "Unsupported accessibility rights "
                    "may disappear from the notice."
                ),

                "governance": (
                    "Vocabulary coverage becomes a "
                    "condition for accessing public information."
                ),

                "unintended": (
                    "Citizens may never learn that "
                    "an accessibility provision exists."
                ),

                "data_risk": (
                    "Incomplete vocabulary coverage."
                ),

                "social_risk": (
                    "Loss of information about accommodations."
                ),

                "impact_risk": (
                    "Lexical limitations may become "
                    "institutional barriers."
                )
            },

            {
                "label": "Model C — Substitute a frequent related concept",
                "operation": "substitute",

                "tradeoff": (
                    "Improves apparent vocabulary coverage "
                    "without additional lexical development."
                ),

                "power": (
                    "Statistical frequency determines "
                    "which concepts are represented."
                ),

                "justice": (
                    "Specific accessibility rights may "
                    "become generic assistance."
                ),

                "governance": (
                    "Dataset composition influences "
                    "institutional linguistic policy."
                ),

                "unintended": (
                    "A legally significant distinction "
                    "may disappear through substitution."
                ),

                "data_risk": (
                    "Incorrect semantic substitution."
                ),

                "social_risk": (
                    "Misrepresentation of specific needs."
                ),

                "impact_risk": (
                    "Linguistic homogenisation."
                )
            },

            {
                "label": "Model D — Hold for lexical review",
                "operation": "hold",

                "tradeoff": (
                    "Requires additional review before "
                    "the notice can be released."
                ),

                "power": (
                    "Lexical reviewers control when "
                    "processing can resume."
                ),

                "justice": (
                    "Unverified concepts are withheld, "
                    "but access may be delayed."
                ),

                "governance": (
                    "Review capacity determines whether "
                    "withholding becomes a persistent backlog."
                ),

                "unintended": (
                    "Institutions may underfund lexical review "
                    "and create long-term accessibility delays."
                ),

                "data_risk": (
                    "Unresolved vocabulary gaps."
                ),

                "social_risk": (
                    "Delayed access to information."
                ),

                "impact_risk": (
                    "Institutional dependency on limited expertise."
                )
            }
        ],

        "questions": [
            "Who determines which signs and concepts are legitimate?",
            "Does statistical frequency represent linguistic justice?",
            "Who should govern sign language datasets and lexical resources?"
        ]
    },


    # --------------------------------------------------------
    # STAGE 5: POSE SEQUENCE
    # --------------------------------------------------------

    {
        "title": "Pose sequence",
        "theme": "Power through technical standards",
        "minutes": 30,

        "problem": (
            "The engineering team must determine how much "
            "spatial and temporal information will be retained "
            "in the sign language pose representation. "
            "Different configurations require different "
            "computational and transmission resources."
        ),

        "options": [

            {
                "label": "Model A — Full landmark and frame representation",
                "operation": "keep",

                "tradeoff": (
                    "Requires greater bandwidth, storage "
                    "and computational resources."
                ),

                "power": (
                    "Engineering standards retain a wider "
                    "range of linguistic features."
                ),

                "justice": (
                    "Additional linguistic detail may "
                    "support comprehension."
                ),

                "governance": (
                    "The institution must manage computational "
                    "costs and motion-data privacy."
                ),

                "unintended": (
                    "Detailed motion representations may "
                    "introduce re-identification risks."
                ),

                "data_risk": (
                    "Sensitive movement and landmark information."
                ),

                "social_risk": (
                    "Privacy concerns associated with signers."
                ),

                "impact_risk": (
                    "Detailed representations may increase "
                    "infrastructure requirements."
                )
            },

            {
                "label": "Model B — Remove facial landmarks",
                "operation": "poseface",

                "tradeoff": (
                    "Reduces representation size and "
                    "computational requirements."
                ),

                "power": (
                    "Engineering decisions determine "
                    "whether facial information is retained."
                ),

                "justice": (
                    "Non-manual grammatical information "
                    "may become ambiguous."
                ),

                "governance": (
                    "Technical standards determine which "
                    "linguistic features survive processing."
                ),

                "unintended": (
                    "A prohibition, question or qualification "
                    "may become difficult to distinguish."
                ),

                "data_risk": (
                    "Loss of non-manual linguistic features."
                ),

                "social_risk": (
                    "Incorrect interpretation of signed information."
                ),

                "impact_risk": (
                    "Computational efficiency may become "
                    "more important than linguistic integrity."
                )
            },

            {
                "label": "Model C — Reduce temporal resolution",
                "operation": "posetime",

                "tradeoff": (
                    "Reduces the number of frames "
                    "required for transmission."
                ),

                "power": (
                    "Infrastructure requirements determine "
                    "the level of movement detail."
                ),

                "justice": (
                    "Movement and temporal distinctions "
                    "may become unclear."
                ),

                "governance": (
                    "Bandwidth standards influence "
                    "the quality of institutional communication."
                ),

                "unintended": (
                    "Important movement distinctions may "
                    "be lost despite successful transmission."
                ),

                "data_risk": (
                    "Temporal aliasing and movement information loss."
                ),

                "social_risk": (
                    "Reduced intelligibility."
                ),

                "impact_risk": (
                    "Infrastructure inequalities may produce "
                    "unequal communication quality."
                )
            }
        ],

        "questions": [
            "Who determines what constitutes sufficient linguistic detail?",
            "Who benefits from computational optimisation?",
            "Who bears the consequences when technical standards reduce comprehension?"
        ]
    },


    # --------------------------------------------------------
    # STAGE 6: VISUAL GENERATION AND DELIVERY
    # --------------------------------------------------------

    {
        "title": "Visual generation and delivery",
        "theme": "Institutional power and accountability",
        "minutes": 30,

        "problem": (
            "The institution must determine how the processed "
            "information will be represented and released "
            "to Deaf citizens. Your team must select "
            "a delivery strategy."
        ),

        "options": [

            {
                "label": "Model A — Photorealistic synthetic signer",
                "operation": "release",

                "tradeoff": (
                    "Supports scalable and automated "
                    "visual communication."
                ),

                "power": (
                    "The institution controls a realistic "
                    "synthetic representation of signing."
                ),

                "justice": (
                    "If released, previously altered information "
                    "may appear credible and authoritative."
                ),

                "governance": (
                    "Automatic release transfers oversight "
                    "to institutional deployment policies."
                ),

                "unintended": (
                    "Visual realism may conceal linguistic "
                    "errors and increase misplaced trust."
                ),

                "data_risk": (
                    "Synthetic rendering errors."
                ),

                "social_risk": (
                    "Automation bias and misplaced trust."
                ),

                "impact_risk": (
                    "Institutions may replace human services "
                    "without establishing equivalent accessibility."
                )
            },

            {
                "label": "Model B — Disclosed synthetic avatar",
                "operation": "release",

                "tradeoff": (
                    "Supports automation while identifying "
                    "the representation as synthetic."
                ),

                "power": (
                    "The institution controls the representation "
                    "but discloses its synthetic nature."
                ),

                "justice": (
                    "Disclosure provides transparency but "
                    "does not repair earlier information loss."
                ),

                "governance": (
                    "Transparency is provided without "
                    "necessarily validating linguistic meaning."
                ),

                "unintended": (
                    "Disclosure may be mistaken for "
                    "adequate quality assurance."
                ),

                "data_risk": (
                    "Uncorrected upstream errors."
                ),

                "social_risk": (
                    "Users may not understand the "
                    "limitations of synthetic communication."
                ),

                "impact_risk": (
                    "Transparency may substitute for accountability."
                )
            },

            {
                "label": "Model C — Qualified review before release",
                "operation": "hold",

                "tradeoff": (
                    "Introduces a human review requirement "
                    "before publication."
                ),

                "power": (
                    "Qualified reviewers control "
                    "whether the notice is released."
                ),

                "justice": (
                    "Review may prevent incorrect communication "
                    "but can delay access."
                ),

                "governance": (
                    "Publication depends on review capacity "
                    "and institutional accountability."
                ),

                "unintended": (
                    "Review bottlenecks may delay "
                    "time-sensitive information."
                ),

                "data_risk": (
                    "Errors remain unresolved until review."
                ),

                "social_risk": (
                    "Delayed access to public information."
                ),

                "impact_risk": (
                    "Insufficient review capacity may "
                    "create systematic service delays."
                )
            },

            {
                "label": "Model D — Accessible human alternative",
                "operation": "alternative",

                "tradeoff": (
                    "Requires funded human language services "
                    "as an alternative communication channel."
                ),

                "power": (
                    "Human language services become "
                    "the alternative communication authority."
                ),

                "justice": (
                    "Automated information is withheld, "
                    "while access depends on human availability."
                ),

                "governance": (
                    "The institution must resource "
                    "the alternative delivery mechanism."
                ),

                "unintended": (
                    "Unequal availability of qualified "
                    "interpreters may delay access."
                ),

                "data_risk": (
                    "The automated output remains unverified."
                ),

                "social_risk": (
                    "Unequal availability of human services."
                ),

                "impact_risk": (
                    "Accessibility may depend on "
                    "institutional resources and geography."
                )
            }
        ],

        "questions": [
            "Who controls how Deaf citizens receive information?",
            "Does visual realism influence perceived authority?",
            "Who is accountable when incorrect information is released?"
        ]
    }
]


# ============================================================
# 4. SCENARIO-SPECIFIC TEXT TRANSFORMATIONS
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


# ============================================================
# 5. HELPER FUNCTIONS
# ============================================================

def format_text(text_parts):
    """
    Combine the semantic components into one readable sentence.
    Empty components are excluded.
    """

    return " ".join(
        part.strip()
        for part in text_parts
        if part and part.strip()
    )


def compare_text(before, after):
    """
    Identify semantic components that have changed
    between processing stages.
    """

    changes = []

    component_names = [
        "Right or entitlement",
        "Temporal information",
        "Accessibility provision",
        "Protection or prohibition",
        "Contextual meaning"
    ]

    for index, (old, new) in enumerate(zip(before, after)):

        if old != new:

            changes.append({
                "component": component_names[index],
                "before": old if old else "[Information omitted]",
                "after": new if new else "[Information omitted]"
            })

    return changes


def count_retained_components(original, current):
    """
    Count components that remain identical to the original.

    This is a scripted comparison, not a validated
    semantic accuracy metric.
    """

    return sum(
        original_part == current_part
        for original_part, current_part
        in zip(original, current)
    )


# ============================================================
# 6. PROCESSING ENGINE
# ============================================================

def process_decision(
    incoming_text,
    operation,
    scenario,
    previous_delivery,
    stage_index
):
    """
    Apply a selected processing strategy to the incoming text.

    The output of this function becomes the input
    to the following processing stage.
    """

    output = incoming_text.copy()
    delivery = previous_delivery

    # --------------------------------------------------------
    # Preserve incoming information
    # --------------------------------------------------------

    if operation == "keep":

        pass

    # --------------------------------------------------------
    # Literal interpretation
    # --------------------------------------------------------

    elif operation == "literal":

        if output[4]:

            output[4] = LITERAL_INTERPRETATIONS.get(
                scenario,
                "[Institutional meaning interpreted literally.]"
            )

    # --------------------------------------------------------
    # Dominant-language routing
    # --------------------------------------------------------

    elif operation == "language":

        if output[1]:

            output[1] = (
                "[Temporal information misinterpreted "
                "during language routing.]"
            )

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

        # Do not restore information that was already omitted.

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

        delivery = "Held — review or clarification required"

    # --------------------------------------------------------
    # Automatic release
    # --------------------------------------------------------

    elif operation == "release":

        # An earlier hold cannot be silently overridden.

        if not previous_delivery.startswith("Held"):

            delivery = "Released automatically — simulation"

    # --------------------------------------------------------
    # Human alternative
    # --------------------------------------------------------

    elif operation == "alternative":

        delivery = (
            "Automated notice withheld — "
            "human alternative requested, not yet delivered"
        )

    return {
        "text": output,
        "delivery": delivery,
        "stage": stage_index,
        "operation": operation
    }


# ============================================================
# 7. CUMULATIVE PIPELINE
# ============================================================

def run_pipeline(scenario, decisions):
    """
    Execute every confirmed decision in sequence.

    Each stage receives the actual output of the
    preceding stage.

    The pipeline is recomputed whenever the application
    reruns, preventing stale intermediate variables.
    """

    original_text = CASES[scenario].copy()

    current_text = original_text.copy()

    delivery = "Processing"

    results = []

    for stage_index, decision_index in enumerate(decisions):

        stage = STAGES[stage_index]

        option = stage["options"][decision_index]

        incoming_text = current_text.copy()

        result = process_decision(
            incoming_text=incoming_text,
            operation=option["operation"],
            scenario=scenario,
            previous_delivery=delivery,
            stage_index=stage_index
        )

        current_text = result["text"].copy()

        delivery = result["delivery"]

        results.append({

            "stage": stage["title"],

            "theme": stage["theme"],

            "decision": option["label"],

            "input": incoming_text.copy(),

            "output": current_text.copy(),

            "delivery": delivery,

            "changes": compare_text(
                incoming_text,
                current_text
            ),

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
# 8. SESSION STATE MANAGEMENT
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
# 9. APPLICATION HEADER
# ============================================================

initialise_session()

st.title("Power, Justice, and the Governance of AI")

st.subheader(
    "An interactive end-to-end sign language processing laboratory"
)

st.caption(
    "South African Sign Language | "
    "Interdisciplinary AI workshop | "
    "Decision simulation"
)

st.divider()


# ============================================================
# 10. SIDEBAR AND WORKSHOP PROGRESS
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

    if st.button("Restart workshop"):

        restart_workshop()

        st.rerun()

    st.caption(
        "No participant data is collected or exported. "
        "Decisions are retained temporarily in session memory."
    )


# ============================================================
# 11. INTRODUCTION AND SCENARIO SELECTION
# ============================================================

if st.session_state["phase"] == "start":

    st.header("Your institutional mandate")

    st.write("""
    Your interdisciplinary team has been appointed to develop
    an artificial intelligence system that communicates
    institutional information in South African Sign Language.

    The system processes information through six stages.

    At each stage, your team must select a computational
    strategy or institutional decision.

    The resulting information will become the input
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
        "This is a fictional institutional notice "
        "created for workshop purposes."
    )

    st.divider()

    st.subheader("Your processing journey")

    columns = st.columns(3)

    for index, stage in enumerate(STAGES):

        with columns[index % 3]:

            with st.container(border=True):

                st.markdown(
                    f"**Stage {index + 1}**"
                )

                st.write(stage["title"])

                st.caption(stage["theme"])

    st.divider()

    st.write("""
    Each decision must be confirmed before its consequences
    are revealed. You may reconsider a decision or continue
    with its resulting information.
    """)

    st.caption(
        "The application uses controlled educational simulations "
        "and English meaning proxies. It does not generate "
        "authentic SASL translations or execute trained AI models."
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
# 12. RETRIEVE CUMULATIVE PIPELINE RESULTS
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
# 13. FINAL PITSTOP
# ============================================================

if st.session_state["phase"] == "final":

    st.header("Final pitstop")

    st.subheader(
        "The consequences of your decisions"
    )

    final_result = results[-1]

    final_text = final_result["output"]

    final_delivery = final_result["delivery"]

    # --------------------------------------------------------
    # Original and final information
    # --------------------------------------------------------

    left, right = st.columns(2)

    with left:

        st.markdown("**Original information**")

        st.info(
            format_text(original_text)
        )

    with right:

        st.markdown("**Final processed information**")

        st.info(
            format_text(final_text)
        )

    st.markdown("**Delivery**")

    st.write(final_delivery)

    st.caption(
        "The final information is an English meaning proxy, "
        "not a validated SASL translation."
    )

    st.divider()

    # --------------------------------------------------------
    # Simplified thematic summary
    # --------------------------------------------------------

    st.subheader(
        "Your decisions: Power, Justice and Governance"
    )

    for index, result in enumerate(results):

        with st.container(border=True):

            st.markdown(
                f"### {index + 1}. {result['stage']}"
            )

            st.markdown(
                f"**Decision:** {result['decision']}"
            )

            # Show only information that changed.

            if result["changes"]:

                for change in result["changes"]:

                    st.markdown(
                        f"**Information affected:** "
                        f"{change['component']}"
                    )

                    before_col, after_col = st.columns(2)

                    with before_col:

                        st.caption("Before")

                        st.write(change["before"])

                    with after_col:

                        st.caption("After")

                        st.write(change["after"])

            else:

                st.caption(
                    "No additional textual change "
                    "at this processing stage."
                )

            # Power, justice and governance implications.

            power_col, justice_col, governance_col = (
                st.columns(3)
            )

            with power_col:

                st.markdown("**Power**")

                st.write(result["power"])

            with justice_col:

                st.markdown("**Justice**")

                st.write(result["justice"])

            with governance_col:

                st.markdown("**Governance**")

                st.write(result["governance"])

            st.markdown("**Unintended consequence**")

            st.write(result["unintended"])

    # --------------------------------------------------------
    # Final discussion questions
    # --------------------------------------------------------

    st.divider()

    st.header("Final interdisciplinary discussion")

    power_col, justice_col, governance_col = st.columns(3)

    with power_col:

        st.markdown("### Power")

        st.write(
            "Which of your decisions redistributed power?"
        )

        st.write(
            "Who gained control over the information?"
        )

    with justice_col:

        st.markdown("### Justice")

        st.write(
            "Who benefited from your decisions?"
        )

        st.write(
            "Who experienced information loss, "
            "exclusion or delayed access?"
        )

    with governance_col:

        st.markdown("### Governance")

        st.write(
            "Who is accountable for the final outcome?"
        )

        st.write(
            "Who could challenge or reverse "
            "the decisions made?"
        )

    st.divider()

    st.subheader("Explore another decision pathway")

    replay_col, restart_col = st.columns(2)

    with replay_col:

        if st.button(
            "Replay the same scenario",
            type="primary"
        ):

            replay_scenario()

            st.rerun()

    with restart_col:

        if st.button("Choose another scenario"):

            restart_workshop()

            st.rerun()

    st.stop()


# ============================================================
# 14. CURRENT PROCESSING STAGE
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
# 15. RETRIEVE INCOMING INFORMATION
# ============================================================

if stage_index == 0:

    incoming_text = original_text.copy()

    incoming_delivery = "Processing"

else:

    incoming_text = (
        results[stage_index - 1]["output"].copy()
    )

    incoming_delivery = (
        results[stage_index - 1]["delivery"]
    )

st.subheader("Incoming information")

st.info(
    format_text(incoming_text)
)

if incoming_delivery.startswith("Held"):

    st.caption(
        "The notice is currently held. "
        "Subsequent processing is a diagnostic simulation "
        "and does not constitute delivery."
    )


# ============================================================
# 16. DECISION PHASE
# ============================================================

if st.session_state["phase"] == "choose":

    st.divider()

    st.subheader("The situation")

    st.write(stage["problem"])

    st.subheader("Make your decision")

    # Consequences are deliberately hidden at this stage.

    option_indices = list(
        range(len(stage["options"]))
    )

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
# 17. CONSEQUENCE REVEAL PHASE
# ============================================================

elif st.session_state["phase"] == "reveal":

    result = results[stage_index]

    st.divider()

    st.subheader("Your decision")

    st.write(result["decision"])

    # --------------------------------------------------------
    # Before and after comparison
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
    # Show exact information changes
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
            "No additional textual change "
            "resulted from this decision."
        )

    # --------------------------------------------------------
    # Cumulative information preservation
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
    # Power, justice and governance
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

            st.write(result["power"])

    with justice_col:

        with st.container(border=True):

            st.markdown("### Justice")

            st.write(result["justice"])

    with governance_col:

        with st.container(border=True):

            st.markdown("### Governance")

            st.write(result["governance"])

    # --------------------------------------------------------
    # Risks
    # --------------------------------------------------------

    with st.expander("Explore the associated risks"):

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

    st.write(result["unintended"])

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

        if st.button("Try another decision"):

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
