#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pythonista용 AI 대화 → JSON 변환기
파일 선택 UI 포함
"""

import json
import os
import console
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
    console.clear()
    print("=" * 50)
    print("🔄 AI 대화 → JSON 변환기 (Pythonista)")
    print("=" * 50)
    print()
    
    # 현재 디렉토리의 txt 파일 찾기
    txt_files = [f for f in os.listdir('.') if f.endswith('.txt')]
    
    if not txt_files:
        print("❌ txt 파일이 없습니다.")
        print("\n💡 사용법:")
        print("1. 대화를 txt 파일로 저장")
        print("2. 이 스크립트와 같은 폴더에 넣기")
        print("3. 다시 실행")
        return
    
    print("📁 발견된 txt 파일:")
    for i, f in enumerate(txt_files, 1):
        print(f"  {i}. {f}")
    print()
    
    # 파일 선택
    try:
        choice = console.input_alert("파일 선택", f"번호 입력 (1-{len(txt_files)})", str(1))
        choice_num = int(choice) - 1
        
        if choice_num < 0 or choice_num >= len(txt_files):
            print("❌ 잘못된 번호입니다.")
            return
        
        input_file = txt_files[choice_num]
    except:
        print("❌ 취소되었습니다.")
        return
    
    print(f"\n📖 읽는 중: {input_file}")
    
    # 파일 읽기
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception as e:
        print(f"❌ 오류: {e}")
        return
    
    print("🔄 변환 중...")
    messages = parse_conversation(text)
    
    if not messages:
        print("❌ 오류: 대화를 찾을 수 없습니다.")
        print("\n💡 형식 확인:")
        print("사용자")
        print("메시지 내용...")
        print("")
        print("지피티")
        print("답변 내용...")
        return
    
    # 출력 파일명 생성
    output_file = input_file.replace('.txt', '.json')
    
    # 케이스 ID 물어보기
    try:
        case_id = console.input_alert(
            "케이스 번호", 
            "케이스 번호 입력 (예: 11)", 
            "11"
        )
    except:
        case_id = "new"
    
    # JSON 생성
    result = {
        "id": f"case{case_id}",
        "messages": messages
    }
    
    # 저장
    print(f"💾 저장 중: {output_file}")
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print("\n" + "=" * 50)
    print("✅ 변환 완료!")
    print("=" * 50)
    print(f"\n📊 통계:")
    print(f"   전체 메시지: {len(messages)}개")
    print(f"   사용자: {sum(1 for m in messages if m['role'] == 'user')}개")
    print(f"   AI: {sum(1 for m in messages if m['role'] == 'assistant')}개")
    print(f"\n📁 저장됨: {output_file}")
    
    # 미리보기
    preview = console.alert(
        "완료!", 
        f"{output_file} 생성 완료\n{len(messages)}개 메시지 변환됨",
        "확인"
    )

if __name__ == "__main__":
    main()
