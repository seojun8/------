# -*- coding: utf-8 -*-
"""강화 근육별 30일 프로그램 9개 생성"""
import json
import os

def ex(sets=3, reps="12", dur=0, rest=60):
    return {"sets": sets, "reps": reps, "durationSec": dur, "restSec": rest}

def cardio(sets=1, duration_sec=600):
    return {"sets": sets, "reps": "-", "durationSec": duration_sec, "restSec": 0}

PROGRAMS = {
    "prog-lower-30": {
        "program": {
            "id": "prog-lower-30",
            "nameKo": "하체 강화 30일",
            "goal": "하체",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "대퇴사두근, 햄스트링, 엉덩이, 종아리를 골고루 강화하는 30일 프로그램입니다. 레그프레스, 레그컬, 스쿼트 등으로 하체 근력을 키웁니다."
        },
        "day_templates": [
            [("ex-leg-press", 3, "12"), ("ex-leg-curl-lying", 3, "12"), ("ex-leg-extension", 3, "12")],
            [("ex-smith-squat", 3, "10"), ("ex-db-goblet-squat", 3, "12")],
            [("ex-leg-press", 4, "10"), ("ex-leg-extension", 3, "12")],
            [("ex-rowing", 1, 600), ("ex-kb-goblet-squat", 3, "12")],
            [("ex-leg-curl-lying", 3, "12"), ("ex-leg-extension", 3, "12"), ("ex-db-goblet-squat", 3, "12")],
            [("ex-leg-press", 3, "12"), ("ex-smith-squat", 3, "10")],
            [("ex-treadmill-walk", 1, 600)],
        ],
    },
    "prog-back-30": {
        "program": {
            "id": "prog-back-30",
            "nameKo": "등 강화 30일",
            "goal": "등",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "광배근과 등 전체를 강화하는 30일 프로그램입니다. 랫풀다운, 로우, 로잉 등으로 등 두께와 너비를 키웁니다."
        },
        "day_templates": [
            [("ex-lat-pulldown-wide", 3, "10"), ("ex-cable-row", 3, "10"), ("ex-db-row", 3, "10")],
            [("ex-lat-pulldown-close", 3, "10"), ("ex-cable-row", 3, "10")],
            [("ex-rowing", 1, 600), ("ex-lat-pulldown-wide", 3, "10")],
            [("ex-db-row", 4, "10"), ("ex-lat-pulldown-wide", 3, "10")],
            [("ex-cable-row", 3, "10"), ("ex-lat-pulldown-close", 3, "10")],
            [("ex-lat-pulldown-wide", 4, "10"), ("ex-cable-row", 3, "10")],
            [("ex-treadmill-walk", 1, 480)],
        ],
    },
    "prog-chest-30": {
        "program": {
            "id": "prog-chest-30",
            "nameKo": "가슴 강화 30일",
            "goal": "가슴",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "대흉근을 강화하는 30일 프로그램입니다. 체스트프레스, 벤치프레스, 플라이 등으로 가슴 근력을 키웁니다."
        },
        "day_templates": [
            [("ex-chest-press", 3, "10"), ("ex-cable-fly", 3, "12"), ("ex-pec-deck-fly", 3, "12")],
            [("ex-smith-bench", 3, "10"), ("ex-db-bench-press", 3, "10")],
            [("ex-chest-press", 4, "10"), ("ex-cable-fly", 3, "12")],
            [("ex-db-bench-press", 3, "10"), ("ex-pec-deck-fly", 3, "12")],
            [("ex-smith-bench", 3, "10"), ("ex-cable-fly", 3, "12")],
            [("ex-chest-press", 3, "10"), ("ex-db-bench-press", 3, "10")],
            [("ex-treadmill-walk", 1, 480)],
        ],
    },
    "prog-shoulder-30": {
        "program": {
            "id": "prog-shoulder-30",
            "nameKo": "어깨 강화 30일",
            "goal": "어깨",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "어깨(삼두)를 강화하는 30일 프로그램입니다. 푸시 동작과 로우·로잉으로 전면·측면·후면을 골고루 자극합니다."
        },
        "day_templates": [
            [("ex-chest-press", 3, "10"), ("ex-cable-row", 3, "10"), ("ex-rowing", 1, 480)],
            [("ex-smith-bench", 3, "10"), ("ex-lat-pulldown-wide", 3, "10")],
            [("ex-db-bench-press", 3, "10"), ("ex-cable-row", 3, "10")],
            [("ex-rowing", 1, 600), ("ex-cable-fly", 3, "12")],
            [("ex-chest-press", 3, "10"), ("ex-db-row", 3, "10")],
            [("ex-lat-pulldown-wide", 3, "10"), ("ex-cable-row", 3, "10")],
            [("ex-treadmill-walk", 1, 480)],
        ],
    },
    "prog-bicep-30": {
        "program": {
            "id": "prog-bicep-30",
            "nameKo": "이두근 강화 30일",
            "goal": "이두근",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "이두근을 집중 강화하는 30일 프로그램입니다. 컬과 풀 동작으로 팔 앞쪽 근육을 키웁니다."
        },
        "day_templates": [
            [("ex-cable-bicep-curl", 3, "12"), ("ex-db-bicep-curl", 3, "12"), ("ex-lat-pulldown-close", 3, "10")],
            [("ex-db-bicep-curl", 4, "12"), ("ex-cable-row", 3, "10")],
            [("ex-cable-bicep-curl", 3, "12"), ("ex-lat-pulldown-close", 3, "10")],
            [("ex-db-bicep-curl", 3, "12"), ("ex-cable-row", 3, "10")],
            [("ex-cable-bicep-curl", 4, "12"), ("ex-db-bicep-curl", 3, "12")],
            [("ex-lat-pulldown-close", 3, "10"), ("ex-cable-bicep-curl", 3, "12")],
            [("ex-treadmill-walk", 1, 480)],
        ],
    },
    "prog-tricep-30": {
        "program": {
            "id": "prog-tricep-30",
            "nameKo": "삼두근 강화 30일",
            "goal": "삼두근",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "삼두근을 집중 강화하는 30일 프로그램입니다. 푸시다운과 벤치·프레스 동작으로 팔 뒤쪽 근육을 키웁니다."
        },
        "day_templates": [
            [("ex-cable-tricep-pushdown", 3, "12"), ("ex-smith-bench", 3, "10"), ("ex-chest-press", 3, "10")],
            [("ex-cable-tricep-pushdown", 4, "12"), ("ex-db-bench-press", 3, "10")],
            [("ex-smith-bench", 3, "10"), ("ex-cable-tricep-pushdown", 3, "12")],
            [("ex-chest-press", 3, "10"), ("ex-cable-tricep-pushdown", 3, "12")],
            [("ex-cable-tricep-pushdown", 3, "12"), ("ex-db-bench-press", 3, "10")],
            [("ex-smith-bench", 4, "10"), ("ex-cable-tricep-pushdown", 3, "12")],
            [("ex-treadmill-walk", 1, 480)],
        ],
    },
    "prog-arms-30": {
        "program": {
            "id": "prog-arms-30",
            "nameKo": "팔뚝 강화 30일",
            "goal": "팔뚝",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "이두근과 삼두근을 함께 강화하는 30일 프로그램입니다. 컬과 푸시 동작으로 팔뚝 근력을 키웁니다."
        },
        "day_templates": [
            [("ex-cable-bicep-curl", 3, "12"), ("ex-cable-tricep-pushdown", 3, "12"), ("ex-db-bicep-curl", 3, "12")],
            [("ex-smith-bench", 3, "10"), ("ex-lat-pulldown-close", 3, "10"), ("ex-cable-tricep-pushdown", 3, "12")],
            [("ex-db-bicep-curl", 3, "12"), ("ex-cable-tricep-pushdown", 4, "12")],
            [("ex-chest-press", 3, "10"), ("ex-cable-bicep-curl", 3, "12")],
            [("ex-cable-bicep-curl", 3, "12"), ("ex-cable-tricep-pushdown", 3, "12"), ("ex-cable-row", 3, "10")],
            [("ex-db-bench-press", 3, "10"), ("ex-db-bicep-curl", 3, "12")],
            [("ex-treadmill-walk", 1, 480)],
        ],
    },
    "prog-cardio-30": {
        "program": {
            "id": "prog-cardio-30",
            "nameKo": "유산소 30일",
            "goal": "유산소",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "심폐 능력과 지구력을 키우는 30일 유산소 프로그램입니다. 런닝, 로잉, 케틀벨 스윙 등으로 꾸준히 합니다."
        },
        "day_templates": [
            [("ex-treadmill-walk", 1, 300), ("ex-treadmill-run", 1, 600)],
            [("ex-rowing", 1, 600), ("ex-treadmill-walk", 1, 300)],
            [("ex-treadmill-run", 1, 720), ("ex-kb-swing", 3, "15")],
            [("ex-rowing", 1, 720)],
            [("ex-treadmill-walk", 1, 420), ("ex-treadmill-run", 1, 480)],
            [("ex-kb-swing", 4, "15"), ("ex-treadmill-walk", 1, 300)],
            [("ex-treadmill-walk", 1, 600)],
        ],
    },
    "prog-fullbody-30": {
        "program": {
            "id": "prog-fullbody-30",
            "nameKo": "전신 근력 30일",
            "goal": "전신",
            "totalDays": 30,
            "difficulty": "초급",
            "description": "하체·등·가슴·팔·코어를 골고루 강화하는 30일 전신 프로그램입니다. 매일 다른 부위를 돌아가며 운동합니다."
        },
        "day_templates": [
            [("ex-leg-press", 3, "12"), ("ex-chest-press", 3, "10"), ("ex-cable-row", 3, "10"), ("ex-cable-crunch", 3, "15")],
            [("ex-lat-pulldown-wide", 3, "10"), ("ex-db-bench-press", 3, "10"), ("ex-leg-curl-lying", 3, "12")],
            [("ex-smith-squat", 3, "10"), ("ex-cable-fly", 3, "12"), ("ex-db-row", 3, "10"), ("ex-cable-crunch", 3, "15")],
            [("ex-rowing", 1, 600), ("ex-db-goblet-squat", 3, "12")],
            [("ex-chest-press", 3, "10"), ("ex-lat-pulldown-close", 3, "10"), ("ex-leg-extension", 3, "12"), ("ex-cable-crunch", 3, "15")],
            [("ex-kb-swing", 3, "15"), ("ex-cable-row", 3, "10"), ("ex-pec-deck-fly", 3, "12")],
            [("ex-treadmill-walk", 1, 600)],
        ],
    },
}

def build_day(program_id, day_num, template):
    exercises = []
    for item in template:
        ex_id, sets = item[0], item[1]
        third = item[2]
        if isinstance(third, int) and third > 50:
            exercises.append({"exerciseId": ex_id, "sets": sets, "reps": "-", "durationSec": third, "restSec": 0})
        else:
            exercises.append({"exerciseId": ex_id, "sets": sets, "reps": str(third), "durationSec": 0, "restSec": 60})
    return {"programId": program_id, "day": day_num, "exercises": exercises}

def main():
    os.makedirs("data/programs", exist_ok=True)
    for prog_id, data in PROGRAMS.items():
        templates = data["day_templates"]
        days = []
        for d in range(1, 31):
            t = templates[(d - 1) % len(templates)]
            days.append(build_day(prog_id, d, t))
        out = {"program": data["program"], "days": days}
        path = f"data/programs/{prog_id}.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
        print(f"Created {path}")
    print("Done: 9 programs created")

if __name__ == "__main__":
    main()
