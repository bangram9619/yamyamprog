import json
import os


CONFIG_FILE = "config.json"


    # 2025 한국인 영양소 섭취기준(KDRI) 요약표 기준 1인 1일 목표량 (표준 모드용)
#   calories : 에너지 필요추정량 (kcal)   ← 요약표 값
#   protein  : 단백질 권장섭취량 (g)      ← 요약표 값
#   carbs    : 칼로리 x 57.5% / 4 (g)     ← 탄수화물 적정비율 50~65%의 중간값
#   fat      : 칼로리 x 22.5% / 9 (g)     ← 지방 적정비율 15~30%의 중간값
KDRI_2025 = {
    "남": {
        "9-11":   {"carbs": 288, "protein": 50, "fat": 50, "calories": 2000},
        "12-14":  {"carbs": 359, "protein": 60, "fat": 63, "calories": 2500},
        "15-18":  {"carbs": 388, "protein": 65, "fat": 68, "calories": 2700},
        "19-29":  {"carbs": 374, "protein": 65, "fat": 65, "calories": 2600},
        "30-49":  {"carbs": 359, "protein": 65, "fat": 63, "calories": 2500},
        "50-64":  {"carbs": 316, "protein": 60, "fat": 55, "calories": 2200},
        "65-74":  {"carbs": 288, "protein": 60, "fat": 50, "calories": 2000},
        "75이상": {"carbs": 273, "protein": 60, "fat": 48, "calories": 1900}
    },
    "여": {
        "9-11":   {"carbs": 259, "protein": 45, "fat": 45, "calories": 1800},
        "12-14":  {"carbs": 288, "protein": 55, "fat": 50, "calories": 2000},
        "15-18":  {"carbs": 288, "protein": 55, "fat": 50, "calories": 2000},
        "19-29":  {"carbs": 288, "protein": 55, "fat": 50, "calories": 2000},
        "30-49":  {"carbs": 273, "protein": 50, "fat": 48, "calories": 1900},
        "50-64":  {"carbs": 244, "protein": 50, "fat": 43, "calories": 1700},
        "65-74":  {"carbs": 230, "protein": 50, "fat": 40, "calories": 1600},
        "75이상": {"carbs": 216, "protein": 50, "fat": 38, "calories": 1500}
    }
}

# config.json이 없거나 값이 빠졌을 때 쓰는 기본값
DEFAULT_CONFIG = {
    "lastMode": "운동",
    "lastSex": "남",         # 표준 모드에서 마지막으로 고른 성별
    "lastAge": "19-29",      # 표준 모드에서 마지막으로 고른 나이대
    "weight": 75,
    "dataDir": "./data",
    "kcalPerGram": {
        "carbs": 4,
        "protein": 4,
        "fat": 9
    },
    "modes": {
        "운동": {
            "carbs": 5.0,
            "protein": 1.6,
            "fat": 0.9
        },
        "다이어트": {
            "carbs": 3.0,
            "protein": 1.8,
            "fat": 0.7
        }
    },
    "kdri": KDRI_2025
}



def load_config():
    """config.json을 읽는다. 없거나 깨졌으면 기본값으로 새로 만든다."""

    # 1) 파일이 없으면 기본값으로 만든다.
    if not os.path.exists(CONFIG_FILE):
        print("[안내] config.json이 없어 기본 설정으로 새로 만듭니다.")
        save_config(DEFAULT_CONFIG)
        return dict(DEFAULT_CONFIG)

    # 2) 파일 내용이 깨졌으면 기본값으로 다시 만든다.
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            config = json.load(file)
    except json.JSONDecodeError:
        print("[안내] config.json 형식이 잘못되어 기본 설정으로 다시 만듭니다.")
        save_config(DEFAULT_CONFIG)
        return dict(DEFAULT_CONFIG)

    # 3) 빠진 항목이 있으면 기본값으로 채우고 저장한다.
    missing = False

    for key, value in DEFAULT_CONFIG.items():
        if key not in config:
            config[key] = value
            missing = True

    if missing:
        print("[안내] config.json에 빠진 항목을 기본값으로 채웠습니다.")
        save_config(config)

    return config


def save_config(config):
    """config.json에 설정을 저장한다."""

    with open(CONFIG_FILE, "w", encoding="utf-8") as file:
        json.dump(config, file, ensure_ascii=False, indent=4)