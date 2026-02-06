#!/usr/bin/env python3
"""
AI 대화 → JSON 변환기
사용법: python convert_to_json.py input.txt output.json
"""

import json
import sys
import re
from datetime import datetime, timedelta

def parse_conversation(text):
    """대화 텍스트를 JSON으로 변환"""
    
    # 화자 패턴 감지
    speakers = ["사용자", "제미나이", "지피티", "클로드", "GPT", "제미니"]
    
    messages = []
    current_speaker = None
    current_text = []
    msg_id = 1
    base_time = datetime(2024, 1, 15, 9, 0, 0)
    
    lines = text.split('\n')
    
    for line in lines:
        line_stripped = line.strip()
        
        # 화자 감지
        if line_stripped in speakers:
            # 이전 메시지 저장
            if current_speaker and current_text:
                text_content = '\n'.join(current_text).strip()
                if text_content:
                    messages.append({
                        "id": f"msg_{msg_id:03d}",
                        "role": "user" if current_speaker == "사용자" else "assistant",
                        "speaker": current_speaker,
                        "content": text_content,
                        "timestamp": (base_time + timedelta(minutes=msg_id*3)).isoformat() + "Z"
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
        text_content = '\n'.join(current_text).strip()
        if text_content:
            messages.append({
                "id": f"msg_{msg_id:03d}",
                "role": "user" if current_speaker == "사용자" else "assistant",
                "speaker": current_speaker,
                "content": text_content,
                "timestamp": (base_time + timedelta(minutes=msg_id*3)).isoformat() + "Z"
            })
    
    return messages

def main():
    if len(sys.argv) < 2:
        print("=" * 60)
        print("🔄 AI 대화 → JSON 변환기")
        print("=" * 60)
        print("\n사용법:")
        print("  python convert_to_json.py input.txt [output.json]")
        print("\n예시:")
        print("  python convert_to_json.py 케이스11.txt case11.json")
        print("\n대화 형식:")
        print("  사용자")
        print("  안녕하세요")
        print("  ")
        print("  지피티")
        print("  반갑습니다")
        print("\n💡 화자는 한 줄에 하나씩, 내용과 빈 줄로 구분")
        print("=" * 60)
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else input_file.replace('.txt', '.json')
    
    print(f"\n📖 읽는 중: {input_file}")
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"❌ 오류: {input_file} 파일을 찾을 수 없습니다.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 오류: {e}")
        sys.exit(1)
    
    print("🔄 변환 중...")
    messages = parse_conversation(text)
    
    if not messages:
        print("❌ 오류: 대화를 찾을 수 없습니다.")
        print("\n💡 형식을 확인하세요:")
        print("   사용자")
        print("   메시지 내용...")
        print("   ")
        print("   지피티")
        print("   답변 내용...")
        sys.exit(1)
    
    # JSON 생성
    case_id = output_file.replace('.json', '').replace('case', '')
    result = {
        "id": f"case{case_id}" if case_id.isdigit() else "new_case",
        "messages": messages
    }
    
    # 저장
    print(f"💾 저장 중: {output_file}")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print("\n" + "=" * 60)
    print("✅ 변환 완료!")
    print("=" * 60)
    print(f"\n📊 통계:")
    print(f"   - 전체 메시지: {len(messages)}개")
    print(f"   - 사용자 메시지: {sum(1 for m in messages if m['role'] == 'user')}개")
    print(f"   - AI 메시지: {sum(1 for m in messages if m['role'] == 'assistant')}개")
    print(f"\n📁 저장 위치: {output_file}")
    print("\n💡 다음 단계:")
    print(f"   1. {output_file}을 data/cases/ 폴더에 복사")
    print("   2. metadata.json에 케이스 정보 추가")
    print("   3. 브라우저 새로고침")
    print("=" * 60)

if __name__ == "__main__":
    main()
