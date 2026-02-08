/**
 * 운동 종합 프로그램 - 앱 로직
 * 기본정보, 프로그램, 오늘 운동, 기록, 성과
 */

const USER_ID = 'default';
const STORAGE_KEYS = {
  profile: 'gym_total_profile',
  programProgress: 'gym_total_program_progress',
  userLogs: 'gym_total_user_logs',
};

let exercisesMap = {};
let programData = null;
let programsList = [];
let equipmentList = [];
let equipmentMap = {};
let musclesMap = {};

// ---------- 기구 간단 아이콘 (라인 스타일) ----------
const EQUIPMENT_ICONS = {
  'eq-treadmill': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><rect x="4" y="14" width="24" height="6" rx="1"/><path d="M8 20h16"/><circle cx="8" cy="24" r="2"/><circle cx="24" cy="24" r="2"/></svg>',
  'eq-leg-press': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="6" y="4" width="20" height="12" rx="1"/><path d="M10 16v8 M22 16v8"/><rect x="8" y="22" width="6" height="4" rx="1"/><rect x="18" y="22" width="6" height="4" rx="1"/></svg>',
  'eq-leg-curl': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><ellipse cx="16" cy="10" rx="10" ry="4"/><path d="M6 14v10 M26 14v10"/><path d="M8 24l4-6 4 2 4-4 4 8"/></svg>',
  'eq-lat-pulldown': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M16 4v24"/><path d="M10 8l6-4 6 4"/><rect x="14" y="12" width="4" height="14" rx="1"/><path d="M8 26h16"/></svg>',
  'eq-chest-press': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="12" width="28" height="8" rx="1"/><path d="M8 16h16"/><circle cx="8" cy="16" r="2"/><circle cx="24" cy="16" r="2"/></svg>',
  'eq-smith-machine': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M16 4v24"/><path d="M12 4h8 M12 28h8"/><rect x="14" y="10" width="4" height="12" rx="1"/><circle cx="16" cy="8" r="2"/></svg>',
  'eq-cable-machine': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="4" y="4" width="24" height="24" rx="2"/><circle cx="16" cy="10" r="2"/><path d="M16 12v8 M16 20l-4 4 M16 20l4 4"/></svg>',
  'eq-rowing-machine': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 20h24"/><path d="M8 16v-4l6 4 6-4v4"/><circle cx="16" cy="24" r="2"/></svg>',
  'eq-dumbbell': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M6 16h20"/><rect x="4" y="12" width="4" height="8" rx="1"/><rect x="24" y="12" width="4" height="8" rx="1"/><rect x="12" y="14" width="8" height="4" rx="1"/></svg>',
  'eq-kettlebell': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M16 6v4"/><path d="M12 10a4 4 0 018 0"/><path d="M10 14h12l-2 10H12z"/><path d="M14 24v2 M18 24v2"/></svg>',
  'eq-leg-extension': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="6" y="6" width="20" height="10" rx="1"/><path d="M10 16v8 M22 16v8"/><path d="M12 24l4-6 4 2 4-4"/></svg>',
  'eq-pec-deck': '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="16" cy="16" r="6"/><path d="M10 16h12"/><path d="M8 10l4 6 4-6 M20 10l4 6 4-6"/></svg>',
};
function getEquipmentIconHtml(equipmentId) {
  const svg = EQUIPMENT_ICONS[equipmentId] || '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="16" cy="16" r="6"/><path d="M8 16h16 M16 8v16"/></svg>';
  return `<span class="equipment-icon" aria-hidden="true">${svg}</span>`;
}

// ---------- 데이터 로드 ----------
async function loadEquipment() {
  const res = await fetch('data/equipment.json');
  equipmentList = await res.json();
  equipmentMap = Object.fromEntries(equipmentList.map((e) => [e.id, e]));
  return equipmentList;
}

async function loadMuscles() {
  const res = await fetch('data/muscles.json');
  const list = await res.json();
  musclesMap = Object.fromEntries(list.map((m) => [m.id, m]));
  return list;
}

async function loadExercises() {
  const res = await fetch('data/exercises.json');
  const list = await res.json();
  exercisesMap = Object.fromEntries(list.map((e) => [e.id, e]));
  return list;
}

async function loadProgramsList() {
  const res = await fetch('data/programs-list.json?t=' + Date.now());
  programsList = await res.json();
  return programsList;
}

async function loadProgram(programId) {
  const res = await fetch(`data/programs/${programId}.json`);
  programData = await res.json();
  return programData;
}

function getProfile() {
  const raw = localStorage.getItem(STORAGE_KEYS.profile);
  return raw ? JSON.parse(raw) : null;
}

function saveProfile(data) {
  const now = new Date().toISOString();
  const prev = getProfile();
  const profile = {
    userId: USER_ID,
    name: data.name?.trim() || prev?.name || '',
    heightCm: Number(data.heightCm) || prev?.heightCm || null,
    weightKg: Number(data.weightKg) || prev?.weightKg || null,
    age: data.age !== '' ? Number(data.age) : (prev?.age ?? null),
    gender: data.gender || prev?.gender || null,
    createdAt: prev?.createdAt || now,
    updatedAt: now,
  };
  localStorage.setItem(STORAGE_KEYS.profile, JSON.stringify(profile));
  return profile;
}

function getProgramProgress() {
  const raw = localStorage.getItem(STORAGE_KEYS.programProgress);
  return raw ? JSON.parse(raw) : null;
}

const DIFFICULTY_LABELS = { beginner: '초급', intermediate: '중급', advanced: '고급' };

function startProgram(programId, program, difficulty = 'beginner') {
  const profile = getProfile();
  const progress = {
    programId,
    difficulty,
    startDate: new Date().toISOString().slice(0, 10),
    currentDay: 1,
    programStartWeight: profile?.weightKg ?? null,
  };
  localStorage.setItem(STORAGE_KEYS.programProgress, JSON.stringify(progress));
  return progress;
}

/** 진행 중인 난이도에 맞는 일정(days) 반환 */
function getDaysForProgress(programData, progress) {
  if (!programData || !progress) return [];
  const d = progress.difficulty || 'beginner';
  if (d === 'intermediate' && programData.daysByDifficulty?.intermediate) return programData.daysByDifficulty.intermediate;
  if (d === 'advanced' && programData.daysByDifficulty?.advanced) return programData.daysByDifficulty.advanced;
  return programData.days || [];
}

function advanceProgramProgress() {
  const progress = getProgramProgress();
  if (!progress || progress.currentDay >= 30) return progress;
  progress.currentDay += 1;
  localStorage.setItem(STORAGE_KEYS.programProgress, JSON.stringify(progress));
  return progress;
}

function clearProgramProgress() {
  localStorage.removeItem(STORAGE_KEYS.programProgress);
}

function getUserLogs() {
  const raw = localStorage.getItem(STORAGE_KEYS.userLogs);
  return raw ? JSON.parse(raw) : [];
}

function saveUserLog(log) {
  const logs = getUserLogs();
  const idx = logs.findIndex((l) => l.programId === log.programId && l.day === log.day);
  const newLog = { ...log, userId: USER_ID };
  if (idx >= 0) logs[idx] = newLog;
  else logs.push(newLog);
  localStorage.setItem(STORAGE_KEYS.userLogs, JSON.stringify(logs));
  return newLog;
}

function getLogForDay(programId, day) {
  return getUserLogs().find((l) => l.programId === programId && l.day === day);
}

/** 해당 프로그램 기록 중 가장 최근 측정 체중 반환 (성과용) */
function getLatestWeightFromLogs(programId) {
  const logs = getUserLogs()
    .filter((l) => l.programId === programId && l.weightKg != null)
    .sort((a, b) => (b.day - a.day) || (b.date?.localeCompare?.(a.date) ?? 0));
  return logs[0]?.weightKg ?? null;
}

// ---------- 성과 계산 ----------
function calculateScore(programId) {
  const logs = getUserLogs().filter((l) => l.programId === programId);
  const completedDays = logs.filter((l) => l.completed).length;
  const completionRate = Math.min(100, (completedDays / 30) * 100);
  let score = completionRate * 0.8;
  const progress = getProgramProgress();
  const latestWeight = getLatestWeightFromLogs(programId) ?? getProfile()?.weightKg ?? null;
  if (progress?.programId === programId && progress.programStartWeight != null && latestWeight != null) {
    const lost = progress.programStartWeight - latestWeight;
    if (lost > 0) score += Math.min(20, lost * 2);
  }
  score = Math.min(100, Math.round(score));
  let grade = 'C';
  if (score >= 90) grade = 'S';
  else if (score >= 75) grade = 'A';
  else if (score >= 60) grade = 'B';
  return {
    completedDays,
    completionRate,
    score,
    grade,
    calculatedAt: new Date().toISOString(),
  };
}

// ---------- UI: 기본정보 ----------
function renderProfileSection() {
  const profile = getProfile();
  const section = document.getElementById('section-profile');
  section.innerHTML = `
    <h1>기본정보</h1>
    <p class="text-muted">성과 측정을 위해 최초 1회 입력해 주세요. 체중은 수시로 수정 가능합니다.</p>
    <form id="form-profile" class="mt-2">
      <div class="form-group">
        <label for="profile-name">이름</label>
        <input type="text" id="profile-name" name="name" value="${profile?.name ?? ''}" placeholder="이름" />
      </div>
      <div class="form-group">
        <label for="profile-heightCm">키 (cm)</label>
        <input type="number" id="profile-heightCm" name="heightCm" value="${profile?.heightCm ?? ''}" placeholder="170" min="100" max="250" step="1" />
      </div>
      <div class="form-group">
        <label for="profile-weightKg">체중 (kg)</label>
        <input type="number" id="profile-weightKg" name="weightKg" value="${profile?.weightKg ?? ''}" placeholder="70" min="30" max="300" step="0.1" />
      </div>
      <div class="form-group">
        <label for="profile-age">나이 (선택)</label>
        <input type="number" id="profile-age" name="age" value="${profile?.age ?? ''}" placeholder="30" min="10" max="120" />
      </div>
      <div class="form-group">
        <label for="profile-gender">성별 (선택)</label>
        <select id="profile-gender" name="gender">
          <option value="">선택</option>
          <option value="male" ${profile?.gender === 'male' ? 'selected' : ''}>남</option>
          <option value="female" ${profile?.gender === 'female' ? 'selected' : ''}>여</option>
        </select>
      </div>
      <button type="submit" class="btn">저장</button>
    </form>
  `;
  document.getElementById('form-profile').addEventListener('submit', (e) => {
    e.preventDefault();
    const form = e.target;
    const data = Object.fromEntries(new FormData(form));
    saveProfile(data);
    alert('저장되었습니다.');
    renderProfileSection();
  });
}

// ---------- UI: 프로그램 ----------
function renderProgramSection() {
  const progress = getProgramProgress();
  const section = document.getElementById('section-program');
  if (!programsList.length) {
    section.innerHTML = '<p class="text-muted">프로그램 목록을 불러오는 중...</p>';
    return;
  }
  const currentId = progress ? progress.programId : (programData?.program?.id || programsList[0].id);
  const program = programData?.program?.id === currentId ? programData.program : null;
  const hasStarted = progress && progress.programId === currentId;

  const options = programsList.map((p) => `<option value="${p.id}" ${p.id === currentId ? 'selected' : ''}>${p.nameKo}</option>`).join('');

  section.innerHTML = `
    <h1>내 프로그램</h1>
    <p class="text-muted">강화하고 싶은 부위별 30일 프로그램을 고른 뒤 시작하세요.</p>
    <div class="form-group mt-2">
      <label for="program-select">프로그램 선택</label>
      <select id="program-select" class="search-category" style="max-width:100%;" ${hasStarted ? 'disabled' : ''}>
        ${options}
      </select>
      <p class="text-muted" style="font-size:0.85rem; margin-top:0.25rem;">▼ 클릭하면 뱃살·하체·등·가슴·어깨·팔·유산소·전신 등 ${programsList.length}가지 프로그램을 고를 수 있습니다.</p>
      ${hasStarted ? '<p class="text-muted" style="font-size:0.85rem; margin-top:0.25rem;">진행 중에는 풀다운이 잠깁니다. <button type="button" class="btn btn-link" id="btn-change-program" style="padding:0; font-size:0.85rem;">다른 프로그램으로 변경</button> 하면 진행이 초기화되고 다시 고를 수 있습니다.</p>' : ''}
    </div>
    <div id="program-detail-card" class="card mt-2">
      ${program ? `
        <div class="equipment-name">${program.nameKo}</div>
        <p class="text-muted">${program.description}</p>
        <p class="text-muted">난이도: ${hasStarted ? DIFFICULTY_LABELS[progress.difficulty] || progress.difficulty : '초급 · 중급 · 고급 선택'} · ${program.totalDays}일</p>
        ${hasStarted ? `
          <p><strong>Day ${progress.currentDay} / ${program.totalDays}</strong></p>
          <p class="text-muted">시작일: ${progress.startDate}</p>
          <button type="button" class="btn btn-outline mt-1" id="btn-change-program-card">다른 프로그램으로 변경</button>
        ` : `
          <div class="form-group mt-1">
            <label class="text-muted" style="font-size:0.9rem;">난이도 선택</label>
            <div class="difficulty-options mt-1">
              <label class="difficulty-option"><input type="radio" name="program-difficulty" value="beginner" checked /> 초급</label>
              <label class="difficulty-option"><input type="radio" name="program-difficulty" value="intermediate" /> 중급</label>
              <label class="difficulty-option"><input type="radio" name="program-difficulty" value="advanced" /> 고급</label>
            </div>
          </div>
          <p class="alert alert-info mt-1">기본정보를 먼저 입력한 뒤 시작하세요.</p>
          <button type="button" class="btn" id="btn-start-program">시작하기</button>
        `}
      ` : '<p class="text-muted">프로그램을 선택하면 설명이 표시됩니다.</p>'}
    </div>
  `;

  const selectEl = document.getElementById('program-select');
  selectEl.addEventListener('change', async () => {
    const id = selectEl.value;
    await loadProgram(id);
    renderProgramSection();
  });

  const btn = document.getElementById('btn-start-program');
  if (btn) {
    btn.addEventListener('click', async () => {
      if (!getProfile()?.name) {
        alert('먼저 기본정보에서 이름을 입력해 주세요.');
        showSection('profile');
        return;
      }
      const id = document.getElementById('program-select').value;
      const difficultyRadio = document.querySelector('input[name="program-difficulty"]:checked');
      const difficulty = difficultyRadio ? difficultyRadio.value : 'beginner';
      await loadProgram(id);
      startProgram(programData.program.id, programData.program, difficulty);
      renderProgramSection();
      renderTodaySection();
      renderLogSection();
      renderScoreSection();
      showSection('program');
    });
  }

  const changeProgramHandler = async () => {
    if (!confirm('현재 프로그램 진행이 초기화됩니다. 다른 프로그램을 선택할까요?')) return;
    clearProgramProgress();
    await loadProgram(programsList[0]?.id || 'prog-belly-30');
    renderProgramSection();
    renderTodaySection();
    renderLogSection();
    renderScoreSection();
  };
  document.querySelectorAll('#btn-change-program, #btn-change-program-card').forEach((el) => {
    el.addEventListener('click', changeProgramHandler);
  });
}

// ---------- UI: 오늘 운동 ----------
function renderTodaySection() {
  const progress = getProgramProgress();
  const section = document.getElementById('section-today');
  if (!programData || !progress || progress.programId !== programData.program.id) {
    section.innerHTML = '<p class="text-muted">프로그램을 시작하면 오늘 할 운동이 여기 표시됩니다.</p>';
    return;
  }
  const days = getDaysForProgress(programData, progress);
  const dayPlan = days.find((d) => d.day === progress.currentDay);
  if (!dayPlan) {
    section.innerHTML = '<p class="text-muted">오늘 할 계획이 없습니다. (30일 완료!)</p>';
    return;
  }

  const list = dayPlan.exercises
    .map((ex) => {
      const info = exercisesMap[ex.exerciseId];
      const name = info?.nameKo || ex.exerciseId;
      const plan =
        ex.durationSec > 0
          ? `${ex.sets}세트 · ${Math.round(ex.durationSec / 60)}분`
          : `${ex.sets}세트 · ${ex.reps}회`;
      const eqId = info?.equipmentId;
      const iconHtml = getEquipmentIconHtml(eqId);
      const eq = eqId ? equipmentMap[eqId] : null;
      const altNames = eq?.alternatives?.length ? eq.alternatives.map((id) => equipmentMap[id]?.nameKo || id).filter(Boolean).join(', ') : '';
      const altHtml = altNames ? `<div class="text-muted" style="font-size:0.85rem; margin-top:0.2rem;">이 기구 없으면: ${altNames}</div>` : '';
      return `<div class="exercise-item">${iconHtml}<div><span class="name">${name}</span><div class="plan">${plan}</div>${altHtml}</div></div>`;
    })
    .join('');

  section.innerHTML = `
    <h1>오늘 할 운동 (Day ${progress.currentDay})</h1>
    <p class="text-muted">${progress.startDate} 시작 · 오늘은 Day ${progress.currentDay}입니다.</p>
    <div class="mt-2">${list}</div>
    <p class="mt-2"><a href="#" class="btn btn-secondary" data-section="log">기록 입력하기</a></p>
  `;
  section.querySelector('[data-section="log"]').addEventListener('click', (e) => {
    e.preventDefault();
    showSection('log');
  });
}

// ---------- UI: 기록 ----------
function renderLogSection() {
  const progress = getProgramProgress();
  const section = document.getElementById('section-log');
  if (!programData || !progress || progress.programId !== programData.program.id) {
    section.innerHTML = '<p class="text-muted">진행 중인 프로그램이 없습니다.</p>';
    return;
  }
  const days = getDaysForProgress(programData, progress);
  const dayPlan = days.find((d) => d.day === progress.currentDay);
  if (!dayPlan) {
    section.innerHTML = '<p class="text-muted">기록할 Day가 없습니다.</p>';
    return;
  }
  const existing = getLogForDay(progress.programId, progress.currentDay);
  const today = new Date().toISOString().slice(0, 10);

  const rows = dayPlan.exercises.map((ex, idx) => {
    const info = exercisesMap[ex.exerciseId];
    const name = info?.nameKo || ex.exerciseId;
    const isCardio = ex.durationSec > 0;
    const saved = existing?.exercises?.[idx];
    const eqId = info?.equipmentId;
    const iconHtml = getEquipmentIconHtml(eqId);
    const eq = eqId ? equipmentMap[eqId] : null;
    const altNames = eq?.alternatives?.length ? eq.alternatives.map((id) => equipmentMap[id]?.nameKo || id).filter(Boolean).join(', ') : '';
    const altHtml = altNames ? `<div class="text-muted" style="font-size:0.85rem; margin-top:0.2rem;">이 기구 없으면: ${altNames}</div>` : '';
    return `
      <div class="exercise-item">
        ${iconHtml}
        <div>
        <div class="name">${name}</div>
        <div class="plan">계획: ${isCardio ? ex.durationSec / 60 + '분' : ex.sets + '세트 ' + ex.reps + '회'}</div>
        ${altHtml}
        <div class="log-row mt-1">
          ${isCardio ? `
            <label>실제 시간(분)</label>
            <input type="number" data-idx="${idx}" data-type="duration" value="${saved?.durationSec ? saved.durationSec / 60 : ''}" placeholder="분" min="0" step="1" />
          ` : `
            <label>세트</label>
            <input type="number" data-idx="${idx}" data-type="sets" value="${saved?.setsDone ?? ''}" placeholder="${ex.sets}" min="0" />
            <input type="text" data-idx="${idx}" data-type="reps" value="${saved?.repsDone ?? ''}" placeholder="${ex.reps} (예: 10,10,8)" />
          `}
        </div>
        </div>
      </div>
    `;
  });

  const weightValue = existing?.weightKg != null ? existing.weightKg : '';
  section.innerHTML = `
    <h1>오늘 기록 (Day ${progress.currentDay})</h1>
    <p class="text-muted">날짜: ${today}</p>
    <form id="form-log">
      <div class="form-group">
        <label><input type="checkbox" id="log-completed" name="completed" ${existing?.completed ? 'checked' : ''} /> 오늘 계획 완료</label>
      </div>
      <div class="form-group">
        <label for="log-weight">측정 체중 (kg)</label>
        <input type="number" id="log-weight" name="weightKg" value="${weightValue}" placeholder="예: 70.5" min="20" max="300" step="0.1" />
        <span class="text-muted" style="font-size:0.85rem;">입력한 체중은 성과 화면에 반영됩니다.</span>
      </div>
      ${rows.join('')}
      <input type="hidden" name="programId" value="${progress.programId}" />
      <input type="hidden" name="day" value="${progress.currentDay}" />
      <input type="hidden" name="date" value="${today}" />
      <button type="submit" class="btn mt-2">저장</button>
    </form>
  `;

  document.getElementById('form-log').addEventListener('submit', (e) => {
    e.preventDefault();
    const form = e.target;
    const completedCheck = form.querySelector('#log-completed');
    const completed = completedCheck ? completedCheck.checked : false;
    const programId = form.programId.value;
    const day = Number(form.day.value);
    const date = form.date.value;
    const exerciseInputs = form.querySelectorAll('[data-idx]');
    const exercises = dayPlan.exercises.map((ex, idx) => {
      const setsIn = form.querySelector(`[data-idx="${idx}"][data-type="sets"]`);
      const repsIn = form.querySelector(`[data-idx="${idx}"][data-type="reps"]`);
      const durationIn = form.querySelector(`[data-idx="${idx}"][data-type="duration"]`);
      return {
        exerciseId: ex.exerciseId,
        setsDone: setsIn ? Number(setsIn.value) || 0 : 0,
        repsDone: repsIn ? repsIn.value.trim() : '',
        durationSec: durationIn ? Number(durationIn.value) * 60 || 0 : 0,
      };
    });
    const weightInput = form.querySelector('[name="weightKg"]');
    const weightKg = weightInput && weightInput.value.trim() !== '' ? Number(weightInput.value) : null;
    const log = {
      id: `log-${programId}-${day}-${date}`,
      programId,
      day,
      date,
      completed,
      exercises,
      weightKg: weightKg != null && !Number.isNaN(weightKg) ? weightKg : undefined,
    };
    saveUserLog(log);
    if (completed && day <= 30) {
      advanceProgramProgress();
    }
    alert('저장되었습니다.');
    renderProgramSection();
    renderTodaySection();
    renderLogSection();
    renderScoreSection();
  });
}

// ---------- UI: 기구 백과 ----------
function filterEquipment(searchText, category) {
  const q = (searchText || '').trim().toLowerCase();
  return equipmentList.filter((eq) => {
    const muscleNames = (eq.targetMuscles || [])
      .map((id) => musclesMap[id]?.nameKo || '')
      .filter(Boolean)
      .join(' ');
    const matchSearch =
      !q ||
      (eq.nameKo && eq.nameKo.toLowerCase().includes(q)) ||
      (eq.nameEn && eq.nameEn.toLowerCase().includes(q)) ||
      (eq.category && eq.category.toLowerCase().includes(q)) ||
      (eq.description && eq.description.toLowerCase().includes(q)) ||
      (muscleNames && muscleNames.toLowerCase().includes(q));
    const matchCategory = !category || category === 'all' || eq.category === category;
    return matchSearch && matchCategory;
  });
}

function renderEquipmentList(list) {
  const container = document.getElementById('equipment-list-content');
  if (!container) return;
  if (!list.length) {
    container.innerHTML = '<p class="text-muted">검색 결과가 없습니다.</p>';
    return;
  }
  const listHtml = list
    .map((eq) => {
      const muscleNames = (eq.targetMuscles || [])
        .map((id) => musclesMap[id]?.nameKo || id)
        .join(', ');
      const iconHtml = getEquipmentIconHtml(eq.id);
      return `
        <div class="card equipment-card" data-id="${eq.id}">
          <div class="equipment-name">${iconHtml}${eq.nameKo}${eq.nameEn ? ` <span class="text-muted">(${eq.nameEn})</span>` : ''}</div>
          <p class="text-muted" style="margin:0.25rem 0;">분류: ${eq.category}</p>
          <p style="margin:0.5rem 0; font-size:0.95rem;">${eq.description}</p>
          <details class="mt-1">
            <summary>사용 방법</summary>
            <div class="how-to-use">${eq.howToUse.replace(/\n/g, '<br />')}</div>
          </details>
          <p class="text-muted mt-1" style="font-size:0.9rem;"><strong>강화 근육:</strong> ${muscleNames || '-'}</p>
        </div>
      `;
    })
    .join('');
  container.innerHTML = listHtml;
}

function renderEquipmentSection() {
  const section = document.getElementById('section-equipment');
  if (!equipmentList.length) {
    section.innerHTML = '<p class="text-muted">기구 데이터를 불러오는 중...</p>';
    return;
  }
  const categories = ['all', ...new Set(equipmentList.map((eq) => eq.category).filter(Boolean))];
  const categoryOptions = categories
    .map((c) => `<option value="${c}">${c === 'all' ? '전체' : c}</option>`)
    .join('');
  section.innerHTML = `
    <h1>기구 백과</h1>
    <p class="text-muted">헬스장 기구 설명, 사용 방법, 강화되는 근육을 확인할 수 있습니다. (${equipmentList.length}개)</p>
    <div class="equipment-search mt-2">
      <input type="text" id="equipment-search-input" class="search-input" placeholder="기구 이름·분류·설명·강화 근육(예: 이두근, 복근)으로 검색..." />
      <select id="equipment-category" class="search-category">
        ${categoryOptions}
      </select>
    </div>
    <div id="equipment-list-content" class="equipment-list mt-2"></div>
  `;
  const searchInput = document.getElementById('equipment-search-input');
  const categorySelect = document.getElementById('equipment-category');
  const applyFilter = () => {
    const list = filterEquipment(searchInput.value, categorySelect.value);
    renderEquipmentList(list);
  };
  searchInput.addEventListener('input', applyFilter);
  searchInput.addEventListener('keyup', applyFilter);
  categorySelect.addEventListener('change', applyFilter);
  applyFilter();
}

// ---------- UI: 성과 ----------
function renderScoreSection() {
  const progress = getProgramProgress();
  const section = document.getElementById('section-score');
  if (!progress) {
    section.innerHTML = '<p class="text-muted">진행 중인 프로그램이 없습니다. 프로그램을 시작하면 성과가 여기 표시됩니다.</p>';
    return;
  }
  const scoreResult = calculateScore(progress.programId);
  const profile = getProfile();

  const latestWeight = getLatestWeightFromLogs(progress.programId) ?? profile?.weightKg ?? null;
  let weightHtml = '';
  if (progress.programStartWeight != null && latestWeight != null) {
    const diff = latestWeight - progress.programStartWeight;
    const diffStr = diff > 0 ? `+${diff.toFixed(1)}` : diff.toFixed(1);
    const sourceLabel = getLatestWeightFromLogs(progress.programId) != null ? '최근 기록 체중' : '기본정보 체중';
    weightHtml = `
      <div class="weight-compare">
        시작 체중: <strong>${progress.programStartWeight} kg</strong><br />
        ${sourceLabel}: <strong>${latestWeight} kg</strong><br />
        변화: ${diffStr} kg
      </div>
    `;
  }

  section.innerHTML = `
    <h1>성과</h1>
    <p class="text-muted">${programData?.program?.nameKo ?? progress.programId} 기준</p>
    <div class="score-box">
      <div class="big">${scoreResult.score}</div>
      <div class="label">종합 점수 (100점 만점)</div>
      <div class="grade">등급 ${scoreResult.grade}</div>
      <div class="label mt-1">완료 ${scoreResult.completedDays}일 / 30일 (${scoreResult.completionRate.toFixed(0)}%)</div>
      ${weightHtml}
    </div>
  `;
}

// ---------- 네비게이션 ----------
function showSection(id) {
  document.querySelectorAll('.section').forEach((el) => el.classList.remove('active'));
  document.querySelectorAll('.nav a').forEach((a) => a.classList.remove('active'));
  const section = document.getElementById(`section-${id}`);
  const link = document.querySelector(`.nav a[data-section="${id}"]`);
  if (section) section.classList.add('active');
  if (link) link.classList.add('active');
}

function initNav() {
  document.querySelectorAll('.nav a[data-section]').forEach((a) => {
    a.addEventListener('click', (e) => {
      e.preventDefault();
      showSection(a.getAttribute('data-section'));
    });
  });
}

// ---------- 앱 초기화 ----------
async function init() {
  await Promise.all([loadExercises(), loadEquipment(), loadMuscles(), loadProgramsList()]);
  const progress = getProgramProgress();
  if (progress) {
    await loadProgram(progress.programId);
  } else {
    await loadProgram(programsList[0]?.id || 'prog-belly-30');
  }

  renderProfileSection();
  renderProgramSection();
  renderEquipmentSection();
  renderTodaySection();
  renderLogSection();
  renderScoreSection();

  initNav();

  const profile = getProfile();
  if (!profile?.name) {
    showSection('profile');
  } else {
    showSection('program');
  }

  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('sw.js', { scope: './' }).catch(() => {});
  }
}

document.addEventListener('DOMContentLoaded', init);
