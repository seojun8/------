# 데이터 구조 설계

나중에 DB로 바꿀 수 있도록 **엔티티(객체) 단위**로 정의합니다.

---

## 1. 기구 (Equipment)

| 필드 | 타입 | 설명 |
|------|------|------|
| id | string | 고유 ID (예: `eq-lat-pulldown`) |
| nameKo | string | 한글 이름 |
| nameEn | string | 영문 이름 (선택) |
| category | string | 분류: `유산소` / `근력-상체` / `근력-하체` / `코어` 등 |
| description | string | 기구 설명 |
| howToUse | string | 사용 방법 (또는 단계 배열) |
| targetMuscles | string[] | 강화되는 근육 ID 목록 |
| imageUrl | string | 이미지 URL (선택) |
| videoUrl | string | 사용법 영상 URL (선택) |

---

## 2. 근육 (Muscle)

| 필드 | 타입 | 설명 |
|------|------|------|
| id | string | 고유 ID (예: `biceps`) |
| nameKo | string | 한글 이름 (이두근) |
| nameEn | string | 영문 이름 |
| region | string | 부위: `상체` / `하체` / `코어` / `팔` 등 |

---

## 3. 운동 (Exercise)

기구를 **어떻게 쓰는지** 하나의 동작 단위.

| 필드 | 타입 | 설명 |
|------|------|------|
| id | string | 고유 ID |
| nameKo | string | 한글 이름 |
| equipmentId | string | 사용 기구 ID |
| targetMuscles | string[] | 강화 근육 ID |
| description | string | 동작 설명 |
| tips | string | 주의사항/팁 (선택) |

---

## 4. 프로그램 (Program)

주제별 30일 프로그램 메타정보.

| 필드 | 타입 | 설명 |
|------|------|------|
| id | string | 고유 ID (예: `prog-belly-30`) |
| nameKo | string | 프로그램 이름 (예: 뱃살 빼기 30일) |
| goal | string | 목표: `뱃살빼기` / `근력` / `유산소` / `팔뚝` / `다리` 등 |
| totalDays | number | 30 |
| difficulty | string | `초급` / `중급` / `고급` (선택) |
| description | string | 프로그램 소개 |

---

## 5. 프로그램 일별 계획 (ProgramDay)

각 프로그램의 **Day 1 ~ Day 30**에 할 운동 목록.

| 필드 | 타입 | 설명 |
|------|------|------|
| programId | string | 프로그램 ID |
| day | number | 1 ~ 30 |
| exercises | ProgramDayExercise[] | 그날 할 운동 목록 |

**ProgramDayExercise** (그날 할 운동 한 개):

| 필드 | 타입 | 설명 |
|------|------|------|
| exerciseId | string | 운동 ID |
| sets | number | 세트 수 |
| reps | string | 횟수 (예: `"10"` 또는 `"8~12"`) |
| durationSec | number | 초 단위 시간 (유산소용, 선택) |
| restSec | number | 세트 간 휴식 초 (선택) |

---

## 5-1. 사용자 기본정보 (UserProfile) — 성과 측정용

최초 1회 입력·수정 가능. 체중 변화, BMI 등 성과 지표 계산에 사용.

| 필드 | 타입 | 설명 |
|------|------|------|
| userId | string | 사용자 ID (1인 앱이면 "default") |
| name | string | 이름 |
| heightCm | number | 키 (cm) |
| weightKg | number | 체중 (kg) |
| age | number | 나이 (선택) |
| gender | string | 성별: "male" / "female" (선택) |
| createdAt | string | 최초 입력일 ISO |
| updatedAt | string | 마지막 수정일 ISO |

- 프로그램 시작 시점의 체중은 별도 저장(또는 당일 프로필 체중)하고, 성과 화면에서 **시작 체중 → 현재 체중** 비교에 사용할 수 있음.

---

## 6. 사용자 기록 (UserLog)

매일 사용자가 **실제로 한** 기록.

| 필드 | 타입 | 설명 |
|------|------|------|
| id | string | 고유 ID |
| userId | string | 사용자 ID (1인 앱이면 "default") |
| programId | string | 프로그램 ID |
| day | number | 1 ~ 30 |
| date | string | 실제 수행일 (YYYY-MM-DD) |
| completed | boolean | 그날 계획 완료 여부 |
| exercises | UserLogExercise[] | 운동별 수행 내용 |

**UserLogExercise**:

| 필드 | 타입 | 설명 |
|------|------|------|
| exerciseId | string | 운동 ID |
| setsDone | number | 실제 한 세트 수 |
| repsDone | string | 실제 횟수 (또는 "10,10,8" 처럼 세트별) |
| durationSec | number | 실제 시간 (초) |
| weightKg | number | 사용 중량 kg (선택) |

---

## 7. 성과 (Score)

프로그램 단위 또는 기간별 성과 요약.

| 필드 | 타입 | 설명 |
|------|------|------|
| userId | string | 사용자 ID |
| programId | string | 프로그램 ID |
| completedDays | number | 완료한 일수 (1~30) |
| completionRate | number | 완료율 0~100 |
| score | number | 계산된 종합 점수 (예: 0~100) |
| grade | string | 등급 (예: S/A/B/C) |
| calculatedAt | string | 계산 시각 ISO |

---

## 데이터 파일 예시 (JSON)

- `data/equipment.json` — 기구 목록
- `data/muscles.json` — 근육 목록
- `data/exercises.json` — 운동 목록
- `data/programs/*.json` — 프로그램별 메타 + 일별 계획
- 사용자 기본정보·기록·성과 — 앱에서는 localStorage 저장 (추후 DB 전환 가능)

이 구조로 진행하다가 필드가 더 필요하면 단계적으로 추가하면 됩니다.
