# -*- coding: utf-8 -*-
"""기존 프로그램 JSON에 중급·고급 난이도 일정(daysByDifficulty) 추가"""
import json
import os
import re

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data", "programs")

def parse_reps(reps_str):
    if reps_str == "-" or not reps_str:
        return None
    m = re.match(r"^(\d+)$", str(reps_str).strip())
    return int(m.group(1)) if m else None

def scale_exercise(ex, level):
    """level: 'intermediate' or 'advanced'"""
    out = dict(ex)
    # sets: 초급 3 -> 중급 4, 고급 5 (최대 6)
    s = ex.get("sets", 3)
    if level == "intermediate":
        out["sets"] = min(6, s + 1)
    else:
        out["sets"] = min(6, s + 2)
    # reps: 숫자면 중급 +2, 고급 +4
    r = ex.get("reps", "12")
    n = parse_reps(r)
    if n is not None:
        out["reps"] = str(n + 2) if level == "intermediate" else str(n + 4)
    # restSec: 중급 0.9배, 고급 0.8배 (0은 유지)
    rest = ex.get("restSec", 60)
    if rest > 0:
        out["restSec"] = int(rest * 0.9) if level == "intermediate" else int(rest * 0.8)
    # durationSec: 유산소 등 중급 1.2배, 고급 1.5배 (0은 유지)
    dur = ex.get("durationSec", 0)
    if dur > 0:
        out["durationSec"] = int(dur * 1.2) if level == "intermediate" else int(dur * 1.5)
    return out

def scale_day(day_obj, level):
    return {
        "programId": day_obj["programId"],
        "day": day_obj["day"],
        "exercises": [scale_exercise(e, level) for e in day_obj["exercises"]],
    }

def process_file(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if "daysByDifficulty" in data:
        return False  # 이미 처리됨
    days = data.get("days", [])
    data["daysByDifficulty"] = {
        "intermediate": [scale_day(d, "intermediate") for d in days],
        "advanced": [scale_day(d, "advanced") for d in days],
    }
    # 프로그램 메타에 난이도 옵션 표시용 (선택)
    if "program" in data and "difficultyLevels" not in data["program"]:
        data["program"]["difficultyLevels"] = ["beginner", "intermediate", "advanced"]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    return True

def main():
    count = 0
    for name in sorted(os.listdir(DATA_DIR)):
        if not name.endswith(".json"):
            continue
        path = os.path.join(DATA_DIR, name)
        if process_file(path):
            count += 1
            print("OK:", name)
    print("총 %d개 파일에 난이도 추가됨." % count)

if __name__ == "__main__":
    main()
