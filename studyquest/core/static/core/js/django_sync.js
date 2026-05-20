/* ============================================
   StudyQuest AI — Django Backend Sync
   Replaces localStorage with server-side storage
   ============================================ */

// Override saveState to also sync with Django backend
const _originalSaveState = window.saveState;
window.saveState = function() {
  // Keep localStorage as fast local cache
  if (_originalSaveState) _originalSaveState();

  // Sync to Django server (non-blocking)
  syncToServer();
};

async function syncToServer() {
  try {
    await fetch(API_SAVE_URL, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': DJANGO_CSRF,
      },
      body: JSON.stringify(window.state),
    });
  } catch (e) {
    // Silent fail — localStorage is the fallback
    console.warn('[Django Sync] Could not save to server:', e.message);
  }
}

async function loadFromServer() {
  try {
    const res = await fetch(API_LOAD_URL);
    const data = await res.json();
    if (data.state && Object.keys(data.state).length > 0) {
      // Merge server state (server wins on conflicts since it's authoritative)
      const serverState = data.state;
      // Only restore if server has more XP (prevents regression on fresh session)
      if (!window.state || serverState.xp >= (window.state.xp || 0)) {
        window.state = serverState;
        localStorage.setItem('studyquest_v2', JSON.stringify(window.state));
        console.log('[Django Sync] State restored from server ✓');
        return true;
      }
    }
  } catch (e) {
    console.warn('[Django Sync] Could not load from server:', e.message);
  }
  return false;
}

// Show a server sync indicator in the UI
function addServerBadge() {
  const navLinks = document.querySelector('.nav-links');
  if (navLinks && !document.getElementById('server-badge')) {
    const badge = document.createElement('span');
    badge.id = 'server-badge';
    badge.innerHTML = '🗄️ Django';
    badge.style.cssText = `
      font-size: 0.65rem;
      color: #00ff88;
      border: 1px solid rgba(0,255,136,0.3);
      border-radius: 4px;
      padding: 2px 6px;
      font-family: var(--font-mono);
      margin-left: 4px;
    `;
    navLinks.appendChild(badge);
  }
}

// On page load: try to restore state from server first
document.addEventListener('DOMContentLoaded', async () => {
  await loadFromServer();
  addServerBadge();
});
