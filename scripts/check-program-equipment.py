# -*- coding: utf-8 -*-
"""10개 프로그램에서 사용하는 운동/장비가 exercises·equipment 리스트에 모두 포함되는지 검사"""
import json
import os

BASE = os.path.join(os.path.dirname(__file__), "..", "data")
PROGRAMS_DIR = os.path.join(BASE, "programs")

def main():
    # 프로그램에서 사용된 exerciseId 수집
    exercise_ids = set()
    for name in os.listdir(PROGRAMS_DIR):
        if not name.endswith(".json"):
            continue
        path = os.path.join(PROGRAMS_DIR, name)
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        for day in data.get("days", []):
            for ex in day.get("exercises", []):
                exercise_ids.add(ex.get("exerciseId"))
        for diff in ("intermediate", "advanced"):
            for day in data.get("daysByDifficulty", {}).get(diff, []):
                for ex in day.get("exercises", []):
                    exercise_ids.add(ex.get("exerciseId"))

    # exercises.json: id -> equipmentId
    with open(os.path.join(BASE, "exercises.json"), "r", encoding="utf-8") as f:
        exercises = json.load(f)
    ex_to_eq = {e["id"]: e.get("equipmentId") for e in exercises if e.get("equipmentId")}
    all_ex_ids = {e["id"] for e in exercises}

    # equipment.json: 모든 장비 id
    with open(os.path.join(BASE, "equipment.json"), "r", encoding="utf-8") as f:
        equipment = json.load(f)
    equipment_ids = {eq["id"] for eq in equipment}

    # 검사
    missing_in_exercises = exercise_ids - all_ex_ids
    used_equipment = set()
    missing_equipment = set()
    for eid in exercise_ids:
        eq_id = ex_to_eq.get(eid)
        if eq_id:
            used_equipment.add(eq_id)
            if eq_id not in equipment_ids:
                missing_equipment.add((eid, eq_id))

    print("=== 프로그램에서 사용된 운동 수:", len(exercise_ids))
    print("=== 운동 목록(exercises.json)에 없는 운동:", missing_in_exercises or "(없음, 모두 포함)")
    print("=== 프로그램에서 사용된 장비 수:", len(used_equipment))
    print("=== 장비 목록(equipment.json)에 없는 장비:", missing_equipment or "(없음, 모두 포함)")
    print("=== equipment.json 장비 개수:", len(equipment_ids))
    if not missing_in_exercises and not missing_equipment:
        print("\n결론: 10개 프로그램에서 쓰는 모든 운동이 exercises에 있고, 그 운동들이 쓰는 장비는 모두 equipment 리스트에 포함됩니다.")

if __name__ == "__main__":
    main()
