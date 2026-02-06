# 📱 Pythonista 변환기 사용법

## 1️⃣ 준비

### 파일 구조
```
📁 ai-prompt-platform/
  ├── pythonista_converter.py  ← 이 스크립트
  ├── 대화1.txt               ← 변환할 txt 파일
  ├── 대화2.txt
  └── ...
```

### 대화 txt 형식
```
사용자
안녕하세요. 마케터입니다.

지피티
반갑습니다! 어떤 자동화가 필요하신가요?

사용자
SNS 콘텐츠 일정 관리를 자동화하고 싶어요.

지피티
좋습니다. 현재 사용 중인 플랫폼을 알려주세요.
```

**중요:**
- 화자 이름 한 줄 (사용자, 지피티, 클로드, 제미나이)
- 화자 다음 줄부터 내용
- 화자 바뀔 때 빈 줄

---

## 2️⃣ 실행

### Pythonista에서
1. **pythonista_converter.py** 열기
2. **▶️ 실행 버튼** 클릭
3. **파일 선택 팝업** → 번호 입력 (예: 1)
4. **케이스 번호 입력** → 숫자 입력 (예: 11)
5. **완료!** → JSON 파일 생성됨

### 화면 흐름
```
🔄 AI 대화 → JSON 변환기

📁 발견된 txt 파일:
  1. 케이스11_대화.txt
  2. 케이스12_대화.txt

→ [번호 입력: 1]
→ [케이스 번호: 11]

✅ 변환 완료!
📊 통계:
   전체 메시지: 8개
   사용자: 4개
   AI: 4개
```

---

## 3️⃣ 결과 확인

### 생성된 파일
```
케이스11_대화.json
```

### 내용 확인
```python
# Pythonista 에디터에서
import json

with open('케이스11_대화.json', 'r') as f:
    data = json.load(f)
    print(json.dumps(data, indent=2, ensure_ascii=False))
```

---

## 4️⃣ 파일 이동

### iCloud Drive로 이동
```
Files 앱 열기
→ Pythonista 3
→ 생성된 .json 파일 찾기
→ 길게 누르기
→ "이동"
→ iCloud Drive/ai-prompt-platform/data/cases/
```

---

## 5️⃣ 문제 해결

### ❌ txt 파일이 없습니다
→ txt 파일을 스크립트와 같은 폴더에 넣으세요

### ❌ 대화를 찾을 수 없습니다
→ 형식 확인:
```
사용자
내용...

지피티
답변...
```

### ❌ 화자 이름 오타
→ 정확히: 사용자, 지피티, 클로드, 제미나이

---

## 💡 팁

### 여러 파일 한 번에
```python
import os
for txt in [f for f in os.listdir('.') if f.endswith('.txt')]:
    # 각 파일 변환...
```

### 빠른 테스트
```python
# 간단한 테스트 파일
test = """사용자
안녕하세요

지피티
반갑습니다"""

with open('test.txt', 'w') as f:
    f.write(test)
```

끝! 🎉
