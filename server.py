#!/usr/bin/env python3
"""
AI 프롬프트 학습 플랫폼 - 로컬 서버
Pythonista 또는 Python 환경에서 실행

사용법:
1. 이 파일을 ai-prompt-platform 폴더에 저장
2. Pythonista에서 실행 또는 터미널에서 'python server.py'
3. 브라우저에서 표시되는 URL 접속
"""

import http.server
import socketserver
import os
import sys
from pathlib import Path

# 포트 설정
PORT = 8080

# 현재 디렉토리를 작업 디렉토리로 설정
os.chdir(Path(__file__).parent)

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """CORS 헤더 추가한 커스텀 핸들러"""
    
    def end_headers(self):
        # CORS 헤더 추가
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        super().end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

def main():
    """서버 시작"""
    
    # index.html 파일 존재 확인
    if not os.path.exists('index.html'):
        print("❌ 오류: index.html 파일을 찾을 수 없습니다.")
        print(f"현재 디렉토리: {os.getcwd()}")
        sys.exit(1)
    
    # 서버 시작
    Handler = MyHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print("=" * 60)
            print("🚀 AI 프롬프트 학습 플랫폼 서버 시작!")
            print("=" * 60)
            print(f"\n📍 로컬 주소:")
            print(f"   http://localhost:{PORT}")
            print(f"   http://127.0.0.1:{PORT}")
            
            # 로컬 IP 주소 가져오기 (모바일 접속용)
            try:
                import socket
                hostname = socket.gethostname()
                local_ip = socket.gethostbyname(hostname)
                print(f"\n📱 모바일 접속 주소:")
                print(f"   http://{local_ip}:{PORT}")
            except:
                pass
            
            print(f"\n💡 종료하려면 Ctrl+C 누르세요")
            print("=" * 60)
            print()
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n\n👋 서버를 종료합니다.")
        sys.exit(0)
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"❌ 오류: 포트 {PORT}이(가) 이미 사용 중입니다.")
            print(f"다른 포트를 사용하려면 스크립트에서 PORT 값을 변경하세요.")
        else:
            print(f"❌ 오류: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
