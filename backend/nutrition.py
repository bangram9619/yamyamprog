# 추천 영양소 계산 결과 (명세서 ④ 키)
targetCarbs = 0
targetProtein = 0
targetFat = 0
targetCalories = 0


def round_half_up(value):
    """소수 첫째 자리에서 반올림한다. (예: 67.5 -> 68, 52.5 -> 53)

    파이썬 기본 round()는 52.5를 52로 내리기 때문에 따로 만든다.
    """

    return int(value + 0.5)


def get_target_nutrients(config, current_mode):
    """모드에 맞는 하루 추천 영양소를 계산한다.

    운동 / 다이어트 : 체중 x 체중 1kg당 g  (칼로리는 탄x4 + 단x4 + 지x9, 10kcal 단위 반올림)
    표준            : config.json의 KDRI 표에서 성별 · 나이대 값을 그대로 가져온다
    """

    global targetCarbs
    global targetProtein
    global targetFat
    global targetCalories

    # 3. 표준 모드: 성별 · 나이대 기준표 조회
    if current_mode == "표준":
        sex = config["lastSex"]
        age = config["lastAge"]
        kdri = config["kdri"]

        if sex not in kdri or age not in kdri[sex]:
            return None

        base = kdri[sex][age]

        targetCarbs = base["carbs"]
        targetProtein = base["protein"]
        targetFat = base["fat"]
        targetCalories = base["calories"]

    # 1. 운동 / 2. 다이어트 모드: 체중 기준 계산 (기존과 같음)
    else:
        modes = config["modes"]

        if current_mode not in modes:
            return None

        weight = config["weight"]
        ratio = modes[current_mode]
        kcal = config["kcalPerGram"]

        carbs = weight * ratio["carbs"]
        protein = weight * ratio["protein"]
        fat = weight * ratio["fat"]

        calories = (
            carbs * kcal["carbs"]
            + protein * kcal["protein"]
            + fat * kcal["fat"]
        )

        targetCarbs = round_half_up(carbs)
        targetProtein = round_half_up(protein)
        targetFat = round_half_up(fat)
        targetCalories = round_half_up(calories / 10) * 10

    return {
        "carbs": targetCarbs,
        "protein": targetProtein,
        "fat": targetFat,
        "calories": targetCalories
    }

def classify_nutrient(intake, target):
    """섭취량을 추천량과 비교한다."""

    percentage = (intake / target) * 100

    if percentage < 85:
        return percentage, "부족", "▲"

    elif percentage <= 110:
        return percentage, "적절", "="

    else:
        return percentage, "과다", "▼"