# -*- coding: utf-8 -*-
"""기구 50개 추가 + imageUrl을 Unsplash 실제 사진으로 변경"""
import json

UNSPLASH_BASE = "https://images.unsplash.com/photo-{id}?w=400&h=300&fit=crop"
# 카테고리별 실제 사진 (Unsplash 무료 사용 가능)
IMAGES = {
    "유산소": "1599058917212-d750089bc07e",      # treadmill
    "근력-하체": "1534438327276-14e5300c3a48",   # gym
    "근력-상체": "1576678927484-cc907957088c",   # dumbbells
    "코어": "1571019614242-c5c5dee9f50b",        # workout
    "기타": "1517836357463-d25dfeac3438",        # gym
}

def main():
    with open("data/equipment.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    for eq in data:
        if "placehold.co" in eq.get("imageUrl", ""):
            cat = eq.get("category", "기타")
            eq["imageUrl"] = UNSPLASH_BASE.format(id=IMAGES.get(cat, IMAGES["기타"]))

    # 기구 50개 추가 (51~100)
    extra = [
        {"id":"eq-plate-loaded-row","nameKo":"플레이트 로딩 로우","nameEn":"Plate Loaded Row","category":"근력-상체","description":"플레이트를 직접 올려 쓰는 로우 머신입니다. 등 두께와 이두근 강화에 씁니다.","howToUse":"1) 시트에 앉고 그립을 잡는다. 2) 플레이트를 올려 무게를 맞춘다. 3) 배 쪽으로 당긴다. 4) 반복한다.","targetMuscles":["back","biceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-chest-supported-row","nameKo":"체스트 서포트 로우","nameEn":"Chest Supported Row","category":"근력-상체","description":"가슴을 패드에 대고 앉아 당기는 로우 머신입니다. 허리 부담이 적어 등에 집중할 수 있습니다.","howToUse":"1) 가슴을 패드에 붙이고 그립을 잡는다. 2) 등으로 당긴다. 3) 반복한다.","targetMuscles":["back","biceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-back-extension","nameKo":"백 익스텐션","nameEn":"Back Extension","category":"근력-하체","description":"엎드려서 상체를 들어 올려 하부 등과 엉덩이를 강화하는 기구입니다.","howToUse":"1) 패드에 엉덩이를 맞추고 상체를 내린다. 2) 등과 엉덩이로 들어 올린다. 3) 반복한다.","targetMuscles":["back","glutes","hamstrings"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-glute-hyper","nameKo":"글루트 하이퍼","nameEn":"Glute Hyperextension","category":"근력-하체","description":"엉덩이와 햄스트링을 집중 강화하는 하이퍼익스텐션 기구입니다.","howToUse":"1) 패드에 엉덩이를 맞추고 고정한다. 2) 다리를 뒤로 들어 올린다. 3) 반복한다.","targetMuscles":["glutes","hamstrings"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-reverse-hyper","nameKo":"리버스 하이퍼","nameEn":"Reverse Hyper","category":"근력-하체","description":"엎드린 자세에서 다리를 뒤로 들어 올려 엉덩이와 햄스트링을 강화하는 기구입니다.","howToUse":"1) 엎드려 패드에 몸을 고정한다. 2) 다리를 들어 올린다. 3) 반복한다.","targetMuscles":["glutes","hamstrings"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-45-leg-press","nameKo":"45도 레그프레스","nameEn":"45° Leg Press","category":"근력-하체","description":"45도 각도로 세팅된 레그프레스입니다. 하체 밀기에 특화되어 있습니다.","howToUse":"1) 발판에 발을 놓고 무게를 잡는다. 2) 밀어 올렸다 내린다. 3) 반복한다.","targetMuscles":["quadriceps","glutes","hamstrings"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-seated-calf","nameKo":"시티드 카프 레이즈","nameEn":"Seated Calf Raise","category":"근력-하체","description":"앉아서 종아리를 강화하는 머신입니다. 가자미근에 자극을 줍니다.","howToUse":"1) 무릎 아래에 패드를 맞추고 발 앞부분을 발판에 올린다. 2) 발목을 세워 올린다. 3) 반복한다.","targetMuscles":["calves"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-standing-calf","nameKo":"스탠딩 카프 레이즈","nameEn":"Standing Calf Raise","category":"근력-하체","description":"서서 종아리를 강화하는 머신입니다. 비복근에 자극을 줍니다.","howToUse":"1) 어깨를 패드에 넣고 발 앞부분을 올린다. 2) 발목을 세워 올린다. 3) 반복한다.","targetMuscles":["calves"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-face-pull","nameKo":"페이스 풀","nameEn":"Face Pull","category":"근력-상체","description":"케이블을 얼굴 쪽으로 당겨 어깨 후면과 등 상부를 강화하는 동작입니다.","howToUse":"1) 로프를 잡고 케이블을 얼굴 쪽으로 당긴다. 2) 견갑골을 모은다. 3) 반복한다.","targetMuscles":["shoulders","back"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-upright-row","nameKo":"업라이트 로우","nameEn":"Upright Row","category":"근력-상체","description":"서서 바벨·덤벨·케이블을 턱 쪽으로 당겨 어깨와 승모를 강화하는 동작입니다.","howToUse":"1) 바를 잡고 선다. 2) 팔꿈치를 올리며 바를 턱 근처까지 당긴다. 3) 반복한다.","targetMuscles":["shoulders","biceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-pull-up-assist","nameKo":"풀업 어시스트 머신","nameEn":"Pull-Up Assist Machine","category":"근력-상체","description":"무게 추로 몸을 밀어 올려 풀업을 보조하는 머신입니다. 초보자도 풀업 연습이 가능합니다.","howToUse":"1) 무게를 맞추고 바를 잡는다. 2) 몸을 당겨 올린다. 3) 반복한다.","targetMuscles":["back","biceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-inverted-row","nameKo":"인버티드 로우","nameEn":"Inverted Row","category":"근력-상체","description":"바에 매달려 몸을 당겨 올리는 맨몸 동작입니다. 등과 이두근을 강화합니다.","howToUse":"1) 바를 잡고 발을 앞으로 뻗어 몸을 세운다. 2) 가슴을 바에 붙이도록 당긴다. 3) 반복한다.","targetMuscles":["back","biceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-close-grip-bench","nameKo":"클로즈 그립 벤치","nameEn":"Close Grip Bench Press","category":"근력-상체","description":"손을 좁게 잡고 하는 벤치프레스입니다. 삼두근 자극이 큽니다.","howToUse":"1) 바를 어깨 너비보다 좁게 잡는다. 2) 가슴으로 내렸다 밀어 올린다. 3) 반복한다.","targetMuscles":["triceps","chest"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-reverse-grip-pulldown","nameKo":"리버스 그립 풀다운","nameEn":"Reverse Grip Pulldown","category":"근력-상체","description":"손바닥이 얼굴 쪽을 보게 잡고 당기는 풀다운입니다. 등 안쪽과 이두에 좋습니다.","howToUse":"1) 바를 리버스 그립으로 잡는다. 2) 가슴 위로 당긴다. 3) 반복한다.","targetMuscles":["back","biceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-plate","nameKo":"플레이트","nameEn":"Weight Plate","category":"근력-상체","description":"바벨·덤벨·머신에 끼우는 원형 무게추입니다. 1.25kg~25kg 등 다양한 무게가 있습니다.","howToUse":"1) 바에 끼우거나 홀더에 올린다. 2) 필요한 무게만큼 사용한다.","targetMuscles":[],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-lifting-belt","nameKo":"리프팅 벨트","nameEn":"Lifting Belt","category":"기타","description":"허리를 감싸 복압을 높여 주는 벨트입니다. 스쿼트·데드리프트 시 허리 보호에 씁니다.","howToUse":"1) 허리에 감싼 뒤 단단히 조인다. 2) 동작 시 복부에 힘을 주며 호흡한다.","targetMuscles":[],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["기타"])},
        {"id":"eq-battle-rope","nameKo":"배틀 로프","nameEn":"Battle Rope","category":"유산소","description":"두꺼운 로프를 흔들어 전신과 심폐를 쓰는 고강도 도구입니다.","howToUse":"1) 로프 끝을 잡고 선다. 2) 번갈아 또는 동시에 파동을 만든다. 3) 반복한다.","targetMuscles":["shoulders","biceps","triceps","abs"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["유산소"])},
        {"id":"eq-climbing-machine","nameKo":"클라이밍 머신","nameEn":"Climbing Machine","category":"유산소","description":"손과 발로 올라가는 동작을 반복하는 유산소 기구입니다. 전신 지구력에 좋습니다.","howToUse":"1) 손잡이와 발판을 잡고 올라간다. 2) 리듬에 맞춰 반복한다.","targetMuscles":["back","biceps","quadriceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["유산소"])},
        {"id":"eq-ski-erg","nameKo":"스키 에르고","nameEn":"Ski Erg","category":"유산소","description":"스키 당기는 동작으로 상체와 코어를 쓰는 유산소 기구입니다.","howToUse":"1) 핸들을 잡고 당긴다. 2) 리듬에 맞춰 반복한다.","targetMuscles":["back","shoulders","abs"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["유산소"])},
        {"id":"eq-step-box","nameKo":"스텝 박스","nameEn":"Step Box","category":"유산소","description":"올라갔다 내려오는 스텝 운동에 쓰는 박스입니다. 하체와 심박 강화에 좋습니다.","howToUse":"1) 박스 앞에 선다. 2) 한 발씩 올렸다 내린다. 3) 반복한다.","targetMuscles":["quadriceps","glutes","calves"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["유산소"])},
        {"id":"eq-jump-box","nameKo":"점프 박스","nameEn":"Jump Box","category":"근력-하체","description":"박스 위로 점프해 올라가는 플라이오메트릭 도구입니다. 순발력과 하체에 좋습니다.","howToUse":"1) 박스 앞에 선다. 2) 점프해 올라선 뒤 내린다. 3) 반복한다.","targetMuscles":["quadriceps","glutes","calves"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-rings","nameKo":"링","nameEn":"Gymnastic Rings","category":"근력-상체","description":"매달린 링으로 푸시업·로우·딥스 등을 하는 맨몸·상체 도구입니다.","howToUse":"1) 링을 잡고 매달린다. 2) 푸시업·로우·딥스 등 동작을 한다. 3) 반복한다.","targetMuscles":["chest","back","shoulders","triceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-wall-ball","nameKo":"월볼","nameEn":"Wall Ball","category":"코어","description":"메디신볼을 벽에 던져 올렸다 받으며 스쿼트와 코어를 쓰는 동작입니다.","howToUse":"1) 볼을 들고 벽을 향해 선다. 2) 스쿼트 후 볼을 벽 위로 던진다. 3) 받으며 반복한다.","targetMuscles":["quadriceps","shoulders","abs"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["코어"])},
        {"id":"eq-single-leg-curl","nameKo":"싱글 레그 컬","nameEn":"Single Leg Curl","category":"근력-하체","description":"한 다리씩 레그 컬을 하는 머신 또는 케이블 동작입니다.","howToUse":"1) 한 다리만 롤러에 맞춘다. 2) 무릎을 굽혀 당긴다. 3) 반복 후 반대쪽.","targetMuscles":["hamstrings"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-stiff-leg-dead","nameKo":"스티프 레그 데드리프트","nameEn":"Stiff Leg Deadlift","category":"근력-하체","description":"무릎을 거의 펴고 허리만 굽혀 햄스트링과 하부 등을 강화하는 바벨·덤벨 동작입니다.","howToUse":"1) 바벨을 잡고 선다. 2) 무릎을 펴고 허리만 굽혀 내렸다가 일어선다. 3) 반복한다.","targetMuscles":["hamstrings","back"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-romanian-dead","nameKo":"루마니안 데드리프트","nameEn":"Romanian Deadlift","category":"근력-하체","description":"무릎을 살짝만 굽히고 엉덩이를 뒤로 빼며 햄스트링과 엉덩이를 강화하는 동작입니다.","howToUse":"1) 바벨을 잡고 선다. 2) 엉덩이를 뒤로 빼며 내린다. 3) 반복한다.","targetMuscles":["hamstrings","glutes","back"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-bulgarian-split","nameKo":"불가리안 스플릿 스쿼트","nameEn":"Bulgarian Split Squat","category":"근력-하체","description":"뒷발을 벤치에 올리고 한 다리로 스쿼트하는 동작입니다. 덤벨·바벨로 할 수 있습니다.","howToUse":"1) 뒷발을 벤치에 올린다. 2) 앞다리로 스쿼트한다. 3) 반복 후 반대쪽.","targetMuscles":["quadriceps","glutes"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-goblet-squat","nameKo":"고블릿 스쿼트","nameEn":"Goblet Squat","category":"근력-하체","description":"덤벨이나 케틀벨을 가슴 앞에 들고 하는 스쿼트입니다. 하체와 코어에 좋습니다.","howToUse":"1) 무게를 가슴 앞에 든다. 2) 스쿼트했다 일어선다. 3) 반복한다.","targetMuscles":["quadriceps","glutes","abs"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-front-raise","nameKo":"프론트 레이즈","nameEn":"Front Raise","category":"근력-상체","description":"덤벨이나 케이블을 앞으로 들어 올려 어깨 앞쪽을 강화하는 동작입니다.","howToUse":"1) 덤벨을 잡고 선다. 2) 팔을 앞으로 들어 올린다. 3) 반복한다.","targetMuscles":["shoulders"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-lateral-raise","nameKo":"레터럴 레이즈","nameEn":"Lateral Raise","category":"근력-상체","description":"덤벨을 옆으로 들어 올려 어깨 옆쪽(측면 삼두)을 강화하는 동작입니다.","howToUse":"1) 덤벨을 잡고 선다. 2) 팔을 옆으로 들어 올린다. 3) 반복한다.","targetMuscles":["shoulders"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-shrug","nameKo":"슈러그","nameEn":"Shrug","category":"근력-상체","description":"어깨를 으쓱 들어 올려 승모근을 강화하는 동작입니다. 바벨·덤벨·헥스바로 합니다.","howToUse":"1) 바를 잡고 선다. 2) 어깨만 올렸다 내린다. 3) 반복한다.","targetMuscles":["back"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-cable-curl","nameKo":"케이블 컬","nameEn":"Cable Curl","category":"근력-상체","description":"케이블을 당겨 이두근을 강화하는 동작입니다. 전 구간 저항이 유지됩니다.","howToUse":"1) 케이블을 아래에 고정하고 바를 잡는다. 2) 이두로 당겨 올린다. 3) 반복한다.","targetMuscles":["biceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-tricep-extension","nameKo":"트라이셉스 익스텐션","nameEn":"Tricep Extension","category":"근력-상체","description":"덤벨이나 케이블로 팔을 펴 삼두근을 강화하는 동작입니다.","howToUse":"1) 무게를 머리 뒤나 위에 든다. 2) 팔꿈치만 굽혔다 펴며 삼두를 수축한다. 3) 반복한다.","targetMuscles":["triceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-hip-thrust","nameKo":"힙 스러스트","nameEn":"Hip Thrust","category":"근력-하체","description":"등을 벤치에 대고 엉덩이를 밀어 올려 글루트를 강화하는 동작입니다. 바벨·밴드 사용.","howToUse":"1) 등 위쪽을 벤치에 대고 바벨을 엉덩이에 올린다. 2) 엉덩이를 밀어 올린다. 3) 반복한다.","targetMuscles":["glutes","hamstrings"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-glute-bridge","nameKo":"글루트 브릿지","nameEn":"Glute Bridge","category":"근력-하체","description":"누워서 엉덩이를 들어 올려 글루트와 코어를 강화하는 동작입니다.","howToUse":"1) 등을 대고 누워 다리를 굽힌다. 2) 엉덩이를 밀어 올린다. 3) 반복한다.","targetMuscles":["glutes","hamstrings"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-cable-crunch","nameKo":"케이블 크런치","nameEn":"Cable Crunch","category":"코어","description":"케이블을 당겨 복부를 수축하는 크런치입니다. 저항이 일정해 복근에 좋습니다.","howToUse":"1) 로프를 잡고 무릎을 꿇는다. 2) 복부로 접어 당긴다. 3) 반복한다.","targetMuscles":["abs","obliques"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["코어"])},
        {"id":"eq-dead-bug","nameKo":"데드 버그","nameEn":"Dead Bug","category":"코어","description":"등을 대고 누워 팔과 다리를 반대쪽씩 움직이며 코어를 강화하는 동작입니다.","howToUse":"1) 등을 대고 누워 팔·다리를 든다. 2) 한쪽 팔과 반대쪽 다리를 내렸다 든다. 3) 반복한다.","targetMuscles":["abs"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["코어"])},
        {"id":"eq-plank","nameKo":"플랭크","nameEn":"Plank","category":"코어","description":"엎드려 팔꿈치와 발끝으로 버티며 코어를 강화하는 동작입니다.","howToUse":"1) 엎드려 팔꿈치와 발끝으로 지탱한다. 2) 허리가 꺾이지 않게 30초~1분 유지한다.","targetMuscles":["abs","obliques"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["코어"])},
        {"id":"eq-v-up","nameKo":"V업","nameEn":"V-Up","category":"코어","description":"누워서 상체와 다리를 동시에 들어 V자 모양을 만드는 복부 동작입니다.","howToUse":"1) 등을 대고 누워 팔과 다리를 편다. 2) 동시에 들어 올려 V자를 만든다. 3) 반복한다.","targetMuscles":["abs"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["코어"])},
        {"id":"eq-dumbbell-rack","nameKo":"덤벨 랙","nameEn":"Dumbbell Rack","category":"기타","description":"덤벨을 보관·진열하는 랙입니다. 무게별로 꺼내 쓸 수 있습니다.","howToUse":"1) 필요한 무게의 덤벨을 랙에서 꺼낸다. 2) 운동 후 제자리에 둔다.","targetMuscles":[],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["기타"])},
        {"id":"eq-barbell-rack","nameKo":"바벨 랙","nameEn":"Barbell Rack","category":"기타","description":"바벨을 걸어 두는 랙입니다. 스쿼트 랙·파워랙과 함께 쓰입니다.","howToUse":"1) 바벨에 플레이트를 끼운 뒤 랙에 걸어 둔다. 2) 운동 후 제자리에 둔다.","targetMuscles":[],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["기타"])},
        {"id":"eq-weight-bench","nameKo":"웨이트 벤치","nameEn":"Weight Bench","category":"근력-상체","description":"조절 가능한 각도의 벤치로 인클라인·플랫·디클라인 운동에 씁니다.","howToUse":"1) 각도를 조절한 뒤 벤치프레스·플라이 등을 한다. 2) 반복한다.","targetMuscles":["chest","shoulders","triceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-pec-deck-rear","nameKo":"리어 펙덱","nameEn":"Rear Pec Deck","category":"근력-상체","description":"두 팔을 뒤로 벌려 등과 어깨 후면을 강화하는 머신입니다.","howToUse":"1) 시트에 앉아 패드를 뒤로 벌린다. 2) 수축 후 돌아온다. 3) 반복한다.","targetMuscles":["shoulders","back"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-converging-chest","nameKo":"컨버징 체스트","nameEn":"Converging Chest Press","category":"근력-상체","description":"손이 안쪽으로 모이도록 설계된 체스트 프레스 머신입니다. 가슴 안쪽 자극에 좋습니다.","howToUse":"1) 핸들을 잡고 밀어 올린다. 2) 수축을 느끼며 내린다. 3) 반복한다.","targetMuscles":["chest","triceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-sled-push","nameKo":"슬레드 푸시","nameEn":"Sled Push","category":"근력-하체","description":"슬레드를 밀어 하체와 전신 힘을 기르는 동작입니다.","howToUse":"1) 슬레드에 무게를 올린다. 2) 밀어 앞으로 간다. 3) 반복한다.","targetMuscles":["quadriceps","glutes","calves"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-yoke","nameKo":"요크","nameEn":"Yoke","category":"근력-하체","description":"어깨에 얹고 걷는 강력한 하체·코어 기구입니다. 스트롱맨에서 자주 씁니다.","howToUse":"1) 요크를 어깨에 올린다. 2) 걸어 이동한다. 3) 반복한다.","targetMuscles":["quadriceps","glutes","back","abs"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-safety-squat-bar","nameKo":"세이프티 스쿼트 바","nameEn":"Safety Squat Bar","category":"근력-하체","description":"앞쪽에 핸들이 달린 스쿼트 전용 바입니다. 허리·어깨 부담이 적습니다.","howToUse":"1) 바를 등에 올리고 핸들을 잡는다. 2) 스쿼트한다. 3) 반복한다.","targetMuscles":["quadriceps","glutes","back"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-하체"])},
        {"id":"eq-log-bar","nameKo":"로그 바","nameEn":"Log Bar","category":"근력-상체","description":"통 모양의 바로 오버헤드 프레스·클린 등에 씁니다.","howToUse":"1) 바를 들어 올려 가슴에 받친다. 2) 위로 밀어 올린다. 3) 반복한다.","targetMuscles":["shoulders","triceps","back"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-wrist-roller","nameKo":"손목 롤러","nameEn":"Wrist Roller","category":"기타","description":"로프를 감았다 풀며 전완을 강화하는 도구입니다.","howToUse":"1) 바를 잡고 로프를 감았다 풀었다 반복한다.","targetMuscles":[],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["기타"])},
        {"id":"eq-resistance-tube","nameKo":"레지스턴스 튜브","nameEn":"Resistance Tube","category":"근력-상체","description":"튜브 형태의 저항 도구로 푸시·풀 동작에 씁니다. 휴대가 편합니다.","howToUse":"1) 튜브를 밟거나 고정하고 당기거나 밀어낸다. 2) 반복한다.","targetMuscles":["chest","back","shoulders","biceps","triceps"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["근력-상체"])},
        {"id":"eq-bosu-squat","nameKo":"보수 스쿼트","nameEn":"BOSU Squat","category":"코어","description":"보수볼 위에서 스쿼트하며 균형과 코어를 강화하는 동작입니다.","howToUse":"1) 보수 위에 선다. 2) 스쿼트했다 일어선다. 3) 반복한다.","targetMuscles":["quadriceps","glutes","abs"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["코어"])},
        {"id":"eq-slide-board","nameKo":"슬라이드 보드","nameEn":"Slide Board","category":"유산소","description":"미끄럼판 위에서 옆으로 미끄러지며 하체와 심폐를 쓰는 도구입니다.","howToUse":"1) 슬라이드 위에 서서 양발로 미끄러진다. 2) 반복한다.","targetMuscles":["quadriceps","glutes"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["유산소"])},
        {"id":"eq-ankle-weight","nameKo":"발목 웨이트","nameEn":"Ankle Weight","category":"기타","description":"발목에 차고 레그 레이즈·힙 어덕션 등에 저항을 주는 도구입니다.","howToUse":"1) 발목에 차고 다리를 들어 올리거나 벌린다. 2) 반복한다.","targetMuscles":["quadriceps","glutes","hamstrings"],"imageUrl":UNSPLASH_BASE.format(id=IMAGES["기타"])},
    ]

    data.extend(extra)

    with open("data/equipment.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"Done: {len(data)} equipment, images set to Unsplash")

if __name__ == "__main__":
    main()
