"""
AgriCare - AI-Powered Crop Disease Detection & Farmer Assistance System
Run with: streamlit run app/app.py
"""

import os
import sys
import json
import re
import base64

import numpy as np
import streamlit as st
from PIL import Image
from dotenv import load_dotenv

# Make sure we can import treatment_data.py from the model/ folder
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "model"))
from treatment_data import get_treatment  # noqa: E402

load_dotenv()

# ---------------------------------------------------------------------------
# Config / Paths
# ---------------------------------------------------------------------------
WEIGHTS_PATH = os.path.join(os.path.dirname(__file__), "..", "model", "crop_disease_model.weights.h5")
CLASS_NAMES_PATH = os.path.join(os.path.dirname(__file__), "..", "model", "class_names.json")
IMG_SIZE = (224, 224)

GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# The yellow "AI is not very sure about this result" box is switched OFF.
# Set this to True if you ever want it back.
SHOW_LOW_CONFIDENCE_WARNING = False
LOW_CONFIDENCE_THRESHOLD = 60   # percent: warn if confidence is below this

# Warn when the photo does not look like the crop the farmer selected
# (e.g. a potato photo with "Wheat" selected). Keep this True.
SHOW_CROP_MISMATCH_WARNING = True
CROP_MISMATCH_THRESHOLD = 5     # percent: if the model puts less than this much
                                # probability on the selected crop, it is a mismatch

BG_IMAGE_PATH = os.path.join(os.path.dirname(__file__), "assets", "farmer_bg.jpg")

st.set_page_config(page_title="AgriCare", page_icon="🌾", layout="centered")


@st.cache_data
def get_background_css() -> str:
    try:
        with open(BG_IMAGE_PATH, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
    except FileNotFoundError:
        return ""

    return f"""
    <style>
    .stApp {{
        background-image:
            linear-gradient(180deg, rgba(10, 12, 18, 0.50) 0%, rgba(10, 12, 18, 0.80) 100%),
            url("data:image/jpeg;base64,{b64}");
        background-size: cover;
        background-position: center 35%;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    [data-testid="stHeader"] {{ background: transparent; }}
    [data-testid="stBottom"] > div {{ background: transparent; }}
    .block-container {{
        background: rgba(14, 17, 23, 0.72);
        backdrop-filter: blur(6px);
        -webkit-backdrop-filter: blur(6px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 18px;
        padding: 2rem 2rem 4rem 2rem !important;
        margin-top: 1.5rem;
        margin-bottom: 2rem;
    }}
    </style>
    """


st.markdown(get_background_css(), unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Translations
# ---------------------------------------------------------------------------
TEXT = {
    "hi": {
        "caption": "AI की मदद से फसल की बीमारी की पहचान और किसानों के लिए सहायता",
        "language": "भाषा / Language",
        "crop_label": "यह कौन सी फ़सल है? (बताने से पहचान ज़्यादा सटीक होती है)",
        "auto_detect": "AI खुद पहचान ले",
        "upload": "प्रभावित पत्ती की फोटो अपलोड करें",
        "uploaded_caption": "अपलोड की गई पत्ती की फोटो",
        "diagnose_btn": "🔍 जाँच करें",
        "analyzing": "पत्ती की जाँच हो रही है...",
        "preparing": "विस्तार से जानकारी तैयार हो रही है...",
        "diagnosis": "निदान",
        "confidence": "AI का भरोसा",
        "low_conf": (
            "⚠️ AI को इस नतीजे पर कम भरोसा है। कृपया साफ़ रोशनी में पत्ती की "
            "दूसरी फोटो लेकर दोबारा जाँचें, या किसी कृषि विशेषज्ञ को दिखाएँ।"
        ),
        "crop_mismatch": (
            "⚠️ यह फोटो {selected} की नहीं लगती — AI को यह {detected} जैसी लगती है। "
            "नीचे का नतीजा भरोसेमंद नहीं है। कृपया जाँचें कि फ़सल सही चुनी है या नहीं, "
            "या 'AI खुद पहचान ले' चुनकर दोबारा कोशिश करें।"
        ),
        "another_crop": "किसी दूसरी फ़सल",
        "status": "स्थिति",
        "about": "यह क्या है?",
        "symptoms": "पत्ती/पौधे में क्या दिखता है",
        "cause": "संभावित कारण",
        "action": "सुझाया गया इलाज",
        "steps": "क्या करें (कदम-दर-कदम)",
        "prevention": "आगे बचाव के उपाय",
        "expert": "विशेषज्ञ की सलाह",
        "fallback_note": "विस्तृत जानकारी अभी नहीं बन पाई (इंटरनेट या API की दिक्कत हो सकती है), इसलिए बुनियादी जानकारी दिखाई जा रही है।",
        "disclaimer": (
            "⚠️ यह AI का अनुमान है, पक्की जाँच नहीं। दवा की मात्रा और छिड़काव का "
            "तरीका पास के कृषि विशेषज्ञ या कृषि विज्ञान केंद्र से पूछकर ही तय करें।"
        ),
        "chat_title": "💬 AgriCare सहायक से पूछें",
        "chat_caption": "हिंदी, अंग्रेज़ी या हिंग्लिश में सवाल पूछ सकते हैं",
        "chat_placeholder": "जैसे: दवा कब और कैसे छिड़कनी चाहिए?",
        "thinking": "सोच रहा हूँ...",
        "start_info": "पत्ती की फोटो अपलोड करें और 'जाँच करें' बटन दबाएँ।",
        "no_key": "⚠️ Groq API key सेट नहीं है। सहायक चालू करने के लिए .env फ़ाइल में GROQ_API_KEY जोड़ें।",
        "chat_error": "⚠️ सहायक अभी उपलब्ध नहीं है। थोड़ी देर बाद फिर कोशिश करें।",
        "chat_empty": "⚠️ सहायक से कोई जवाब नहीं मिला। कृपया सवाल दोबारा पूछें।",
    },
    "en": {
        "caption": "AI-Powered Crop Disease Detection & Farmer Assistance System",
        "language": "भाषा / Language",
        "crop_label": "Which crop is this? (selecting it improves accuracy a lot)",
        "auto_detect": "Let AI detect automatically",
        "upload": "Upload a photo of the affected leaf",
        "uploaded_caption": "Uploaded leaf image",
        "diagnose_btn": "🔍 Diagnose",
        "analyzing": "Analyzing leaf...",
        "preparing": "Preparing detailed information...",
        "diagnosis": "Diagnosis",
        "confidence": "AI confidence",
        "low_conf": (
            "⚠️ The AI is not very sure about this result. Please take another "
            "photo in clear light and try again, or show the leaf to an agricultural expert."
        ),
        "crop_mismatch": (
            "⚠️ This photo does not look like {selected} — the AI thinks it looks more like "
            "{detected}. The result below is not reliable. Please check that the right crop "
            "is selected, or choose 'Let AI detect automatically' and try again."
        ),
        "another_crop": "another crop",
        "status": "Status",
        "about": "What is this?",
        "symptoms": "What you can see on the leaf/plant",
        "cause": "Likely cause",
        "action": "Recommended action",
        "steps": "What to do (step by step)",
        "prevention": "How to prevent it next time",
        "expert": "Expert advice",
        "fallback_note": "Detailed information is not available right now, so basic information is shown.",
        "disclaimer": (
            "⚠️ This is an AI-generated estimate for guidance only. "
            "Please confirm treatment and dosage with a local agricultural expert."
        ),
        "chat_title": "💬 Ask AgriCare Assistant",
        "chat_caption": "Ask follow-up questions in English, Hindi, or Hinglish",
        "chat_placeholder": "e.g. When and how should I spray the medicine?",
        "thinking": "Thinking...",
        "start_info": "Upload a leaf image and click Diagnose to get started.",
        "no_key": "⚠️ Groq API key not configured. Add GROQ_API_KEY to your .env file to enable the assistant.",
        "chat_error": "⚠️ The assistant is not available right now. Please try again in a while.",
        "chat_empty": "⚠️ No answer received from the assistant. Please ask your question again.",
    },
}


# ---------------------------------------------------------------------------
# Crop selection - lets the farmer tell the model which crop this is, so the
# model only has to choose between THAT crop's diseases instead of all 45
# classes across every crop. This is what fixes "wrong crop" predictions
# (e.g. the model guessing a wheat disease on a rice leaf).
# ---------------------------------------------------------------------------
CROP_KEYWORDS = {
    "Rice": ["rice"],
    "Wheat": ["wheat"],
    "Maize / Corn": ["maize"],
    "Potato": ["potato"],
    "Tomato": ["tomato"],
    "Cotton": ["cotton"],
    "Sugarcane": ["sugarcane"],
    "Soybean": ["soyabean"],
    "Groundnut": ["groundnut"],
    "Chilli": ["chil"],
    "Papaya": ["papaya"],
    "Cassava": ["cassava"],
    "Grape": ["grape"],
    "Citrus": ["citrus"],
    "Cashew": ["cashew"],
}

CROP_LABELS_HI = {
    "Rice": "चावल (Rice)",
    "Wheat": "गेहूँ (Wheat)",
    "Maize / Corn": "मक्का (Maize)",
    "Potato": "आलू (Potato)",
    "Tomato": "टमाटर (Tomato)",
    "Cotton": "कपास (Cotton)",
    "Sugarcane": "गन्ना (Sugarcane)",
    "Soybean": "सोयाबीन (Soybean)",
    "Groundnut": "मूंगफली (Groundnut)",
    "Chilli": "मिर्च (Chilli)",
    "Papaya": "पपीता (Papaya)",
    "Cassava": "कसावा (Cassava)",
    "Grape": "अंगूर (Grape)",
    "Citrus": "खट्टे फल - नींबू/संतरा (Citrus)",
    "Cashew": "काजू (Cashew)",
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def prettify_label(raw_name: str) -> str:
    name = raw_name.replace("___", " - ").replace("_", " ")
    name = re.sub(r"\s+", " ", name).strip()
    if name.lower().startswith("healthy "):
        crop = name.split(" ", 1)[1]
        return f"{crop.title()} (Healthy)"
    return name.title()


def status_kind(status: str) -> str:
    if "Healthy" in status:
        return "healthy"
    if "deficiency" in status.lower() or "pest" in status.lower():
        return "warning"
    return "disease"


@st.cache_resource
def load_model_and_classes():
    import tensorflow as tf
    from tensorflow.keras import layers

    with open(CLASS_NAMES_PATH, "r") as f:
        class_names = json.load(f)
    num_classes = len(class_names)

    data_augmentation = tf.keras.Sequential([
        layers.RandomFlip("horizontal"),
        layers.RandomRotation(0.1),
        layers.RandomZoom(0.1),
    ])
    preprocess_input = tf.keras.applications.mobilenet_v2.preprocess_input

    base_model = tf.keras.applications.MobileNetV2(
        input_shape=IMG_SIZE + (3,),
        include_top=False,
        weights=None,
    )

    inputs = tf.keras.Input(shape=IMG_SIZE + (3,))
    x = data_augmentation(inputs)
    x = preprocess_input(x)
    x = base_model(x, training=False)
    x = layers.GlobalAveragePooling2D()(x)
    x = layers.Dropout(0.2)(x)
    outputs = layers.Dense(num_classes, activation="softmax")(x)
    model = tf.keras.Model(inputs, outputs)

    model.load_weights(WEIGHTS_PATH)

    return model, class_names


def crop_of_class(class_name: str):
    """Which crop does a class name belong to? e.g. 'Potato Healthy' -> 'Potato'."""
    lower = class_name.lower()
    for crop, keywords in CROP_KEYWORDS.items():
        if any(kw in lower for kw in keywords):
            return crop
    return None


def predict_disease(image: Image.Image, model, class_names, selected_crop: str = None):
    """Returns (class_name, confidence_percent, crop_match_percent, model_top_class).

    model_top_class is what the model itself thinks the photo is, ignoring the
    crop the farmer selected. It is used to tell the farmer when the photo does
    not look like the selected crop.

    - confidence_percent: how sure the model is, among the classes that were
      allowed. When a crop is selected, the probabilities of that crop's
      classes are re-scaled to add up to 100% (this fixes the old "0.0%"
      problem, which happened because the raw probabilities of the selected
      crop's classes were tiny and were never re-scaled).
    - crop_match_percent: how much of the model's raw probability fell on the
      selected crop's classes. A very low value means the model thinks the
      photo is probably a DIFFERENT crop than the one the farmer selected.
      100 when no crop is selected.
    """
    img = image.convert("RGB").resize(IMG_SIZE)
    arr = np.array(img)
    arr = np.expand_dims(arr, axis=0)
    preds = model.predict(arr, verbose=0)[0]
    top_idx = int(np.argmax(preds))
    top_class = class_names[top_idx]

    if selected_crop and selected_crop in CROP_KEYWORDS:
        keywords = CROP_KEYWORDS[selected_crop]
        allowed_idx = [
            i for i, name in enumerate(class_names)
            if any(kw in name.lower() for kw in keywords)
        ]
        if allowed_idx:
            sub = preds[allowed_idx]
            total = float(sub.sum())
            crop_match = total * 100
            if total > 1e-9:
                probs = sub / total
            else:  # model gives (almost) no weight to this crop at all
                probs = np.full(len(allowed_idx), 1.0 / len(allowed_idx))
            local_best = int(np.argmax(probs))
            return (
                class_names[allowed_idx[local_best]],
                float(probs[local_best]) * 100,
                crop_match,
                top_class,
            )

    confidence = float(preds[top_idx]) * 100
    return top_class, confidence, 100.0, top_class


def get_groq_client():
    from groq import Groq

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        try:
            api_key = st.secrets.get("GROQ_API_KEY")
        except Exception:
            api_key = None
    if not api_key:
        return None
    return Groq(api_key=api_key)


def get_groq_response(user_message: str, disease_context: str, history: list, lang: str):
    t = TEXT[lang]
    client = get_groq_client()
    if client is None:
        return t["no_key"]

    if lang == "hi":
        lang_rule = (
            "Reply in simple Hindi written in Devanagari script, using everyday "
            "words a farmer understands. If the farmer clearly writes in English, "
            "reply in English instead."
        )
    else:
        lang_rule = (
            "Reply in simple English. If the farmer writes in Hindi or Hinglish, "
            "reply in the same style."
        )

    system_prompt = (
        "You are AgriCare's farmer assistant. You help Indian farmers understand "
        "crop diseases and treatments in simple, practical language. "
        f"{lang_rule} "
        "Keep answers short, practical, and easy to understand - avoid jargon. "
        "Do not give exact pesticide doses; tell the farmer to confirm dose and "
        "timing with a local agricultural expert or Krishi Vigyan Kendra. "
        "Never invent phone numbers, website links, subsidy percentages or "
        "scheme rules. Mention a government scheme by name only if you are sure "
        "it exists, and tell the farmer to verify details at the nearest "
        "Krishi Vigyan Kendra or District Agriculture Office. "
        f"\n\nContext: The farmer's crop was just diagnosed with: {disease_context}"
    )

    messages = [{"role": "system", "content": system_prompt}]
    for role, content in history:
        messages.append({"role": role, "content": content})
    messages.append({"role": "user", "content": user_message})

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.5,
            max_completion_tokens=1500,
            reasoning_effort="low",
        )
    except Exception as e:  # noqa: BLE001
        return f"{t['chat_error']}\n\n(Error: {e})"

    content = response.choices[0].message.content
    if not content or not content.strip():
        return t["chat_empty"]
    return content


def _parse_json_loose(text: str):
    if not text:
        return None
    text = text.strip()
    text = re.sub(r"^```(?:json)?|```$", "", text, flags=re.MULTILINE).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", text, flags=re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                return None
    return None


def generate_explanation(label: str, info: dict, confidence: float, lang: str):
    client = get_groq_client()
    if client is None:
        return None

    if lang == "hi":
        lang_rule = (
            "Write ALL values in very simple Hindi using Devanagari script, the way "
            "you would explain to a farmer with little schooling. Avoid difficult "
            "or bookish words. For the crop and disease name, write the Hindi name "
            "followed by the English name once in brackets. Chemical or medicine "
            "names (like Mancozeb) may stay in English, with the Hindi spelling in "
            "brackets once."
        )
    else:
        lang_rule = (
            "Write ALL values in very simple English with short sentences, the way "
            "you would explain to a farmer with little schooling. Avoid jargon. "
            "Use English only - do not include any Hindi words or Devanagari "
            "script anywhere, including the title."
        )

    system_prompt = (
        "You are an experienced agriculture expert helping Indian farmers. "
        f"{lang_rule}\n\n"
        "Return ONLY a valid JSON object (no markdown, no extra text) with exactly "
        "these keys:\n"
        '  "title": crop and disease name, short,\n'
        '  "summary": 2-3 short sentences on what this problem is and how serious it is,\n'
        '  "symptoms": list of 3-4 short points on what the farmer can see on the '
        "leaf/plant (if the plant is healthy, list signs of a healthy plant),\n"
        '  "cause": 1-2 short sentences on why it happens,\n'
        '  "treatment_steps": list of 4-5 short, practical steps WITHOUT any '
        "numbering or bullet characters at the start "
        "(if healthy, give care tips instead),\n"
        '  "prevention": list of 3-4 short points to avoid it in future,\n'
        '  "expert_note": 1-2 sentences telling the farmer to confirm medicine, '
        "dose and timing with a local agricultural expert or Krishi Vigyan Kendra.\n\n"
        "Rules: base your answer on the diagnosis and treatment info given by the "
        "user message and do not contradict it. Do NOT give exact doses, "
        "quantities or mixing ratios of any chemical."
    )

    hindi_line = (
        f"Hindi name (use this in the title): {info.get('name_hi', label)}\n"
        if lang == "hi" else ""
    )
    user_prompt = (
        f"Diagnosis: {label}\n"
        f"{hindi_line}"
        f"AI confidence: {confidence:.1f}%\n"
        f"Status: {info.get('status', '')}\n"
        f"Likely cause: {info.get('cause', '')}\n"
        f"Recommended action: {info.get('treatment', '')}"
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    kwargs = dict(
        model=GROQ_MODEL,
        messages=messages,
        temperature=0.3,
        max_completion_tokens=3000,
        reasoning_effort="low",
    )

    content = None
    try:
        response = client.chat.completions.create(
            response_format={"type": "json_object"}, **kwargs
        )
        content = response.choices[0].message.content
    except Exception:  # noqa: BLE001
        try:
            response = client.chat.completions.create(**kwargs)
            content = response.choices[0].message.content
        except Exception:  # noqa: BLE001
            return None

    data = _parse_json_loose(content)
    if not isinstance(data, dict) or not data.get("summary"):
        return None
    return data


def render_list(items):
    if isinstance(items, str):
        items = [items]
    for item in items or []:
        st.markdown(f"- {item}")


def strip_leading_number(text: str) -> str:
    """Remove a leading '1.', '2)', '३.' etc. so the app's own numbering is not
    shown twice (the AI sometimes adds numbers itself)."""
    return re.sub(r"^\s*(?:\d+|[०-९]+)\s*[\.\)\-:]\s*", "", str(text))


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
if "lang" not in st.session_state:
    st.session_state.lang = "hi"
if "diagnosis" not in st.session_state:
    st.session_state.diagnosis = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "explanations" not in st.session_state:
    st.session_state.explanations = {}

st.title("🌾 AgriCare")

st.radio(
    "भाषा / Language",
    options=["hi", "en"],
    format_func=lambda code: "हिंदी" if code == "hi" else "English",
    horizontal=True,
    key="lang",
)
lang = st.session_state.lang
t = TEXT[lang]

st.caption(t["caption"])
st.divider()

# Crop selector - optional, but narrows the model's choices to just that
# crop's diseases, which is what fixes "wrong crop" predictions.
crop_keys = sorted(CROP_KEYWORDS.keys())
crop_options = ["auto"] + crop_keys


def _format_crop(key: str) -> str:
    if key == "auto":
        return t["auto_detect"]
    if lang == "hi":
        return CROP_LABELS_HI.get(key, key)
    return key


selected_crop_choice = st.selectbox(
    t["crop_label"],
    crop_options,
    format_func=_format_crop,
)
selected_crop = None if selected_crop_choice == "auto" else selected_crop_choice

uploaded_file = st.file_uploader(
    t["upload"],
    type=["jpg", "jpeg", "png"],
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption=t["uploaded_caption"], width="stretch")

    if st.button(t["diagnose_btn"], type="primary"):
        with st.spinner(t["analyzing"]):
            model, class_names = load_model_and_classes()
            raw_label, confidence, crop_match, top_class = predict_disease(
                image, model, class_names, selected_crop
            )
            info = get_treatment(raw_label)
            st.session_state.diagnosis = {
                "raw_label": raw_label,
                "label": prettify_label(raw_label),
                "confidence": confidence,
                "crop_match": crop_match,
                "selected_crop": selected_crop,
                "top_class": top_class,
                "info": info,
            }
            st.session_state.chat_history = []

# ---------------------------------------------------------------------------
# Show diagnosis result
# ---------------------------------------------------------------------------
if st.session_state.diagnosis:
    d = st.session_state.diagnosis

    cache_key = f"{d['raw_label']}|{lang}"
    if cache_key not in st.session_state.explanations:
        with st.spinner(t["preparing"]):
            st.session_state.explanations[cache_key] = generate_explanation(
                d["label"], d["info"], d["confidence"], lang
            )
    ex = st.session_state.explanations[cache_key]

    st.divider()
    info = d["info"]
    default_title = info.get("name_hi", d["label"]) if lang == "hi" else d["label"]
    title = (ex or {}).get("title") or default_title
    st.subheader(f"{t['diagnosis']}: {title}")

    # Did the farmer select a crop that the photo does not look like?
    crop_mismatch = bool(
        SHOW_CROP_MISMATCH_WARNING
        and d.get("selected_crop")
        and d.get("crop_match", 100) < CROP_MISMATCH_THRESHOLD
    )

    if crop_mismatch:
        # The percentage would be misleading here (it is only "among the
        # selected crop's diseases"), so show a clear warning instead.
        def _crop_name(crop):
            return CROP_LABELS_HI.get(crop, crop) if lang == "hi" else crop

        detected_crop = crop_of_class(d.get("top_class", ""))
        st.warning(
            t["crop_mismatch"].format(
                selected=_crop_name(d["selected_crop"]),
                detected=_crop_name(detected_crop) if detected_crop else t["another_crop"],
            )
        )
    else:
        st.progress(min(d["confidence"] / 100, 1.0))
        st.caption(f"{t['confidence']}: {d['confidence']:.1f}%")

        if SHOW_LOW_CONFIDENCE_WARNING and d["confidence"] < LOW_CONFIDENCE_THRESHOLD:
            st.warning(t["low_conf"])

    status_text = info.get("status_hi", info["status"]) if lang == "hi" else info["status"]
    kind = status_kind(info["status"])
    if kind == "healthy":
        st.success(f"{t['status']}: {status_text}")
    elif kind == "warning":
        st.warning(f"{t['status']}: {status_text}")
    else:
        st.error(f"{t['status']}: {status_text}")

    if ex:
        st.markdown(f"**{t['about']}**")
        st.write(ex.get("summary", ""))

        if ex.get("symptoms"):
            st.markdown(f"**{t['symptoms']}**")
            render_list(ex["symptoms"])

        if ex.get("cause"):
            st.markdown(f"**{t['cause']}**")
            st.write(ex["cause"])

        if ex.get("treatment_steps"):
            st.markdown(f"**{t['steps']}**")
            for i, step in enumerate(ex["treatment_steps"], start=1):
                st.markdown(f"{i}. {strip_leading_number(step)}")

        if ex.get("prevention"):
            st.markdown(f"**{t['prevention']}**")
            render_list(ex["prevention"])

        if ex.get("expert_note"):
            st.info(f"**{t['expert']}:** {ex['expert_note']}")
    else:
        st.caption(t["fallback_note"])
        cause_text = info.get("cause_hi", info["cause"]) if lang == "hi" else info["cause"]
        action_text = info.get("treatment_hi", info["treatment"]) if lang == "hi" else info["treatment"]
        st.markdown(f"**{t['cause']}:** {cause_text}")
        st.markdown(f"**{t['action']}:** {action_text}")

    st.caption(t["disclaimer"])

    # -----------------------------------------------------------------
    # Chat assistant
    # -----------------------------------------------------------------
    st.divider()
    st.subheader(t["chat_title"])
    st.caption(t["chat_caption"])

    for role, content in st.session_state.chat_history:
        with st.chat_message(role):
            st.markdown(content)

    user_q = st.chat_input(t["chat_placeholder"])
    if user_q:
        st.session_state.chat_history.append(("user", user_q))
        with st.chat_message("user"):
            st.markdown(user_q)

        with st.chat_message("assistant"):
            with st.spinner(t["thinking"]):
                reply = get_groq_response(
                    user_q, d["label"], st.session_state.chat_history[:-1], lang
                )
                st.markdown(reply)
        st.session_state.chat_history.append(("assistant", reply))
else:
    st.info(t["start_info"])