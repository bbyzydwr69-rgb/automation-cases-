// ========== 상태 관리 ==========
const state = {
  metadata: null,
  cases: {},
  docs: {},
  activeCase: null,
  activeDoc: 'guide',
  searchQuery: '',
  viewMode: 'chat'
};

// ========== 데이터 관리자 ==========
class DataManager {
  async loadMetadata() {
    const res = await fetch('data/metadata.json');
    return await res.json();
  }

  async loadCase(caseId) {
    if (state.cases[caseId]) return state.cases[caseId];
    const res = await fetch(`data/cases/${caseId}.json`);
    const data = await res.json();
    state.cases[caseId] = data;
    return data;
  }

  async loadDoc(docId) {
    if (state.docs[docId]) return state.docs[docId];
    const res = await fetch(`data/docs/${docId}.json`);
    const data = await res.json();
    state.docs[docId] = data;
    return data;
  }

  searchMessages(query) {
    if (!query) return [];
    const results = [];
    
    Object.values(state.cases).forEach(caseData => {
      caseData.messages.forEach(msg => {
        if (msg.content.toLowerCase().includes(query.toLowerCase())) {
          results.push({
            caseId: caseData.id,
            message: msg
          });
        }
      });
    });
    
    return results;
  }
}

const dataManager = new DataManager();

// ========== UI 렌더러 ==========
class UIRenderer {
  renderCaseList(cases) {
    const container = document.getElementById('caseList');
    container.innerHTML = cases.map(c => `
      <div class="case-card ${state.activeCase === c.id ? 'active' : ''}" 
           data-case="${c.id}"
           onclick="selectCase('${c.id}')">
        <div class="case-card-header">
          <div class="case-title">${c.title}</div>
          <span class="badge ${c.difficulty}">${c.difficulty}</span>
        </div>
        <div class="case-subtitle">${c.ai}</div>
        <div class="case-description">${c.description}</div>
        <div class="case-tags">
          ${c.tags.map(tag => `<span class="tag">#${tag}</span>`).join('')}
        </div>
      </div>
    `).join('');
  }

  renderMessages(messages, caseInfo) {
    const container = document.getElementById('chatMessages');
    const emptyState = document.getElementById('emptyState');
    
    if (!messages || messages.length === 0) {
      emptyState.style.display = 'block';
      container.innerHTML = '';
      return;
    }
    
    emptyState.style.display = 'none';
    
    container.innerHTML = messages.map((msg, idx) => {
      const time = new Date(msg.timestamp).toLocaleTimeString('ko-KR', { 
        hour: '2-digit', 
        minute: '2-digit' 
      });
      
      const initial = msg.speaker[0];
      const isUser = msg.role === 'user';
      
      return `
        <div class="message ${isUser ? 'user' : 'assistant'}" 
             style="animation-delay: ${idx * 0.05}s">
          <div class="message-avatar">${initial}</div>
          <div class="message-content">
            <div class="message-header">
              <span class="message-speaker">${msg.speaker}</span>
              <span class="message-time">${time}</span>
            </div>
            <div class="message-bubble">${this.formatContent(msg.content)}</div>
            <div class="message-actions">
              <button class="msg-action-btn" onclick="copyMessage('${msg.id}')">
                📋 복사
              </button>
              ${msg.tags ? msg.tags.map(tag => 
                `<span class="tag">${tag}</span>`
              ).join('') : ''}
            </div>
          </div>
        </div>
      `;
    }).join('');
    
    // 스크롤을 최상단으로
    container.scrollTop = 0;
  }

  formatContent(content) {
    // 줄바꿈 처리
    return content
      .replace(/\n/g, '<br>')
      // 이모지 강조
      .replace(/([\u{1F300}-\u{1F9FF}])/gu, '<strong>$1</strong>');
  }

  renderChatHeader(caseInfo) {
    // subtitle이 있을 때만 제목 뒤에 붙임 (없으면 제목만 표시)
    const displayTitle = caseInfo.subtitle 
      ? `${caseInfo.title} - ${caseInfo.subtitle}` 
      : caseInfo.title;
    document.getElementById('chatTitle').textContent = displayTitle;
    
    // 난이도 배지
    document.getElementById('caseDifficulty').textContent = caseInfo.difficulty;
    document.getElementById('caseDifficulty').className = `badge ${caseInfo.difficulty}`;
    document.getElementById('caseRole').textContent = caseInfo.role;
    
    // 배경 테마 변경
    const chatBg = document.getElementById('chatBg');
    chatBg.style.background = caseInfo.theme.gradient;
  }

  renderDoc(docData, docId) {
    const container = document.getElementById('docContent');
    
    if (docId === 'guide') {
      container.innerHTML = docData.sections.map(section => `
        <div class="doc-section">
          <h3>${section.heading}</h3>
          ${section.content ? `<p>${section.content}</p>` : ''}
          ${section.list ? `
            <ul>
              ${section.list.map(item => `<li>${item}</li>`).join('')}
            </ul>
          ` : ''}
        </div>
      `).join('');
    } else if (docId === 'faq') {
      container.innerHTML = docData.items.map(item => `
        <div class="faq-item">
          <div class="faq-question">Q. ${item.question}</div>
          <div class="faq-answer">${item.answer}</div>
        </div>
      `).join('');
    } else if (docId === 'tips') {
      container.innerHTML = `
        <div class="tips-grid">
          ${docData.cases.map(tip => `
            <div class="tip-card">
              <div class="tip-header">
                <span class="tip-number">${tip.number}</span>
                <h4 class="tip-title">${tip.title}</h4>
              </div>
              <div class="tip-question">💬 "${tip.userQuestion}"</div>
              <div class="tip-body">
                <div class="tip-row">
                  <strong>📋 요약:</strong> ${tip.summary}
                </div>
                <div class="tip-row">
                  <strong>✅ 가능성:</strong> ${tip.feasibility}
                </div>
                <div class="tip-row">
                  <strong>🔧 설계:</strong> ${tip.design}
                </div>
                <div class="tip-row">
                  <strong>⚠️ 리스크:</strong> ${tip.risk}
                </div>
                <div class="tip-action">
                  <strong>👉 추천 한줄 팁:</strong> ${tip.nextAction}
                </div>
              </div>
            </div>
          `).join('')}
        </div>
      `;
    } else if (docId === 'prompts') {
      container.innerHTML = `
        <div class="prompt-intro">
          <p>${docData.description}</p>
        </div>
        ${docData.categories.map(cat => `
          <div class="prompt-category">
            <h3 class="category-title">${cat.icon} ${cat.name}</h3>
            <div class="prompt-list">
              ${cat.prompts.map(p => `
                <div class="prompt-card">
                  <div class="prompt-header">
                    <span class="prompt-number">#${p.number}</span>
                    <h4 class="prompt-title">${p.title}</h4>
                    <button class="copy-prompt-btn" onclick="copyPrompt(${p.number})">
                      📋 복사
                    </button>
                  </div>
                  <pre class="prompt-template" id="prompt-${p.number}">${p.template}</pre>
                </div>
              `).join('')}
            </div>
          </div>
        `).join('')}
      `;
    } else {
      container.innerHTML = `
        <div class="doc-section">
          <p style="color: var(--text-muted);">이 문서는 준비 중입니다.</p>
        </div>
      `;
    }
  }
}

const uiRenderer = new UIRenderer();

// ========== 이벤트 핸들러 ==========
async function selectCase(caseId) {
  console.log('🎯 케이스 선택:', caseId);
  
  state.activeCase = caseId;
  
  // 케이스 목록 업데이트
  document.querySelectorAll('.case-card').forEach(card => {
    card.classList.toggle('active', card.dataset.case === caseId);
  });
  
  // 케이스 데이터 로드
  const caseData = await dataManager.loadCase(caseId);
  const caseInfo = state.metadata.cases.find(c => c.id === caseId);
  
  console.log('📦 케이스 데이터 로드 완료:', caseInfo?.title);
  
  // 테마 색상 적용
  if (caseInfo && caseInfo.theme) {
    document.documentElement.style.setProperty('--accent', caseInfo.theme.primary);
    document.documentElement.style.setProperty('--accent-light', caseInfo.theme.secondary);
    document.documentElement.style.setProperty('--accent-bg', caseInfo.theme.accent + '20');
  }
  
  // UI 렌더링
  uiRenderer.renderChatHeader(caseInfo);
  uiRenderer.renderMessages(caseData.messages, caseInfo);
  
  console.log('✅ 케이스 선택 완료');
}

async function selectDoc(docId) {
  console.log('📄 문서 선택:', docId);
  
  state.activeDoc = docId;
  
  // 탭 활성화
  document.querySelectorAll('.doc-tab').forEach(tab => {
    tab.classList.toggle('active', tab.dataset.doc === docId);
  });
  
  // 문서 로드 및 렌더링
  const docData = await dataManager.loadDoc(docId);
  console.log('📦 문서 데이터:', docData?.title);
  
  uiRenderer.renderDoc(docData, docId);
  
  console.log('✅ 문서 선택 완료');
}

function copyMessage(messageId) {
  // 메시지 내용 찾기
  const caseData = state.cases[state.activeCase];
  const message = caseData.messages.find(m => m.id === messageId);
  
  if (message) {
    navigator.clipboard.writeText(message.content);
    showToast('✅ 복사되었습니다');
  }
}

function copyPrompt(promptNumber) {
  const promptEl = document.getElementById(`prompt-${promptNumber}`);
  if (promptEl) {
    navigator.clipboard.writeText(promptEl.textContent);
    showToast('✅ 프롬프트가 복사되었습니다');
  }
}

function showToast(message) {
  const toast = document.getElementById('toast');
  toast.textContent = message;
  toast.classList.add('show');
  
  setTimeout(() => {
    toast.classList.remove('show');
  }, 2000);
}

// ========== 검색 ==========
function handleSearch() {
  const query = document.getElementById('searchInput').value.trim();
  if (!query) return;
  
  state.searchQuery = query;
  const results = dataManager.searchMessages(query);
  
  if (results.length === 0) {
    showToast('검색 결과가 없습니다');
    return;
  }
  
  // 첫 번째 결과의 케이스로 이동
  selectCase(results[0].caseId);
  showToast(`${results.length}개의 결과를 찾았습니다`);
}

// ========== 초기화 ==========
async function init() {
  try {
    // 메타데이터 로드
    state.metadata = await dataManager.loadMetadata();
    
    // 케이스 리스트 렌더링
    uiRenderer.renderCaseList(state.metadata.cases);
    
    // 첫 번째 문서 로드
    await selectDoc('guide');
    
    // 첫 번째 케이스 자동 선택 (모바일 대응)
    if (state.metadata.cases && state.metadata.cases.length > 0) {
      await selectCase(state.metadata.cases[0].id);
    }
    
    // 이벤트 리스너 설정
    document.getElementById('searchBtn').addEventListener('click', handleSearch);
    document.getElementById('searchInput').addEventListener('keypress', (e) => {
      if (e.key === 'Enter') handleSearch();
    });
    
    // 문서 탭 클릭
    document.querySelectorAll('.doc-tab').forEach(tab => {
      tab.addEventListener('click', () => selectDoc(tab.dataset.doc));
    });
    
    // 뷰 모드 전환
    document.querySelectorAll('.view-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.view-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        state.viewMode = btn.dataset.view;
        
        if (state.viewMode === 'flow') {
          showToast('흐름도 뷰는 곧 추가됩니다');
        }
      });
    });
    
    // 모바일 토글 초기화
    initMobileToggles();
    
    console.log('✅ 플랫폼 초기화 완료');
    
  } catch (error) {
    console.error('초기화 실패:', error);
    showToast('❌ 데이터 로드 실패');
  }
}

// 페이지 로드 시 실행
document.addEventListener('DOMContentLoaded', init);

// ========== 모바일 토글 기능 ==========
function initMobileToggles() {
  const sidebarToggle = document.getElementById('sidebarToggle');
  const docToggle = document.getElementById('docToggle');
  const caseSidebar = document.getElementById('caseSidebar');
  const docPanel = document.querySelector('.doc-panel');
  const overlay = document.getElementById('mobileOverlay');

  if (!sidebarToggle || !docToggle) return; // PC에서는 버튼 없음

  // 사이드바 토글
  sidebarToggle.addEventListener('click', () => {
    const isOpen = caseSidebar.classList.toggle('mobile-open');
    overlay.classList.toggle('show', isOpen);
    if (isOpen) {
      docPanel.classList.remove('mobile-open');
    }
  });

  // 문서 패널 토글
  docToggle.addEventListener('click', () => {
    const isOpen = docPanel.classList.toggle('mobile-open');
    overlay.classList.toggle('show', isOpen);
    if (isOpen) {
      caseSidebar.classList.remove('mobile-open');
    }
  });

  // 오버레이 클릭 시 닫기
  overlay.addEventListener('click', () => {
    caseSidebar.classList.remove('mobile-open');
    docPanel.classList.remove('mobile-open');
    overlay.classList.remove('show');
  });

  // ESC 키로 닫기
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      caseSidebar.classList.remove('mobile-open');
      docPanel.classList.remove('mobile-open');
      overlay.classList.remove('show');
    }
  });
}
