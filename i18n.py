import json
from pathlib import Path

_translations: dict = {}
_reverse_exercises: dict[str, str] = {}
_current_lang: str = "en"

BASE_DIR = Path(__file__).resolve().parent


# Load translations from a JSON file based on the provided language code.
# If the specified language file does not exist, default to English ("en.json").
def load_language(lang: str) -> None:
    global _translations, _reverse_exercises, _current_lang
    lang = (lang or "en").strip().lower()
    file_path = BASE_DIR / "locales" / f"{lang}.json"
    if not file_path.exists():
        lang = "en"
        file_path = BASE_DIR / "locales" / "en.json"

    with open(file_path, "r", encoding="utf-8") as f:
        _translations = json.load(f)

    _current_lang = lang
    exercises = _translations.get("exercises", {})
    _reverse_exercises = {}
    for db_key, translated_name in exercises.items():
        _reverse_exercises[db_key.strip().lower()] = db_key.lower()
        _reverse_exercises[translated_name.strip().lower()] = db_key.lower()


def get_current_language() -> str:
    return _current_lang


# Translate UI strings and interpolate dynamic placeholders like {count} or {exercise}.
def t(key: str, **kwargs) -> str:
    text = _translations.get("ui", {}).get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except KeyError:
            return text
    return text


# Translate a database exercise name for UI display.
def t_ex(db_name: str) -> str:
    if not db_name:
        return ""
    return _translations.get("exercises", {}).get(db_name.lower(), db_name.title())


# Translate a database muscle group for UI display.
def t_group(db_group: str) -> str:
    if not db_group:
        return ""
    fallback = str(db_group).replace("_", " ").title()
    return _translations.get("muscle_groups", {}).get(db_group.lower(), fallback)


RAW_ALIASES: dict[str, str] = {
    # CHEST
    "supino": "bench press",
    "supino reto": "bench press",
    "supino barra": "bench press",
    "flat bench": "bench press",
    "supino smith": "bench press smith machine",
    "supino reto smith": "bench press smith machine",
    "supino halter": "dumbbell press",
    "supino halteres": "dumbbell press",
    "db bench": "dumbbell press",
    "db press": "dumbbell press",
    "supino inclinado": "incline press",
    "incline bench": "incline press",
    "incline bench press": "incline press",
    "inclinado smith": "smith incline press",
    "supino inclinado smith": "smith incline press",
    "inclinado halter": "dumbbell incline press",
    "inclinado halteres": "dumbbell incline press",
    "db incline": "dumbbell incline press",
    "db incline press": "dumbbell incline press",
    "supino inclinado maquina": "incline machine press",
    "supino inclinado articulado": "incline machine press",
    "inclinado articulado": "incline machine press",
    "inclinado maquina": "incline machine press",
    "incline chest press": "incline machine press",
    "supino declinado": "decline chest press",
    "supino maquina": "machine chest press",
    "supino articulado": "machine chest press",
    "supino reto articulado": "machine chest press",
    "chest press": "machine chest press",
    "voador": "pec deck",
    "peck deck": "pec deck",
    "fly maquina": "pec deck",
    "crucifixo": "dumbbell fly",
    "crucifixo halter": "dumbbell fly",
    "crucifixo inclinado": "incline dumbbell fly",
    "crucifixo polia": "cable fly",
    "crucifixo no cross": "cable fly",
    "crossover": "cable fly",
    "cross over": "cable fly",
    "cross polia alta": "high to low",
    "crossover alto": "high to low",
    "crossover superior": "high to low",
    "cross polia baixa": "low to high",
    "crossover baixo": "low to high",
    "crossover inferior": "low to high",
    "paralela": "chest dips",
    "paralelas": "chest dips",
    "dips": "chest dips",

    # LEGS & GLUTES
    "leg": "leg press",
    "leg 45": "leg press",
    "leg press 45": "leg press",
    "leg horizontal": "horizontal leg press",
    "leg press horizontal": "horizontal leg press",
    "agachamento": "squat",
    "agacho": "squat",
    "agachamento barra": "squat",
    "back squat": "squat",
    "agachamento smith": "smith machine squat",
    "agacho smith": "smith machine squat",
    "agachamento guiado": "smith machine squat",
    "agacho guiado": "smith machine squat",
    "smith squat": "smith machine squat",
    "agachamento frontal": "front squat",
    "agacho frontal": "front squat",
    "hack": "hack squat",
    "agachamento hack": "hack squat",
    "agachamento pendulo": "pendulum squat",
    "agacho pendulo": "pendulum squat",
    "pendulo": "pendulum squat",
    "agachamento sumo": "sumo squat",
    "agacho sumo": "sumo squat",
    "bulgaro": "bulgarian split squat",
    "agachamento bulgaro": "bulgarian split squat",
    "bulgarian": "bulgarian split squat",
    "afundo": "lunge",
    "afundo smith": "lunge",
    "passada": "walking lunge",
    "avanco": "walking lunge",
    "rdl": "romanian deadlift",
    "terra romeno": "romanian deadlift",
    "levantamento terra romeno": "romanian deadlift",
    "stiff": "stiff leg deadlift",
    "stiff barra": "stiff leg deadlift",
    "stiff na barra": "stiff leg deadlift",
    "stiff halter": "stiff leg deadlift",
    "stiff com halteres": "stiff leg deadlift",
    "sldl": "stiff leg deadlift",
    "flexora": "seated leg curl",
    "cadeira flexora": "seated leg curl",
    "flexora sentada": "seated leg curl",
    "flexora sentado": "seated leg curl",
    "mesa": "lying leg curl",
    "mesa flexora": "lying leg curl",
    "flexora deitada": "lying leg curl",
    "flexora em pe": "standing leg curl",
    "flexora vertical": "standing leg curl",
    "flexora unilateral": "standing leg curl",
    "cadeira flexora unilateral": "standing leg curl",
    "extensora": "leg extension",
    "cadeira extensora": "leg extension",
    "adutora": "hip adduction",
    "cadeira adutora": "hip adduction",
    "abdutora": "hip abduction",
    "cadeira abdutora": "hip abduction",
    "elevacao pelvica": "hip thrust",
    "pelvica": "hip thrust",
    "elevacao de quadril": "hip thrust",
    "ponte": "glute bridge",
    "ponte gluteo": "glute bridge",
    "coice": "cable kickback",
    "coice polia": "cable kickback",
    "gluteo polia": "cable kickback",
    "gluteo cabo": "cable kickback",
    "gluteo maquina": "glute kickback machine",

    # CALVES
    "panturrilha": "calf raise",
    "panturrilha sentada": "seated calf raise",
    "panturrilha em pe": "standing calf raise",
    "panturrilha cavalinho": "donkey calf raise",
    "panturrilha no leg": "leg press calf raise",
    "panturrilha leg": "leg press calf raise",
    "panturrilha leg 45": "leg press calf raise",
    "calf press": "leg press calf raise",

    # SHOULDERS
    "desenvolvimento": "shoulder press",
    "desenv": "shoulder press",
    "ohp": "military press",
    "desenvolvimento halter": "dumbbell shoulder press",
    "desenvolvimento halteres": "dumbbell shoulder press",
    "db shoulder press": "dumbbell shoulder press",
    "desenvolvimento maquina": "machine shoulder press",
    "desenvolvimento articulado": "machine shoulder press",
    "desenvolvimento smith": "smith machine shoulder press",
    "desenv smith": "smith machine shoulder press",
    "shoulder press smith": "smith machine shoulder press",
    "arnold": "arnold press",
    "elevacao lateral": "lateral raise",
    "lateral": "lateral raise",
    "lat raise": "lateral raise",
    "lateral polia": "cable lateral raise",
    "elevacao lateral polia": "cable lateral raise",
    "elevacao lateral maquina": "machine lateral raise",
    "lateral maquina": "machine lateral raise",
    "lateral articulada": "machine lateral raise",
    "elevacao frontal": "front raise",
    "frontal": "front raise",
    "posterior": "rear delt fly",
    "posterior de ombro": "rear delt fly",
    "crucifixo inverso": "rear delt fly",
    "posterior halter": "rear delt fly",
    "peck deck invertido": "reverse pec deck",
    "voador invertido": "reverse pec deck",
    "crucifixo inverso maquina": "reverse pec deck",
    "crucifixo invertido polia": "cable rear delt fly",
    "crucifixo invertido cabo": "cable rear delt fly",
    "posterior polia": "cable rear delt fly",
    "posterior cabo": "cable rear delt fly",
    "reverse cable fly": "cable rear delt fly",
    "facepull": "face pull",
    "puxada rosto": "face pull",
    "remada alta": "upright row",
    "remada alta barra": "upright row",
    "remada alta polia": "upright row",

    # BACK & TRAPS
    "terra": "deadlift",
    "dl": "deadlift",
    "terra sumo": "sumo deadlift",
    "levantamento terra sumo": "sumo deadlift",
    "sumo dl": "sumo deadlift",
    "meio terra": "rack pull",
    "barra": "pull-up",
    "barra fixa": "pull-up",
    "pull up": "pull-up",
    "pullup": "pull-up",
    "barra supinada": "chin-up",
    "chin up": "chin-up",
    "chinup": "chin-up",
    "puxada": "lat pulldown wide",
    "puxada alta": "lat pulldown wide",
    "puxada aberta": "lat pulldown wide",
    "puxada frente": "lat pulldown wide",
    "pulley frente": "lat pulldown wide",
    "pulley costas": "lat pulldown wide",
    "lat pulldown": "lat pulldown wide",
    "puxada fechada": "lat pulldown close",
    "puxada triangulo": "lat pulldown close",
    "pulley triangulo": "lat pulldown close",
    "puxada neutra": "lat pulldown close",
    "puxada supinada": "underhand lat pulldown",
    "pulley supinado": "underhand lat pulldown",
    "puxada fechada supinada": "underhand lat pulldown",
    "reverse grip lat pulldown": "underhand lat pulldown",
    "puxada unilateral": "one-arm lat pulldown",
    "puxada articulada": "one-arm lat pulldown",
    "pulldown unilateral": "one-arm lat pulldown",
    "single arm lat pulldown": "one-arm lat pulldown",
    "pulldown": "straight arm pulldown",
    "pulldown corda": "straight arm pulldown",
    "pulldown barra": "straight arm pulldown",
    "pullover polia": "straight arm pulldown",
    "pullover cabo": "straight arm pulldown",
    "remada articulada": "iso-lateral row",
    "articulada": "iso-lateral row",
    "remada hammer": "iso-lateral row",
    "remada cavalinho": "t-bar row",
    "cavalinho": "t-bar row",
    "tbar": "t-bar row",
    "t bar": "t-bar row",
    "tbar row": "t-bar row",
    "remada baixa": "seated row",
    "remada triangulo": "seated row",
    "remada sentada": "seated row",
    "remada maquina": "machine row",
    "remada apoiada": "chest supported row",
    "remada curvada": "bent over row",
    "curvada": "bent over row",
    "serrote": "one arm row",
    "remada unilateral": "one arm row",
    "remada serrote": "one arm row",
    "remada com halter": "one arm row",
    "remada unilateral halter": "one arm row",
    "lombar": "back extension",
    "banco romano": "back extension",
    "encolhimento": "shrug",
    "dumbbell shrug": "shrug",
    "barbell shrug": "shrug",

    # BICEPS & FOREARMS
    "rosca direta": "barbell curl",
    "rosca barra": "barbell curl",
    "rosca w": "ez bar curl",
    "rosca barra w": "ez bar curl",
    "rosca na barra w": "ez bar curl",
    "barra w": "ez bar curl",
    "rosca inclinada": "incline dumbbell curl",
    "rosca 45": "incline dumbbell curl",
    "rosca banco 45": "incline dumbbell curl",
    "rosca alternada": "alternating dumbbell curl",
    "alternada": "alternating dumbbell curl",
    "martelo alternada": "alternate hammer curl",
    "rosca martelo": "hammer curl",
    "martelo": "hammer curl",
    "scott": "preacher curl",
    "banco scott": "preacher curl",
    "rosca scott": "preacher curl",
    "rosca maquina": "machine bicep curl",
    "rosca scott maquina": "machine bicep curl",
    "biceps maquina": "machine bicep curl",
    "machine curl": "machine bicep curl",
    "machine preacher curl": "machine bicep curl",
    "rosca polia": "cable curl",
    "rosca cabo": "cable curl",
    "concentrada": "concentration curl",
    "rosca concentrada": "concentration curl",
    "spider": "spider curl",
    "rosca spider": "spider curl",
    "rosca aranha": "spider curl",
    "rosca punho": "wrist curl",
    "rosca punho inversa": "reverse wrist curl",
    "extensao de punho": "reverse wrist curl",
    "rosca inversa": "reverse curl",

    # TRICEPS
    "triceps pulley": "triceps pushdown",
    "triceps pulley (barra)": "triceps pushdown",
    "triceps corda": "triceps pushdown",
    "triceps barra": "triceps pushdown",
    "triceps barra reta": "triceps pushdown",
    "triceps reta": "triceps pushdown",
    "triceps v": "triceps pushdown",
    "triceps barra v": "triceps pushdown",
    "triceps na polia": "triceps pushdown",
    "triceps cabo": "triceps pushdown",
    "pulley": "triceps pushdown",
    "pushdown": "triceps pushdown",
    "triceps unilateral": "one-arm cable triceps extension",
    "triceps unilateral polia": "one-arm cable triceps extension",
    "triceps unilateral cabo": "one-arm cable triceps extension",
    "katana": "one-arm cable triceps extension",
    "triceps katana": "one-arm cable triceps extension",
    "cross triceps": "one-arm cable triceps extension",
    "single arm pushdown": "one-arm cable triceps extension",
    "triceps maquina": "machine triceps extension",
    "mergulho maquina": "machine triceps extension",
    "paralela maquina": "machine triceps extension",
    "dip machine": "machine triceps extension",
    "testa": "skull crusher",
    "triceps testa": "skull crusher",
    "mergulho": "bench dips",
    "mergulho banco": "bench dips",
    "paralela triceps": "triceps dips",
    "supino fechado": "close grip bench press",
    "frances": "overhead triceps extension",
    "triceps frances": "overhead triceps extension",
    "triceps extension": "overhead triceps extension",
    "frances halter": "dumbbell overhead triceps extension",
    "triceps coice": "triceps kickback",

    # ABS
    "abdominal": "crunch",
    "abdominal supra": "crunch",
    "abdominal solo": "crunch",
    "sit up": "crunch",
    "situp": "crunch",
    "abdominal maquina": "machine crunch",
    "abs maquina": "machine crunch",
    "ab crunch machine": "machine crunch",
    "abdominal polia": "cable crunch",
    "abdominal cabo": "cable crunch",
    "abs polia": "cable crunch",
    "abdominal infra": "captains chair leg raise",
    "infra paralela": "captains chair leg raise",
    "infra na paralela": "captains chair leg raise",
    "infra banco": "captains chair leg raise",
    "abdominal infra banco": "captains chair leg raise",
    "leg raise": "captains chair leg raise",
    "elevacao de pernas": "hanging leg raise",
    "infra na barra": "hanging leg raise",
}

# Convert raw user input (in any loaded language) back to the lowercase English DB key.
def resolve_exercise_name(raw_input: str) -> str:
    cleaned = raw_input.strip().lower()
    cleaned = RAW_ALIASES.get(cleaned, cleaned)
    return _reverse_exercises.get(cleaned, cleaned)

load_language("en")