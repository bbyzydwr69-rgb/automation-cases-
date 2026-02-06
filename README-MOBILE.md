# 📱 모바일에서 실행하기 (Pythonista)

## 🎯 Pythonista 설치 및 실행

### 1단계: Pythonista 설치
- App Store에서 "Pythonista 3" 검색 후 설치
- 가격: 약 $9.99 (한 번 구매)

### 2단계: 파일 업로드
**방법 A: iCloud Drive 사용**
1. 압축 해제한 `ai-prompt-platform` 폴더를 iCloud Drive에 업로드
2. Pythonista 앱 열기
3. 우측 상단 폴더 아이콘 → iCloud 탭
4. `ai-prompt-platform` 폴더 찾기

**방법 B: Pythonista 직접 업로드**
1. Pythonista 앱 열기
2. 우측 상단 ⊕ 버튼 → "Import Files"
3. 파일 선택하여 업로드

### 3단계: 서버 실행
1. `server.py` 파일 열기
2. 우측 상단 ▶️ 버튼 클릭
3. 콘솔에 주소 표시됨:
   ```
   http://localhost:8080
   http://192.168.x.x:8080  ← 이 주소 복사
   ```

### 4단계: 브라우저에서 접속
1. Safari 또는 Chrome 열기
2. 주소창에 `http://localhost:8080` 입력
3. 완료! 🎉

---

## 🔧 다른 방법들

### 방법 1: Python 내장 서버 (macOS/Linux)
```bash
cd ai-prompt-platform
python3 -m http.server 8080
```
브라우저: `http://localhost:8080`

### 방법 2: VS Code Live Server (추천)
1. VS Code 설치
2. Live Server 확장 설치
3. `index.html` 우클릭 → "Open with Live Server"

### 방법 3: Node.js serve
```bash
npx serve ai-prompt-platform
```

---

## 📱 모바일 기능 테스트

**토글 버튼:**
- 왼쪽 ☰ 버튼: 케이스 목록
- 오른쪽 📄 버튼: 학습 자료

**제스처:**
- 오버레이 탭: 패널 닫기
- ESC 키: 패널 닫기
- 스와이프: 부드러운 스크롤

**반응형 확인:**
- 세로/가로 모드 전환 테스트
- 다양한 화면 크기 테스트

---

## ❓ 문제 해결

### "파일을 찾을 수 없습니다" 오류
→ `server.py`가 `index.html`과 같은 폴더에 있는지 확인

### 포트 8080 사용 중
→ `server.py` 열고 `PORT = 8080`을 다른 번호로 변경 (예: 8888)

### 모바일에서 접속 안 됨
→ 같은 Wi-Fi 네트워크에 연결되어 있는지 확인

### 토글 버튼 안 보임
→ 브라우저 너비를 768px 이하로 줄이거나 모바일 디바이스 사용

---

## 💡 팁

1. **iOS Safari 전체화면**: 주소창 숨기려면 아래로 스크롤
2. **홈 화면 추가**: Safari 공유 버튼 → "홈 화면에 추가"
3. **빠른 테스트**: Chrome DevTools (F12) → 디바이스 모드 (Ctrl+Shift+M)
4. **성능 최적화**: Wi-Fi 환경에서 테스트 권장

---

## 🎓 학습 가이드

**첫 사용자:**
1. 케이스 1 (사무직) 선택
2. 대화 읽기
3. 우측 "설명서" 탭 확인
4. "프롬프트 30개" 복사 기능 활용

**고급 사용자:**
- JSON 파일 수정해서 커스터마이징
- 새 케이스 추가
- 테마 색상 변경

즐거운 학습 되세요! 🚀
