import json
import re
from datetime import datetime, timedelta

def parse_case_to_json(txt_path, case_id, ai_name):
    with open(txt_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 화자별로 분리
    speakers = ["사용자", ai_name]
    messages = []
    
    lines = content.split('\n')
    current_speaker = None
    current_text = []
    msg_id = 1
    base_time = datetime(2024, 1, 15, 9, 0, 0)
    
    for line in lines:
        line_stripped = line.strip()
        
        # 화자 감지
        if line_stripped in speakers:
            # 이전 메시지 저장
            if current_speaker and current_text:
                text = '\n'.join(current_text).strip()
                if text:
                    messages.append({
                        "id": f"msg_{msg_id:03d}",
                        "role": "user" if current_speaker == "사용자" else "assistant",
                        "speaker": current_speaker,
                        "content": text,
                        "timestamp": (base_time + timedelta(minutes=msg_id)).isoformat() + "Z"
                    })
                    msg_id += 1
            
            # 새 화자 시작
            current_speaker = line_stripped
            current_text = []
        elif current_speaker:
            # 본문 누적
            current_text.append(line)
    
    # 마지막 메시지 저장
    if current_speaker and current_text:
        text = '\n'.join(current_text).strip()
        if text:
            messages.append({
                "id": f"msg_{msg_id:03d}",
                "role": "user" if current_speaker == "사용자" else "assistant",
                "speaker": current_speaker,
                "content": text,
                "timestamp": (base_time + timedelta(minutes=msg_id)).isoformat() + "Z"
            })
    
    return {
        "id": case_id,
        "messages": messages
    }

# 케이스 1 파싱
case1 = parse_case_to_json('/mnt/user-data/uploads/케이스_1_제미나이.txt', 'case1', '제미나이')
with open('/home/claude/ai-prompt-platform/data/cases/case1.json', 'w', encoding='utf-8') as f:
    json.dump(case1, f, ensure_ascii=False, indent=2)

print(f"케이스 1: {len(case1['messages'])} 메시지")

# 케이스 2 파싱
case2 = parse_case_to_json('/mnt/user-data/uploads/케이스_2_지피티.txt', 'case2', '지피티')
with open('/home/claude/ai-prompt-platform/data/cases/case2.json', 'w', encoding='utf-8') as f:
    json.dump(case2, f, ensure_ascii=False, indent=2)

print(f"케이스 2: {len(case2['messages'])} 메시지")

# 케이스 3 파싱
case3 = parse_case_to_json('/mnt/user-data/uploads/케이스_3_클로드.txt', 'case3', '클로드')
with open('/home/claude/ai-prompt-platform/data/cases/case3.json', 'w', encoding='utf-8') as f:
    json.dump(case3, f, ensure_ascii=False, indent=2)

print(f"케이스 3: {len(case3['messages'])} 메시지")
