"""Browser UI for Indices Explorer. Runs in the browser through PyScript."""

import json

from js import document, localStorage, window
from pyscript import when

from logic import (
    accuracy_percent,
    diagnostic_questions,
    is_correct,
    question_by_id,
    questions_for_zone,
    recommend_zone,
)
from question_bank import QUESTIONS, TWM_ACTIVITIES, ZONE_META

STORAGE_KEY = "indicesExplorerProgressV1"
LANG = "en"

UI = {
    "en": {
        "tagline": "Discover · Practise · Think · Master",
        "hero_eyebrow": "MATHEMATICS • KSSM-ALIGNED LEARNING",
        "hero_title": "Make indices make sense.",
        "hero_copy": "Explore powers, discover patterns and build confidence through short, interactive challenges.",
        "start_diagnostic": "Start quick diagnostic",
        "explore_zones": "Explore learning zones",
        "nav_home": "Home",
        "nav_learn": "Learn & practise",
        "nav_lab": "Thinking lab",
        "nav_progress": "My progress",
        "zone_heading": "Choose your learning zone",
        "zone_copy": "Start with a quick diagnostic or choose a zone that suits your confidence.",
        "explorer_title": "Explorer",
        "explorer_desc": "Build the foundations: bases, indices and repeated multiplication.",
        "investigator_title": "Investigator",
        "investigator_desc": "Discover and apply the laws of indices.",
        "mastermind_title": "Mastermind",
        "mastermind_desc": "Reason, justify, critique and solve multi-step challenges.",
        "start_zone": "Start zone",
        "curriculum_heading": "What you will explore",
        "curriculum_copy": "Learning pathway based on KSSM Mathematics Form 3 topic: Indices. Zone recommendations are practice guidance, not formal grades.",
        "standard_11": "1.1 Index notation and repeated multiplication",
        "standard_121": "1.2.1 Multiplication of indices with the same base",
        "standard_122": "1.2.2 Division of indices with the same base",
        "standard_123": "1.2.3 Power of a power",
        "standard_124": "1.2.4 Zero and negative indices",
        "standard_125": "1.2.5 Fractional indices and roots",
        "standard_126": "1.2.6 Operations involving laws of indices",
        "standard_127": "1.2.7 Problem-solving involving laws of indices",
        "lab_heading": "Mathematical Thinking Lab",
        "lab_copy": "Eight ways to think mathematically. Choose a challenge and practise the thinking process, not just the final answer.",
        "progress_heading": "Your learning progress",
        "progress_copy": "Your activity is saved on this device only. No account is required.",
        "stat_attempted": "Questions attempted",
        "stat_correct": "Correct answers",
        "stat_accuracy": "Accuracy",
        "zone_progress": "Progress by zone",
        "twm_progress": "Thinking skills practice",
        "reset_progress": "Reset my progress",
        "reset_confirm": "Reset all saved progress on this device?",
        "question": "Question",
        "hint": "Show me a hint",
        "next": "Next question",
        "finish": "See my result",
        "back_zones": "Back to learning zones",
        "correct": "That's correct!",
        "incorrect": "Not quite. Let's learn from it.",
        "correct_answer": "Correct answer",
        "your_answer": "Your answer",
        "diagnostic_title": "Quick learning check",
        "diagnostic_copy": "Answer six short questions from across the learning pathway. This suggests a useful starting zone; it is not a formal assessment.",
        "diagnostic_button": "Begin diagnostic",
        "result_title": "Your learning snapshot",
        "result_diagnostic": "Based on this short check, your suggested starting zone is:",
        "result_practice": "You have completed this practice set.",
        "result_lab": "You have completed this thinking challenge.",
        "try_zone": "Practise this zone",
        "back_home": "Back to home",
        "score_label": "Your score",
        "standard": "Learning focus",
        "twm": "Thinking skill",
        "question_complete": "You have completed this set.",
        "loading": "Preparing your learning space…",
        "footer": "A learning prototype • Check mathematical content with a teacher before classroom use.",
        "language_label": "EN | BM",
        "hero_note": "English + Bahasa Melayu · Mobile friendly",
        "learning_path": "YOUR LEARNING PATH",
        "learn_at_pace": "LEARN AT YOUR PACE",
        "kssm_form3": "KSSM MATHEMATICS • FORM 3",
        "try_challenge": "Try challenge ↗",
        "your_saved_results": "Your saved practice results",
        "recommended_zone": "RECOMMENDED ZONE",
        "practice_thought": "Think about the method. Your explanation matters as much as your answer.",
        "privacy_copy": "Your scores are stored locally in this browser. They are not sent to a server.",
        "thinking_kicker": "THINK BEYOND THE ANSWER",
        "progress_kicker": "SMALL STEPS ADD UP",
        "result_kicker": "INDICES EXPLORER",
        "law_note": "For the real-number rules shown, observe the stated restrictions on the base and values under roots.",
        "dskp_note": "DSKP note: exploratory activities for Standards 1.2.1–1.2.3 use integer indices.",
        "home_tip_title": "How to use Indices Explorer",
        "home_tip_copy": "1. Check your starting point. 2. Practise in a learning zone. 3. Try the eight thinking challenges. 4. Review your progress.",
        "law_title": "Quick index-law guide",
        "law_multiply": "Same base ×: add the indices",
        "law_divide": "Same base ÷: subtract the indices (base ≠ 0)",
        "law_power": "Power of a power: multiply the indices",
        "law_zero": "Zero index: a⁰ = 1 (a ≠ 0)",
        "law_negative": "Negative index: a⁻ⁿ = 1/aⁿ (a ≠ 0)",
        "law_fraction": "Fractional index: a¹/ⁿ represents the nth root (for suitable real values)",
        "diagnostic_note": "A short practice diagnostic cannot determine an official KSSM Performance Level.",
    },
    "ms": {
        "tagline": "Teroka · Berlatih · Berfikir · Kuasai",
        "hero_eyebrow": "MATEMATIK • PEMBELAJARAN SEJAJAR KSSM",
        "hero_title": "Jadikan indeks lebih mudah difahami.",
        "hero_copy": "Teroka kuasa, temui pola dan bina keyakinan melalui cabaran interaktif yang ringkas.",
        "start_diagnostic": "Mulakan diagnostik ringkas",
        "explore_zones": "Teroka zon pembelajaran",
        "nav_home": "Utama",
        "nav_learn": "Belajar & berlatih",
        "nav_lab": "Makmal pemikiran",
        "nav_progress": "Kemajuan saya",
        "zone_heading": "Pilih zon pembelajaran",
        "zone_copy": "Mulakan dengan diagnostik ringkas atau pilih zon mengikut tahap keyakinan anda.",
        "explorer_title": "Peneroka",
        "explorer_desc": "Bina asas: asas, indeks dan pendaraban berulang.",
        "investigator_title": "Penyiasat",
        "investigator_desc": "Teroka dan gunakan hukum indeks.",
        "mastermind_title": "Pakar Minda",
        "mastermind_desc": "Menaakul, menjustifikasi, mengkritik dan menyelesaikan cabaran berbilang langkah.",
        "start_zone": "Mula zon",
        "curriculum_heading": "Perkara yang akan diteroka",
        "curriculum_copy": "Laluan pembelajaran berdasarkan topik Indeks dalam Matematik KSSM Tingkatan 3. Cadangan zon ialah panduan latihan, bukan gred rasmi.",
        "standard_11": "1.1 Notasi indeks dan pendaraban berulang",
        "standard_121": "1.2.1 Pendaraban indeks dengan asas yang sama",
        "standard_122": "1.2.2 Pembahagian indeks dengan asas yang sama",
        "standard_123": "1.2.3 Kuasa kepada suatu kuasa",
        "standard_124": "1.2.4 Indeks sifar dan negatif",
        "standard_125": "1.2.5 Indeks pecahan dan punca",
        "standard_126": "1.2.6 Operasi yang melibatkan hukum indeks",
        "standard_127": "1.2.7 Penyelesaian masalah yang melibatkan hukum indeks",
        "lab_heading": "Makmal Pemikiran Matematik",
        "lab_copy": "Lapan cara berfikir secara matematik. Pilih cabaran dan latih proses pemikiran, bukan jawapan akhir sahaja.",
        "progress_heading": "Kemajuan pembelajaran anda",
        "progress_copy": "Aktiviti anda disimpan pada peranti ini sahaja. Akaun tidak diperlukan.",
        "stat_attempted": "Soalan dicuba",
        "stat_correct": "Jawapan betul",
        "stat_accuracy": "Ketepatan",
        "zone_progress": "Kemajuan mengikut zon",
        "twm_progress": "Latihan kemahiran berfikir",
        "reset_progress": "Tetapkan semula kemajuan",
        "reset_confirm": "Tetapkan semula semua kemajuan yang disimpan pada peranti ini?",
        "question": "Soalan",
        "hint": "Tunjukkan petunjuk",
        "next": "Soalan seterusnya",
        "finish": "Lihat keputusan saya",
        "back_zones": "Kembali ke zon pembelajaran",
        "correct": "Betul! Syabas!",
        "incorrect": "Belum tepat. Mari belajar daripada kesilapan.",
        "correct_answer": "Jawapan betul",
        "your_answer": "Jawapan anda",
        "diagnostic_title": "Semakan pembelajaran ringkas",
        "diagnostic_copy": "Jawab enam soalan ringkas daripada keseluruhan laluan pembelajaran. Keputusan mencadangkan zon permulaan yang sesuai; ini bukan penilaian rasmi.",
        "diagnostic_button": "Mulakan diagnostik",
        "result_title": "Gambaran pembelajaran anda",
        "result_diagnostic": "Berdasarkan semakan ringkas ini, zon permulaan yang dicadangkan ialah:",
        "result_practice": "Anda telah melengkapkan set latihan ini.",
        "result_lab": "Anda telah melengkapkan cabaran pemikiran ini.",
        "try_zone": "Berlatih di zon ini",
        "back_home": "Kembali ke halaman utama",
        "score_label": "Skor anda",
        "standard": "Fokus pembelajaran",
        "twm": "Kemahiran berfikir",
        "question_complete": "Anda telah melengkapkan set ini.",
        "loading": "Sedang menyediakan ruang pembelajaran…",
        "footer": "Prototaip pembelajaran • Guru perlu menyemak kandungan matematik sebelum digunakan di dalam kelas.",
        "language_label": "BM | EN",
        "hero_note": "Bahasa Inggeris + Bahasa Melayu · Mesra telefon pintar",
        "learning_path": "LALUAN PEMBELAJARAN ANDA",
        "learn_at_pace": "BELAJAR MENGIKUT RENTAK ANDA",
        "kssm_form3": "MATEMATIK KSSM • TINGKATAN 3",
        "try_challenge": "Cuba cabaran ↗",
        "your_saved_results": "Keputusan latihan yang disimpan",
        "recommended_zone": "ZON YANG DISYORKAN",
        "practice_thought": "Fikirkan kaedah penyelesaian. Penerangan anda sama penting dengan jawapan.",
        "privacy_copy": "Skor anda disimpan secara setempat dalam pelayar ini. Data tidak dihantar ke pelayan.",
        "thinking_kicker": "BERFIKIR MELEBIHI JAWAPAN",
        "progress_kicker": "LANGKAH KECIL MEMBAWA KEMAJUAN",
        "result_kicker": "INDICES EXPLORER",
        "law_note": "Bagi hukum nombor nyata yang ditunjukkan, perhatikan syarat pada asas dan nilai di bawah tanda punca.",
        "dskp_note": "Nota DSKP: aktiviti penerokaan bagi Standard 1.2.1–1.2.3 menggunakan indeks integer.",
        "home_tip_title": "Cara menggunakan Indices Explorer",
        "home_tip_copy": "1. Semak tahap permulaan. 2. Berlatih dalam zon pembelajaran. 3. Cuba lapan cabaran pemikiran. 4. Semak kemajuan anda.",
        "law_title": "Panduan ringkas hukum indeks",
        "law_multiply": "Asas sama ×: tambah indeks",
        "law_divide": "Asas sama ÷: tolak indeks (asas ≠ 0)",
        "law_power": "Kuasa kepada kuasa: darab indeks",
        "law_zero": "Indeks sifar: a⁰ = 1 (a ≠ 0)",
        "law_negative": "Indeks negatif: a⁻ⁿ = 1/aⁿ (a ≠ 0)",
        "law_fraction": "Indeks pecahan: a¹/ⁿ mewakili punca kuasa ke-n (bagi nilai nyata yang sesuai)",
        "diagnostic_note": "Diagnostik latihan ringkas tidak menentukan Tahap Penguasaan KSSM secara rasmi.",
    },
}

DEFAULT_PROGRESS = {
    "attempted": 0,
    "correct": 0,
    "zones": {zone: {"attempted": 0, "correct": 0} for zone in ZONE_META},
    "twm": {f"TWM.0{i}": {"attempted": 0, "correct": 0} for i in range(1, 9)},
}

STATE = {
    "page": "home",
    "mode": "practice",
    "zone": "explorer",
    "queue": [],
    "index": 0,
    "score": 0,
    "answered": False,
    "hint_visible": False,
    "recommended_zone": "explorer",
    "result_action": "home",
}


def el(element_id):
    return document.getElementById(element_id)


def set_html(element_id, value):
    element = el(element_id)
    if element is not None:
        element.innerHTML = str(value)


def set_text(element_id, value):
    element = el(element_id)
    if element is not None:
        element.textContent = str(value)


def show(element_id, visible=True):
    element = el(element_id)
    if element is not None:
        if visible:
            element.classList.remove("hidden")
        else:
            element.classList.add("hidden")


def tr(key):
    return UI[LANG].get(key, key)


def fresh_progress():
    return json.loads(json.dumps(DEFAULT_PROGRESS))


def load_progress():
    progress = fresh_progress()
    try:
        saved = localStorage.getItem(STORAGE_KEY)
        if saved:
            loaded = json.loads(str(saved))
            progress["attempted"] = int(loaded.get("attempted", 0))
            progress["correct"] = int(loaded.get("correct", 0))
            for zone in progress["zones"]:
                progress["zones"][zone].update(loaded.get("zones", {}).get(zone, {}))
            for twm_id in progress["twm"]:
                progress["twm"][twm_id].update(loaded.get("twm", {}).get(twm_id, {}))
    except Exception:
        pass
    return progress


PROGRESS = load_progress()


def save_progress():
    try:
        localStorage.setItem(STORAGE_KEY, json.dumps(PROGRESS))
    except Exception:
        pass


def apply_language():
    for node in document.querySelectorAll("[data-i18n]"):
        key = node.getAttribute("data-i18n")
        if key in UI[LANG]:
            node.innerHTML = UI[LANG][key]
    set_text("language-toggle", "EN" if LANG == "en" else "BM")
    render_zone_cards()
    render_lab_cards()
    if STATE["page"] == "practice" and STATE["queue"]:
        was_answered = STATE["answered"]
        selected = STATE.get("selected")
        render_question()
        if was_answered and selected is not None:
            question = question_by_id(STATE["queue"][STATE["index"]])
            STATE["answered"] = True
            STATE["selected"] = selected
            display_answer_feedback(question, selected)
    if STATE["page"] == "result":
        set_text("result-action", tr("try_zone") if STATE["result_action"] == "recommended" else tr("back_home"))
    if STATE["page"] == "progress":
        render_progress()


def show_page(page_name):
    STATE["page"] = page_name
    for page in ("home", "learn", "practice", "lab", "progress", "result"):
        page_el = el(f"page-{page}")
        if page_el is not None:
            page_el.classList.toggle("active", page == page_name)
    for nav in ("home", "learn", "lab", "progress"):
        nav_el = el(f"nav-{nav}")
        if nav_el is not None:
            nav_el.classList.toggle("active", nav == page_name or (page_name == "practice" and nav == "learn"))
    if page_name == "progress":
        render_progress()
    window_top = document.documentElement
    window_top.scrollTop = 0


def render_zone_cards():
    for zone, icon in (("explorer", "🌱"), ("investigator", "🔎"), ("mastermind", "🚀")):
        meta = ZONE_META[zone]
        title = meta["title"][LANG]
        subtitle = meta["subtitle"][LANG]
        set_text(f"zone-title-{zone}", title)
        set_text(f"zone-subtitle-{zone}", subtitle)
        set_text(f"zone-band-{zone}", meta["band"])
        set_text(f"learn-title-{zone}", title)
        set_text(f"learn-subtitle-{zone}", subtitle)
        set_text(f"learn-band-{zone}", meta["band"])


def render_lab_cards():
    for activity in TWM_ACTIVITIES:
        twm_id = activity["id"]
        number = twm_id[-2:]
        set_text(f"lab-name-{number}", activity["name"][LANG])
        set_text(f"lab-desc-{number}", activity["description"][LANG])


def start_diagnostic():
    STATE.update({
        "mode": "diagnostic", "zone": "explorer",
        "queue": [q["id"] for q in diagnostic_questions()],
        "index": 0, "score": 0, "answered": False, "hint_visible": False,
    })
    show_page("practice")
    render_question()


def start_zone(zone):
    queue = questions_for_zone(zone)
    STATE.update({
        "mode": "practice", "zone": zone,
        "queue": [q["id"] for q in queue],
        "index": 0, "score": 0, "answered": False, "hint_visible": False,
    })
    show_page("practice")
    render_question()


def start_lab(question_id):
    question = question_by_id(question_id)
    STATE.update({
        "mode": "lab", "zone": question["zone"],
        "queue": [question_id], "index": 0, "score": 0,
        "answered": False, "hint_visible": False,
    })
    show_page("practice")
    render_question()


def render_question():
    if not STATE["queue"]:
        return
    question = question_by_id(STATE["queue"][STATE["index"]])
    STATE["answered"] = False
    STATE["selected"] = None
    STATE["hint_visible"] = False
    total = len(STATE["queue"])
    current = STATE["index"] + 1
    set_text("question-counter", f"{tr('question')} {current} / {total}")
    set_text("question-mode", tr("diagnostic_title") if STATE["mode"] == "diagnostic" else (tr("lab_heading") if STATE["mode"] == "lab" else ZONE_META[STATE["zone"]]["title"][LANG]))
    set_text("question-zone", ZONE_META[question["zone"]]["title"][LANG])
    set_text("question-twm", question["twm"])
    set_text("question-standard", question["standard"])
    set_html("question-prompt", question["prompt"][LANG])
    progress_width = (current - 1) / total * 100
    el("question-progress").style.width = f"{progress_width}%"
    for index, option in enumerate(question["options"]):
        button = el(f"option-{index}")
        button.innerHTML = f"<span class='option-letter'>{chr(65 + index)}</span><span>{option[LANG]}</span>"
        button.disabled = False
        button.classList.remove("is-correct", "is-wrong")
    show("feedback-panel", False)
    show("hint-panel", False)
    show("hint-button", True)
    show("next-button", False)
    set_text("hint-button", tr("hint"))
    set_text("next-button", tr("next") if current < total else tr("finish"))
    show_page("practice")


def record_attempt(question, correct):
    PROGRESS["attempted"] += 1
    if correct:
        PROGRESS["correct"] += 1
    zone_stats = PROGRESS["zones"][question["zone"]]
    zone_stats["attempted"] += 1
    if correct:
        zone_stats["correct"] += 1
    twm_stats = PROGRESS["twm"][question["twm"]]
    twm_stats["attempted"] += 1
    if correct:
        twm_stats["correct"] += 1
    save_progress()
    set_text("home-accuracy", f"{accuracy_percent(PROGRESS['correct'], PROGRESS['attempted'])}%")


def display_answer_feedback(question, selected_index):
    correct = is_correct(question, selected_index)
    for index in range(4):
        button = el(f"option-{index}")
        button.disabled = True
        if index == question["answer"]:
            button.classList.add("is-correct")
        elif index == selected_index:
            button.classList.add("is-wrong")
    heading = tr("correct") if correct else tr("incorrect")
    tone = "good" if correct else "needs-work"
    selected_text = question["options"][selected_index][LANG]
    correct_text = question["options"][question["answer"]][LANG]
    feedback = (
        f"<div class='feedback-heading {tone}'>{'✓' if correct else '↺'} {heading}</div>"
        f"<p><strong>{tr('your_answer')}:</strong> {selected_text}</p>"
        f"<p><strong>{tr('correct_answer')}:</strong> {correct_text}</p>"
        f"<div class='explanation'>{question['explanation'][LANG]}</div>"
    )
    set_html("feedback-content", feedback)
    show("feedback-panel", True)
    show("hint-button", False)
    show("next-button", True)
    update_progress_mini()


def choose_answer(selected_index):
    if STATE["answered"] or not STATE["queue"]:
        return
    question = question_by_id(STATE["queue"][STATE["index"]])
    correct = is_correct(question, selected_index)
    STATE["answered"] = True
    STATE["selected"] = selected_index
    if correct:
        STATE["score"] += 1
    record_attempt(question, correct)
    display_answer_feedback(question, selected_index)


def show_hint():
    if not STATE["queue"] or STATE["answered"]:
        return
    question = question_by_id(STATE["queue"][STATE["index"]])
    set_html("hint-content", question["hint"][LANG])
    show("hint-panel", True)
    STATE["hint_visible"] = True


def next_question():
    if not STATE["answered"]:
        return
    if STATE["index"] + 1 < len(STATE["queue"]):
        STATE["index"] += 1
        render_question()
    else:
        finish_session()


def finish_session():
    total = len(STATE["queue"])
    score = STATE["score"]
    set_text("result-score", f"{score} / {total}")
    set_text("result-percent", f"{accuracy_percent(score, total)}%")
    if STATE["mode"] == "diagnostic":
        zone = recommend_zone(score, total)
        STATE["recommended_zone"] = zone
        STATE["result_action"] = "recommended"
        set_text("result-message", tr("result_diagnostic"))
        set_text("result-zone", ZONE_META[zone]["title"][LANG])
        set_text("result-band", ZONE_META[zone]["band"])
        set_text("result-action", tr("try_zone"))
        set_text("result-detail", tr("diagnostic_note"))
    else:
        STATE["result_action"] = "home"
        message_key = "result_lab" if STATE["mode"] == "lab" else "result_practice"
        set_text("result-message", tr(message_key))
        set_text("result-zone", ZONE_META[STATE["zone"]]["title"][LANG])
        set_text("result-band", ZONE_META[STATE["zone"]]["band"])
        set_text("result-action", tr("back_home"))
        set_text("result-detail", tr("question_complete"))
    show_page("result")


def update_progress_mini():
    set_text("session-score", f"{STATE['score']} / {STATE['index'] + 1}")


def render_progress():
    set_text("progress-attempted", PROGRESS["attempted"])
    set_text("progress-correct", PROGRESS["correct"])
    set_text("progress-accuracy", f"{accuracy_percent(PROGRESS['correct'], PROGRESS['attempted'])}%")
    set_text("home-accuracy", f"{accuracy_percent(PROGRESS['correct'], PROGRESS['attempted'])}%")
    zone_html = []
    for zone in ("explorer", "investigator", "mastermind"):
        stats = PROGRESS["zones"][zone]
        pct = accuracy_percent(stats["correct"], stats["attempted"])
        name = ZONE_META[zone]["title"][LANG]
        zone_html.append(
            f"<div class='progress-row'><div class='progress-row-head'><strong>{name}</strong>"
            f"<span>{stats['correct']}/{stats['attempted']} · {pct}%</span></div>"
            f"<div class='bar-track'><div class='bar-fill' style='width:{pct}%'></div></div></div>"
        )
    set_html("zone-progress-list", "".join(zone_html))
    twm_html = []
    for activity in TWM_ACTIVITIES:
        twm_id = activity["id"]
        stats = PROGRESS["twm"][twm_id]
        pct = accuracy_percent(stats["correct"], stats["attempted"])
        name = activity["name"][LANG]
        twm_html.append(
            f"<div class='progress-row'><div class='progress-row-head'><strong>{twm_id} · {name}</strong>"
            f"<span>{stats['correct']}/{stats['attempted']} · {pct}%</span></div>"
            f"<div class='bar-track'><div class='bar-fill teal' style='width:{pct}%'></div></div></div>"
        )
    set_html("twm-progress-list", "".join(twm_html))


@when("click", "#language-toggle")
def toggle_language():
    global LANG
    LANG = "ms" if LANG == "en" else "en"
    apply_language()


@when("click", "#practice-back")
def practice_back():
    show_page("lab" if STATE["mode"] == "lab" else "learn")


@when("click", "#result-home")
def result_home():
    show_page("home")


@when("click", "#nav-home")
def nav_home():
    show_page("home")


@when("click", "#nav-learn")
def nav_learn():
    show_page("learn")


@when("click", "#nav-lab")
def nav_lab():
    show_page("lab")


@when("click", "#nav-progress")
def nav_progress():
    show_page("progress")


@when("click", "#start-diagnostic")
def click_diagnostic():
    start_diagnostic()


@when("click", "#hero-zones")
def click_hero_zones():
    show_page("learn")


@when("click", "#zone-explorer")
def click_zone_explorer():
    start_zone("explorer")


@when("click", "#zone-investigator")
def click_zone_investigator():
    start_zone("investigator")


@when("click", "#zone-mastermind")
def click_zone_mastermind():
    start_zone("mastermind")


@when("click", "#learn-zone-explorer")
def click_learn_explorer():
    start_zone("explorer")


@when("click", "#learn-zone-investigator")
def click_learn_investigator():
    start_zone("investigator")


@when("click", "#learn-zone-mastermind")
def click_learn_mastermind():
    start_zone("mastermind")


@when("click", "#lab-01")
def click_lab_01():
    start_lab("LAB01")


@when("click", "#lab-02")
def click_lab_02():
    start_lab("LAB02")


@when("click", "#lab-03")
def click_lab_03():
    start_lab("LAB03")


@when("click", "#lab-04")
def click_lab_04():
    start_lab("LAB04")


@when("click", "#lab-05")
def click_lab_05():
    start_lab("LAB05")


@when("click", "#lab-06")
def click_lab_06():
    start_lab("LAB06")


@when("click", "#lab-07")
def click_lab_07():
    start_lab("LAB07")


@when("click", "#lab-08")
def click_lab_08():
    start_lab("LAB08")


@when("click", "#option-0")
def click_option_0():
    choose_answer(0)


@when("click", "#option-1")
def click_option_1():
    choose_answer(1)


@when("click", "#option-2")
def click_option_2():
    choose_answer(2)


@when("click", "#option-3")
def click_option_3():
    choose_answer(3)


@when("click", "#hint-button")
def click_hint():
    show_hint()


@when("click", "#next-button")
def click_next():
    next_question()


@when("click", "#result-action")
def click_result_action():
    if STATE["result_action"] == "recommended":
        start_zone(STATE["recommended_zone"])
    else:
        show_page("home")


@when("click", "#reset-progress")
def click_reset_progress():
    global PROGRESS
    if not window.confirm(tr("reset_confirm")):
        return
    PROGRESS = fresh_progress()
    try:
        localStorage.removeItem(STORAGE_KEY)
    except Exception:
        pass
    render_progress()


# Initial page setup
apply_language()
render_zone_cards()
render_lab_cards()
render_progress()
show_page("home")
