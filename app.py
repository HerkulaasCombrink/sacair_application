
import streamlit as st
import pandas as pd

# ============================================================
# 1. APPLICATION CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Power, Justice, and the Governance of AI",
    page_icon="⚖️",
    layout="wide"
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
        font-size: 2.3rem;
    }

    h2 {
        font-size: 1.7rem;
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
# 2. DECISION TEMPLATE
# ============================================================

def option(
    name,
    output,
    tradeoff,
    power,
    justice,
    governance,
    unintended
):

    return {
        "name": name,
        "output": output,
        "tradeoff": tradeoff,
        "power": power,
        "justice": justice,
        "governance": governance,
        "unintended": unintended
    }


# ============================================================
# 3. WORKSHOP CONTENT
# ============================================================

STAGES = [

    # ========================================================
    # STEP 1: SPOKEN LANGUAGE AUDIO
    # ========================================================

    {
        "title": "Spoken language audio",
        "technical_focus": "Accent, dialect and categorisation",
        "duration": 25,

        "scenario": """
        Your institution wants to develop an AI system that
        converts spoken communication into South African
        Sign Language.

        The system will encounter speakers from different
        provinces, linguistic communities and socioeconomic
        backgrounds.

        Speakers may use regional accents, local dialects,
        code-switching and informal expressions.

        Your team must decide how the incoming audio will
        be categorised before speech recognition.
        """,

        "options": [

            option(
                name="A — Use a single standard speech category",

                output=(
                    "Audio is processed using a single "
                    "standard speech category."
                ),

                tradeoff=(
                    "Simplifies model development and "
                    "reduces categorisation requirements."
                ),

                power=(
                    "The institution defines what "
                    "constitutes standard speech."
                ),

                justice=(
                    "Speakers whose accents differ from "
                    "the training data may experience "
                    "lower recognition accuracy."
                ),

                governance=(
                    "Model standards are determined "
                    "centrally by the institution."
                ),

                unintended=(
                    "Regional accents may be treated "
                    "as recognition errors rather than "
                    "legitimate linguistic variation."
                )
            ),

            option(
                name="B — Automatically classify regional accents",

                output=(
                    "Audio is assigned an inferred "
                    "regional accent category."
                ),

                tradeoff=(
                    "Supports specialised speech models "
                    "but introduces classification uncertainty."
                ),

                power=(
                    "The classifier determines how "
                    "speakers are linguistically categorised."
                ),

                justice=(
                    "Some accents may benefit from "
                    "specialised models while others "
                    "are incorrectly classified."
                ),

                governance=(
                    "The institution must define "
                    "categories and manage their use."
                ),

                unintended=(
                    "Accent categories could become "
                    "proxies for ethnicity, geography "
                    "or socioeconomic background."
                )
            ),

            option(
                name="C — Allow speakers to select their speech profile",

                output=(
                    "Audio is routed according to a "
                    "speaker-selected linguistic profile."
                ),

                tradeoff=(
                    "Increases user participation but "
                    "requires additional interaction."
                ),

                power=(
                    "Speakers gain some control over "
                    "their linguistic categorisation."
                ),

                justice=(
                    "Self-identification may improve "
                    "recognition of linguistic diversity."
                ),

                governance=(
                    "The institution still determines "
                    "which categories are available."
                ),

                unintended=(
                    "Speakers with mixed linguistic "
                    "backgrounds may not identify with "
                    "any available category."
                )
            ),

            option(
                name="D — Process audio without explicit accent categories",

                output=(
                    "Audio enters a general multilingual "
                    "speech-processing model without "
                    "explicit accent labels."
                ),

                tradeoff=(
                    "Avoids explicit categorisation but "
                    "requires diverse training data."
                ),

                power=(
                    "Training data and model architecture "
                    "implicitly determine linguistic representation."
                ),

                justice=(
                    "Speakers are not explicitly labelled, "
                    "but recognition disparities may remain."
                ),

                governance=(
                    "The institution must evaluate "
                    "performance across speech varieties."
                ),

                unintended=(
                    "The absence of explicit categories "
                    "may conceal systematic inequalities."
                )
            )
        ],

        "questions": [
            "Who has the authority to define an accent or dialect?",
            "Does treating everyone identically produce equitable outcomes?",
            "Could linguistic categorisation become a form of profiling?"
        ]
    },


    # ========================================================
    # STEP 2: SPEECH-TO-TEXT
    # ========================================================

    {
        "title": "Speech-to-text",
        "technical_focus": "Transcription, privacy and data ownership",
        "duration": 30,

        "scenario": """
        The audio must now be converted into written text.

        Conversations may contain names, identity numbers,
        addresses, financial information, medical information
        or other personally identifiable information.

        Your institution must select a transcription strategy
        and determine how the audio and resulting text will
        be managed.
        """,

        "options": [

            option(
                name="A — Cloud transcription with retained conversation history",

                output=(
                    "Audio is sent to a cloud transcription "
                    "provider. Audio and transcripts are "
                    "retained under the selected storage policy."
                ),

                tradeoff=(
                    "Provides scalable processing and "
                    "historical records for quality review."
                ),

                power=(
                    "The institution and service provider "
                    "gain control over conversation records."
                ),

                justice=(
                    "Users benefit from transcription but "
                    "may have limited control over their data."
                ),

                governance=(
                    "Retention, access, security and secondary "
                    "use require explicit governance."
                ),

                unintended=(
                    "Conversations may be accessed or reused "
                    "for purposes beyond their original intent."
                )
            ),

            option(
                name="B — Local transcription with full transcript retention",

                output=(
                    "Audio is processed locally. "
                    "The complete transcript is retained "
                    "within institutional infrastructure."
                ),

                tradeoff=(
                    "Reduces external dependency but "
                    "requires local computational resources."
                ),

                power=(
                    "The institution retains direct "
                    "control over conversation records."
                ),

                justice=(
                    "External exposure may decrease, "
                    "but institutional surveillance remains possible."
                ),

                governance=(
                    "Internal access, retention and deletion "
                    "policies become critical."
                ),

                unintended=(
                    "Locally stored conversations may "
                    "become an internal surveillance resource."
                )
            ),

            option(
                name="C — Transcription with identifiable information redaction",

                output=(
                    "The conversation is transcribed and "
                    "detected personal identifiers are "
                    "redacted before downstream processing."
                ),

                tradeoff=(
                    "Reduces identifiable information "
                    "but may remove meaningful context."
                ),

                power=(
                    "Redaction rules determine which "
                    "personal details survive processing."
                ),

                justice=(
                    "Privacy may improve, but information "
                    "necessary for a service may be removed."
                ),

                governance=(
                    "The institution must define "
                    "redaction rules and authorised exceptions."
                ),

                unintended=(
                    "Removing a name, address or reference "
                    "number may make a communication unusable."
                )
            ),

            option(
                name="D — Local transient transcription without persistent storage",

                output=(
                    "Audio and transcripts are processed "
                    "temporarily without persistent "
                    "conversation storage."
                ),

                tradeoff=(
                    "Reduces persistent data exposure "
                    "but limits retrospective review."
                ),

                power=(
                    "The institution has less capacity "
                    "to retain and reuse conversations."
                ),

                justice=(
                    "Privacy may improve, but users "
                    "may struggle to contest transcription errors."
                ),

                governance=(
                    "Alternative accountability mechanisms "
                    "are required without stored transcripts."
                ),

                unintended=(
                    "A disputed translation may be difficult "
                    "to reconstruct after the session."
                )
            )
        ],

        "questions": [
            "Who owns the spoken conversation and its transcript?",
            "Is data retention necessary for accountability?",
            "Can privacy protection unintentionally reduce access to services?"
        ]
    },


    # ========================================================
    # STEP 3: LANGUAGE IDENTIFICATION
    # ========================================================

    {
        "title": "Language identification",
        "technical_focus": "Local languages and linguistic representation",
        "duration": 25,

        "scenario": """
        The resulting transcript must be assigned to an
        appropriate language-processing pipeline.

        South African communication frequently includes
        multilingual expressions, regional vocabulary and
        code-switching.

        Your institution has unequal computational resources
        and training datasets for different languages.

        Your team must decide how language identification
        and routing will be implemented.
        """,

        "options": [

            option(
                name="A — Route all transcripts through English",

                output=(
                    "All source-language transcripts "
                    "are converted to English before "
                    "further processing."
                ),

                tradeoff=(
                    "Uses widely available language "
                    "models and development resources."
                ),

                power=(
                    "English becomes the intermediary "
                    "language of the system."
                ),

                justice=(
                    "Local expressions and culturally "
                    "specific meanings may be lost."
                ),

                governance=(
                    "Resource allocation reinforces "
                    "the dominance of English."
                ),

                unintended=(
                    "The system may increase dependency "
                    "on English even when communication "
                    "originates in other languages."
                )
            ),

            option(
                name="B — Use separate models for supported local languages",

                output=(
                    "Each transcript is routed to an "
                    "available language-specific model."
                ),

                tradeoff=(
                    "Supports language-specific processing "
                    "but requires multiple models."
                ),

                power=(
                    "Language-model availability determines "
                    "which communities receive support."
                ),

                justice=(
                    "Supported languages may benefit while "
                    "under-resourced languages remain disadvantaged."
                ),

                governance=(
                    "Institutional investment determines "
                    "language coverage and quality."
                ),

                unintended=(
                    "Existing digital inequalities may "
                    "be reproduced across local languages."
                )
            ),

            option(
                name="C — Use multilingual segment-level identification",

                output=(
                    "Different segments of the transcript "
                    "are assigned separate language labels."
                ),

                tradeoff=(
                    "Accommodates code-switching but "
                    "increases processing complexity."
                ),

                power=(
                    "The system recognises multilingual "
                    "communication without requiring "
                    "one dominant language."
                ),

                justice=(
                    "Mixed-language speakers may receive "
                    "more representative processing."
                ),

                governance=(
                    "Segment-level errors and language "
                    "boundaries require validation."
                ),

                unintended=(
                    "Borrowed words and shared vocabulary "
                    "may be incorrectly separated from "
                    "their intended context."
                )
            ),

            option(
                name="D — Require manual language selection",

                output=(
                    "The transcript is processed according "
                    "to a user-selected source language."
                ),

                tradeoff=(
                    "Avoids automatic language selection "
                    "but introduces user interaction."
                ),

                power=(
                    "Users gain control over the "
                    "selected language pathway."
                ),

                justice=(
                    "Users can select a preferred language, "
                    "subject to available options."
                ),

                governance=(
                    "The institution determines which "
                    "languages appear in the selection menu."
                ),

                unintended=(
                    "Multilingual conversations may be "
                    "forced into a single-language category."
                )
            )
        ],

        "questions": [
            "Who decides which languages deserve technological investment?",
            "Is equal language coverage sufficient if model quality differs?",
            "Should users adapt to technology or technology adapt to users?"
        ]
    },


    # ========================================================
    # STEP 4: NORMALISED TEXT
    # ========================================================

    {
        "title": "Normalised text",
        "technical_focus": "Cleaning, glossing and contextual transformation",
        "duration": 30,

        "scenario": """
        The transcript must now be prepared for sign language
        representation.

        Spoken language contains repetition, incomplete
        sentences, grammatical structures, contextual
        references and culturally specific expressions.

        Your team must decide how the text will be cleaned,
        simplified, glossed or enriched before lexical
        representation.
        """,

        "options": [

            option(
                name="A — Minimal cleaning and context preservation",

                output=(
                    "Formatting and obvious transcription "
                    "artefacts are cleaned while the "
                    "available source context is retained."
                ),

                tradeoff=(
                    "Preserves information but increases "
                    "downstream processing complexity."
                ),

                power=(
                    "The original speaker retains greater "
                    "influence over the communicated content."
                ),

                justice=(
                    "Conditions, qualifications and "
                    "contextual details are less likely "
                    "to be deliberately removed."
                ),

                governance=(
                    "The institution must distinguish "
                    "preservation from actual comprehensibility."
                ),

                unintended=(
                    "Spoken-language grammatical structures "
                    "may remain unsuitable for SASL representation."
                )
            ),

            option(
                name="B — Aggressive cleaning and text compression",

                output=(
                    "The transcript is shortened through "
                    "word removal, repetition removal "
                    "and sentence compression."
                ),

                tradeoff=(
                    "Reduces computational requirements "
                    "and representation length."
                ),

                power=(
                    "Preprocessing rules determine "
                    "which information is expendable."
                ),

                justice=(
                    "Qualifiers, negation and procedural "
                    "conditions may be lost."
                ),

                governance=(
                    "Efficiency objectives influence "
                    "the completeness of communication."
                ),

                unintended=(
                    "A statement such as 'You must not "
                    "sign the document' could lose its negation "
                    "and communicate the opposite instruction."
                )
            ),

            option(
                name="C — Rule-based gloss generation",

                output=(
                    "The transcript is converted into "
                    "an intermediate gloss representation "
                    "using predefined linguistic rules."
                ),

                tradeoff=(
                    "Produces a consistent intermediate "
                    "representation but depends on rule coverage."
                ),

                power=(
                    "Linguistic rule designers determine "
                    "how source meaning is represented."
                ),

                justice=(
                    "Represented grammatical structures "
                    "may benefit from consistency while "
                    "unrepresented structures are disadvantaged."
                ),

                governance=(
                    "Glossing rules require linguistic "
                    "validation and revision."
                ),

                unintended=(
                    "An intermediate gloss convention "
                    "may incorrectly become accepted "
                    "as the language itself."
                )
            ),

            option(
                name="D — Contextual rewriting using a language model",

                output=(
                    "A language model rewrites the "
                    "transcript to simplify or expand "
                    "its intended meaning."
                ),

                tradeoff=(
                    "May improve contextual clarity "
                    "but introduces generative uncertainty."
                ),

                power=(
                    "The language model gains influence "
                    "over the interpretation of meaning."
                ),

                justice=(
                    "Additional explanations may improve "
                    "accessibility but may also alter "
                    "the speaker's intended message."
                ),

                governance=(
                    "Generated context must be "
                    "distinguished from source information."
                ),

                unintended=(
                    "The system may introduce information "
                    "or obligations that the original "
                    "speaker never communicated."
                )
            )
        ],

        "questions": [
            "Who decides which parts of a conversation are unnecessary?",
            "When does simplification become manipulation?",
            "Who is accountable for information introduced by a language model?"
        ]
    },


    # ========================================================
    # STEP 5: SIGNWRITING
    # ========================================================

    {
        "title": "SignWriting",
        "technical_focus": "Lexical representation and linguistic authority",
        "duration": 30,

        "scenario": """
        The processed text must now be represented through
        sign language lexical and linguistic structures.

        SignWriting can represent visual features of signed
        languages, including hand configurations, movement,
        orientation and non-manual features.

        Your available lexical resources do not necessarily
        contain every required concept or regional variant.

        Your team must decide how the representation will
        be constructed.
        """,

        "options": [

            option(
                name="A — Use a centralised standard SignWriting lexicon",

                output=(
                    "Concepts are represented using "
                    "entries from a centralised lexicon."
                ),

                tradeoff=(
                    "Promotes consistency and simplifies "
                    "downstream processing."
                ),

                power=(
                    "Lexicon administrators determine "
                    "which representations are standard."
                ),

                justice=(
                    "Regional or community-specific "
                    "variants may be underrepresented."
                ),

                governance=(
                    "Lexicon ownership and amendment "
                    "procedures become important."
                ),

                unintended=(
                    "A computational standard may "
                    "become an unofficial linguistic authority."
                )
            ),

            option(
                name="B — Maintain multiple community-validated variants",

                output=(
                    "Multiple lexical variants are "
                    "maintained and selected according "
                    "to the communication context."
                ),

                tradeoff=(
                    "Supports variation but requires "
                    "additional resources and validation."
                ),

                power=(
                    "Deaf communities participate "
                    "in determining representation."
                ),

                justice=(
                    "More linguistic variants may "
                    "receive recognition."
                ),

                governance=(
                    "Participation, representation and "
                    "disagreement require governance mechanisms."
                ),

                unintended=(
                    "Communities with greater resources "
                    "may have more influence over the lexicon."
                )
            ),

            option(
                name="C — Use the nearest available lexical representation",

                output=(
                    "Unsupported concepts are replaced "
                    "with the closest available "
                    "lexical representation."
                ),

                tradeoff=(
                    "Maintains processing continuity "
                    "without expanding the lexicon."
                ),

                power=(
                    "Dataset coverage and similarity "
                    "algorithms determine representation."
                ),

                justice=(
                    "Specific concepts may be "
                    "represented inaccurately."
                ),

                governance=(
                    "Substitution policies determine "
                    "acceptable semantic deviation."
                ),

                unintended=(
                    "Distinct legal, medical or cultural "
                    "concepts may become indistinguishable."
                )
            ),

            option(
                name="D — Refer unsupported concepts for Deaf-led lexical review",

                output=(
                    "Unsupported concepts are flagged "
                    "for linguistic review before "
                    "their representation is finalised."
                ),

                tradeoff=(
                    "Supports linguistic validation "
                    "but introduces delays."
                ),

                power=(
                    "Deaf linguistic expertise gains "
                    "authority over unsupported concepts."
                ),

                justice=(
                    "Unverified representations may "
                    "be avoided, but access can be delayed."
                ),

                governance=(
                    "The institution must resource "
                    "and maintain the review process."
                ),

                unintended=(
                    "Underfunded lexical review may "
                    "create persistent accessibility backlogs."
                )
            )
        ],

        "questions": [
            "Who owns the lexical representation of SASL?",
            "Should computational consistency take precedence over variation?",
            "Who determines whether a lexical representation is legitimate?"
        ]
    },


    # ========================================================
    # STEP 6: POSE SEQUENCE
    # ========================================================

    {
        "title": "Pose sequence",
        "technical_focus": "Movement, expression and technical standards",
        "duration": 30,

        "scenario": """
        The lexical representation must now be converted
        into a sequence of body movements.

        The representation may include hand landmarks,
        body posture, facial expression, movement direction,
        spatial relationships and temporal information.

        Different configurations require different levels
        of computational power, storage and bandwidth.

        Your team must decide which features to retain.
        """,

        "options": [

            option(
                name="A — Full-body, hand and facial landmark representation",

                output=(
                    "Detailed body, hand and facial "
                    "landmarks are retained throughout "
                    "the pose sequence."
                ),

                tradeoff=(
                    "Preserves more visual information "
                    "but requires greater resources."
                ),

                power=(
                    "Technical standards recognise "
                    "multiple linguistic features."
                ),

                justice=(
                    "Manual and non-manual features "
                    "may receive better representation."
                ),

                governance=(
                    "Detailed motion data requires "
                    "privacy and security governance."
                ),

                unintended=(
                    "Motion patterns may contribute "
                    "to signer re-identification."
                )
            ),

            option(
                name="B — Hand-only pose representation",

                output=(
                    "The pose sequence retains hand "
                    "landmarks while excluding facial "
                    "and broader body information."
                ),

                tradeoff=(
                    "Reduces computational requirements "
                    "and representation complexity."
                ),

                power=(
                    "Engineering decisions determine "
                    "which linguistic features are retained."
                ),

                justice=(
                    "Non-manual grammatical information "
                    "may be lost."
                ),

                governance=(
                    "Technical optimisation influences "
                    "linguistic completeness."
                ),

                unintended=(
                    "A question, negation or grammatical "
                    "distinction may become ambiguous."
                )
            ),

            option(
                name="C — Compressed low-frame-rate pose sequence",

                output=(
                    "The pose sequence is compressed "
                    "by reducing its temporal resolution."
                ),

                tradeoff=(
                    "Reduces storage and transmission "
                    "requirements."
                ),

                power=(
                    "Infrastructure constraints determine "
                    "the amount of movement detail."
                ),

                justice=(
                    "Low-bandwidth users may gain access "
                    "at the expense of linguistic detail."
                ),

                governance=(
                    "The institution must determine "
                    "acceptable intelligibility thresholds."
                ),

                unintended=(
                    "Movement distinctions may disappear "
                    "even when the sequence renders successfully."
                )
            ),

            option(
                name="D — Generative pose completion and interpolation",

                output=(
                    "A generative model fills gaps "
                    "and creates intermediate movements "
                    "between available poses."
                ),

                tradeoff=(
                    "May produce smoother sequences "
                    "but introduces generated movements."
                ),

                power=(
                    "The generative model determines "
                    "how missing movements are reconstructed."
                ),

                justice=(
                    "Visual fluency may improve without "
                    "guaranteeing linguistic correctness."
                ),

                governance=(
                    "Generated movements require "
                    "linguistic and technical validation."
                ),

                unintended=(
                    "A visually convincing movement "
                    "may communicate an unintended sign."
                )
            )
        ],

        "questions": [
            "Who decides which body movements are linguistically important?",
            "Should computational efficiency influence linguistic representation?",
            "Can visually fluent movement conceal linguistic errors?"
        ]
    },


    # ========================================================
    # STEP 7: VISUAL DISPLAY
    # ========================================================

    {
        "title": "Visual display",
        "technical_focus": "Representation, authenticity and accessibility",
        "duration": 30,

        "scenario": """
        The pose sequence must now be presented to the
        intended audience.

        Your institution can use different forms of visual
        representation, each with different requirements
        relating to realism, accessibility, cost and
        accountability.

        Your team must select the final visual display.
        """,

        "options": [

            option(
                name="A — Skeletal landmark visualisation",

                output=(
                    "The pose sequence is displayed "
                    "using a skeletal representation."
                ),

                tradeoff=(
                    "Requires relatively few rendering "
                    "resources and exposes movement structure."
                ),

                power=(
                    "Technical representations determine "
                    "how signed communication is presented."
                ),

                justice=(
                    "The output may be accessible on "
                    "limited infrastructure but difficult "
                    "for some users to interpret."
                ),

                governance=(
                    "The institution must validate "
                    "whether skeletal output is comprehensible."
                ),

                unintended=(
                    "A technically accurate skeleton "
                    "may be mistaken for an accessible "
                    "communication product."
                )
            ),

            option(
                name="B — Stylised three-dimensional avatar",

                output=(
                    "The pose sequence is rendered "
                    "through a stylised 3D avatar."
                ),

                tradeoff=(
                    "Provides a consistent visual identity "
                    "with moderate rendering requirements."
                ),

                power=(
                    "Avatar designers determine "
                    "the visual representation of signing."
                ),

                justice=(
                    "Representation may improve readability "
                    "but may not reflect community preferences."
                ),

                governance=(
                    "Avatar design and linguistic "
                    "performance require validation."
                ),

                unintended=(
                    "A single avatar may reinforce "
                    "a narrow representation of Deaf identity."
                )
            ),

            option(
                name="C — Photorealistic synthetic human signer",

                output=(
                    "The pose sequence is rendered "
                    "through a photorealistic "
                    "synthetic human representation."
                ),

                tradeoff=(
                    "Provides realistic visual presentation "
                    "but requires greater computational resources."
                ),

                power=(
                    "The institution controls a "
                    "human-like representation of communication."
                ),

                justice=(
                    "Realism may increase engagement "
                    "without guaranteeing linguistic accuracy."
                ),

                governance=(
                    "Synthetic identity, disclosure, consent "
                    "and accountability require governance."
                ),

                unintended=(
                    "Visual realism may conceal upstream "
                    "errors and create misplaced trust."
                )
            ),

            option(
                name="D — Human-reviewed visual output with accessible fallback",

                output=(
                    "Generated visual output requires "
                    "human review before release, with "
                    "a human communication alternative "
                    "when required."
                ),

                tradeoff=(
                    "Adds validation and alternative "
                    "delivery options but increases costs."
                ),

                power=(
                    "Qualified reviewers and language "
                    "professionals share publication authority."
                ),

                justice=(
                    "Additional safeguards may improve "
                    "communication quality, subject "
                    "to reviewer availability."
                ),

                governance=(
                    "The institution must fund review, "
                    "fallback services and accountability."
                ),

                unintended=(
                    "Insufficient review capacity may "
                    "delay time-sensitive communication."
                )
            )
        ],

        "questions": [
            "Does visual realism increase the perceived authority of AI?",
            "Who determines whether the final representation is accessible?",
            "Who is accountable for errors in the final visual output?"
        ]
    }
]


# ============================================================
# 4. SESSION STATE MANAGEMENT
# ============================================================

def initialise_session():

    defaults = {
        "started": False,
        "current_stage": 0,
        "decisions": [],
        "phase": "choose",
        "attempt": 0
    }

    for key, value in defaults.items():

        if key not in st.session_state:

            st.session_state[key] = value


def restart_workshop():

    st.session_state["started"] = False

    st.session_state["current_stage"] = 0

    st.session_state["decisions"] = []

    st.session_state["phase"] = "choose"

    st.session_state["attempt"] += 1


def confirm_decision(choice):

    index = st.session_state["current_stage"]

    previous_decisions = (
        st.session_state["decisions"][:index]
    )

    st.session_state["decisions"] = (
        previous_decisions + [choice]
    )

    st.session_state["phase"] = "reveal"


def continue_workshop():

    if st.session_state["current_stage"] == len(STAGES) - 1:

        st.session_state["phase"] = "final"

    else:

        st.session_state["current_stage"] += 1

        st.session_state["phase"] = "choose"


def reconsider_decision():

    index = st.session_state["current_stage"]

    st.session_state["decisions"] = (
        st.session_state["decisions"][:index]
    )

    st.session_state["phase"] = "choose"

    st.session_state["attempt"] += 1


initialise_session()


# ============================================================
# 5. BUILD THE DECISION HISTORY
# ============================================================

def get_decision_history():

    history = []

    for index, choice in enumerate(
        st.session_state["decisions"]
    ):

        stage = STAGES[index]

        selected = stage["options"][choice]

        history.append({
            "stage": stage["title"],
            "decision": selected["name"],
            "output": selected["output"],
            "tradeoff": selected["tradeoff"],
            "power": selected["power"],
            "justice": selected["justice"],
            "governance": selected["governance"],
            "unintended": selected["unintended"]
        })

    return history


# ============================================================
# 6. APPLICATION HEADER
# ============================================================

st.title(
    "Power, Justice, and the Governance of AI"
)

st.subheader(
    "An interactive sign language processing workshop"
)

st.caption(
    "South African Sign Language | "
    "Human Language Technologies | "
    "Responsible Artificial Intelligence"
)

st.divider()


# ============================================================
# 7. SIDEBAR AND PROGRESS
# ============================================================

with st.sidebar:

    st.header("Processing pipeline")

    for index, stage in enumerate(STAGES):

        if index < len(st.session_state["decisions"]):

            symbol = "✓"

        elif (
            st.session_state["started"]
            and index == st.session_state["current_stage"]
        ):

            symbol = "→"

        else:

            symbol = "○"

        st.write(
            f"{symbol} {index + 1}. {stage['title']}"
        )

    if st.session_state["phase"] == "final":

        st.write("✓ Final summary")

    else:

        st.write("○ Final summary")

    st.divider()

    completed = len(
        st.session_state["decisions"]
    )

    st.progress(
        completed / len(STAGES)
    )

    st.caption(
        f"{completed} of {len(STAGES)} "
        "decisions completed"
    )

    st.divider()

    if st.button(
        "Restart workshop",
        key="restart_sidebar"
    ):

        restart_workshop()

        st.rerun()

    st.caption(
        "Educational simulation. "
        "No audio, personal information or "
        "conversation data is requested or recorded."
    )


# ============================================================
# 8. WORKSHOP INTRODUCTION
# ============================================================

if not st.session_state["started"]:

    st.header("Your mandate")

    st.write("""
    You are part of an interdisciplinary team appointed
    to design an artificial intelligence system that
    converts spoken communication into South African
    Sign Language.

    Your team includes expertise from computer science,
    data science, information technology, information
    systems, law, governance and the social sciences.

    You are responsible for making decisions throughout
    the entire processing pipeline, from the initial
    spoken-language audio to the final visual display.

    Your decisions will determine how the system
    processes, represents and communicates information.
    """)

    st.subheader("The processing journey")

    for index, stage in enumerate(STAGES):

        with st.container(border=True):

            left, right = st.columns([1, 5])

            with left:

                st.markdown(
                    f"### Step {index + 1}"
                )

            with right:

                st.markdown(
                    f"**{stage['title']}**"
                )

                st.write(
                    stage["technical_focus"]
                )

                st.caption(
                    f"Suggested duration: "
                    f"{stage['duration']} minutes"
                )

    st.subheader("Workshop instructions")

    st.write("""
    At each stage:

    1. Consider the situation presented.
    2. Discuss the available alternatives.
    3. Select one option using the radio buttons.
    4. Confirm your decision.
    5. Examine the consequences.
    6. Continue to the next processing stage.

    At the end of the workshop, your decisions will
    be consolidated into a single summary table.
    """)

    st.caption(
        "This application simulates design decisions. "
        "It does not record audio, execute speech recognition, "
        "generate SignWriting or produce actual SASL translations."
    )

    if st.button(
        "Begin workshop",
        type="primary"
    ):

        st.session_state["started"] = True

        st.rerun()

    st.stop()


# ============================================================
# 9. RETRIEVE CONFIRMED DECISIONS
# ============================================================

history = get_decision_history()


# ============================================================
# 10. FINAL SUMMARY — ONE TABLE
# ============================================================

if st.session_state["phase"] == "final":

    st.header("Final pitstop")

    st.write(
        "Your decisions and their implications for "
        "power, justice and the governance of AI."
    )

    if len(history) != len(STAGES):

        st.error(
            "The processing pipeline is incomplete."
        )

        st.stop()

    summary_rows = []

    for index, result in enumerate(history):

        summary_rows.append({

            "Processing stage": (
                f"{index + 1}. {result['stage']}"
            ),

            "Decision made": result["decision"],

            "Power": result["power"],

            "Justice": result["justice"],

            "Governance": result["governance"],

            "Unintended consequence": result["unintended"]
        })

    summary = pd.DataFrame(summary_rows)

    st.table(
        summary.set_index("Processing stage")
    )

    st.caption(
        "These are potential consequences associated "
        "with your selected design strategies, not "
        "empirically measured outcomes."
    )

    st.divider()

    st.subheader("Final discussion")

    st.markdown("""
    **Power:** Who ultimately controls the information?

    **Justice:** Who benefits, and who may be disadvantaged?

    **Governance:** Who is responsible and accountable
    for the resulting system?
    """)

    if st.button(
        "Restart and explore another pathway",
        type="primary"
    ):

        restart_workshop()

        st.rerun()

    st.stop()


# ============================================================
# 11. CURRENT PROCESSING STAGE
# ============================================================

stage_index = st.session_state["current_stage"]

stage = STAGES[stage_index]

st.header(
    f"Step {stage_index + 1} of {len(STAGES)}: "
    f"{stage['title']}"
)

st.caption(
    f"{stage['technical_focus']} | "
    f"Suggested duration: {stage['duration']} minutes"
)

st.progress(
    stage_index / len(STAGES)
)


# ============================================================
# 12. PREVIOUS PROCESSING DECISIONS
# ============================================================

if stage_index > 0:

    with st.expander(
        "Previous processing decisions",
        expanded=False
    ):

        for index, previous in enumerate(
            history[:stage_index]
        ):

            st.markdown(
                f"**{index + 1}. {previous['stage']}**"
            )

            st.write(
                previous["decision"]
            )

            st.caption(
                previous["output"]
            )

            st.divider()


# ============================================================
# 13. PRESENT THE SITUATION
# ============================================================

st.subheader("The situation")

st.write(stage["scenario"])

st.divider()


# ============================================================
# 14. DECISION PHASE
# ============================================================

if st.session_state["phase"] == "choose":

    st.subheader("Make your decision")

    option_indices = list(
        range(len(stage["options"]))
    )

    # The consequences are not displayed before
    # participants confirm their decision.

    with st.form(
        key=(
            f"decision_{stage_index}_"
            f"{st.session_state['attempt']}"
        )
    ):

        choice = st.radio(

            "Select one strategy:",

            options=option_indices,

            format_func=lambda index: (
                stage["options"][index]["name"]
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
                "Please select one strategy."
            )

        else:

            confirm_decision(choice)

            st.rerun()


# ============================================================
# 15. CONSEQUENCE REVEAL
# ============================================================

elif st.session_state["phase"] == "reveal":

    selected = history[stage_index]

    st.subheader("Your decision")

    st.info(
        selected["decision"]
    )

    # --------------------------------------------------------
    # Technical output
    # --------------------------------------------------------

    st.subheader("Technical outcome")

    st.write(
        selected["output"]
    )

    # --------------------------------------------------------
    # Trade-off
    # --------------------------------------------------------

    st.subheader("Trade-off")

    st.write(
        selected["tradeoff"]
    )

    st.divider()

    # --------------------------------------------------------
    # Power, Justice and Governance
    # --------------------------------------------------------

    st.subheader(
        "Power, Justice, and Governance"
    )

    power_col, justice_col, governance_col = (
        st.columns(3)
    )

    with power_col:

        with st.container(border=True):

            st.markdown("### Power")

            st.write(
                selected["power"]
            )

    with justice_col:

        with st.container(border=True):

            st.markdown("### Justice")

            st.write(
                selected["justice"]
            )

    with governance_col:

        with st.container(border=True):

            st.markdown("### Governance")

            st.write(
                selected["governance"]
            )

    # --------------------------------------------------------
    # Unintended consequence
    # --------------------------------------------------------

    st.subheader("Unintended consequence")

    st.write(
        selected["unintended"]
    )

    st.divider()

    # --------------------------------------------------------
    # Discussion questions
    # --------------------------------------------------------

    st.subheader("Questions for discussion")

    for index, question in enumerate(
        stage["questions"]
    ):

        st.markdown(
            f"**{index + 1}.** {question}"
        )

    st.divider()

    # --------------------------------------------------------
    # Navigation
    # --------------------------------------------------------

    left, right = st.columns(2)

    with left:

        if st.button(
            "Reconsider decision"
        ):

            reconsider_decision()

            st.rerun()

    with right:

        if stage_index == len(STAGES) - 1:

            next_label = "View final summary"

        else:

            next_label = "Continue to next stage"

        if st.button(
            next_label,
            type="primary"
        ):

            continue_workshop()

            st.rerun()


# ============================================================
# END OF APPLICATION
# ============================================================
