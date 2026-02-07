# 배포 및 핸드폰 앱(PWA) 사용 방법

이 프로젝트는 **PWA(Progressive Web App)** 로 구성되어 있어, 웹에 배포한 뒤 **휴대폰에서 '홈 화면에 추가'** 하면 앱처럼 사용할 수 있습니다.

---

## 1. 배포 (웹에 올리기)

아래 중 하나로 **HTTPS** 가능한 곳에 올리면 됩니다.

### GitHub Pages
1. GitHub에 저장소 생성 후 이 프로젝트 푸시
2. Settings → Pages → Source: **Deploy from a branch**
3. Branch: `main` (또는 사용 중인 브랜치), 폴더: **/ (root)** 선택 후 Save
4. 잠시 후 `https://<사용자명>.github.io/<저장소명>/` 에서 접속

### Netlify
1. [netlify.com](https://netlify.com) 가입 후 **Add new site → Deploy manually**
2. 프로젝트 폴더 전체를 드래그 앤 드롭 (또는 Git 연결)
3. Publish directory: 비워 두거나 `.` → Deploy
4. 부여된 URL로 접속 (예: `https://random-name.netlify.app`)

### Vercel
1. [vercel.com](https://vercel.com) 가입 후 **Import** 에서 Git 저장소 연결 또는 폴더 업로드
2. Framework Preset: **Other** → Deploy
3. 부여된 URL로 접속

### 직접 서버
- `index.html` 이 루트에 오도록 프로젝트 전체를 웹 서버 문서 루트에 복사
- Nginx/Apache 등에서 해당 폴더를 정적 파일로 서빙
- **반드시 HTTPS** 로 서비스 (PWA 서비스 워커는 HTTPS 또는 localhost에서만 동작)

---

## 2. 핸드폰에서 앱처럼 설치·사용

1. **휴대폰 브라우저** (Chrome, Safari 등)에서 배포된 **HTTPS 주소**로 접속
2. **Android (Chrome)**  
   - 주소창 옆 메뉴(⋮) → **"앱 설치"** 또는 **"홈 화면에 추가"**  
   - 또는 브라우저 상단에 뜨는 **"Gym Total 설치"** 배너 선택
3. **iPhone (Safari)**  
   - 하단 **공유** 버튼(□↑) → **"홈 화면에 추가"** → 추가
4. 설치 후 **홈 화면의 Gym Total 아이콘**을 탭하면 **전체 화면 앱**처럼 실행됩니다.

---

## 3. 주의사항

- **HTTPS 필수**: `http://` 로만 열면 서비스 워커가 등록되지 않아 오프라인/캐시 기능이 동작하지 않을 수 있습니다.
- **경로**: GitHub Pages에서 `/<저장소명>/` 처럼 하위 경로로 배포한 경우, `manifest.webmanifest` 의 `start_url` 과 `sw.js` 의 scope를 해당 경로에 맞게 수정해야 할 수 있습니다. (예: `start_url: "/저장소명/"`)

---

## 4. 아이콘 변경

- `icons/icon-192.png`, `icons/icon-512.png` 를 원하는 이미지로 교체하면 됩니다.
- 또는 `scripts/generate-pwa-icons.py` 를 수정한 뒤 다시 실행해 PNG를 생성할 수 있습니다. (Pillow 필요: `pip install Pillow`)
