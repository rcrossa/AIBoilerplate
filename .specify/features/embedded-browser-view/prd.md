# Embedded Browser View - Product Requirements Document

## Goal

Transform the UI into a Comet-style split-view interface where users can see the browsed website in an embedded iframe while interacting with the AI assistant, similar to Perplexity's Comet browser assistant.

**User Experience Goal:** Users should be able to navigate websites through the AI assistant and see the results in real-time within the same application window.

---

## User Review Required

> [!IMPORTANT]
> **Design Philosophy**: This feature changes the entire UI paradigm from a simple chat interface to a full browser-assistant application.

**Key Questions:**
1. Should we keep mobile responsive or focus on desktop-first (Comet is desktop-focused)?
2. What should happen when sites block iframe embedding (X-Frame-Options)?
3. Should we add browser controls (back, forward, refresh)?

---

## Proposed Changes

### Frontend - UI Redesign

#### [MODIFY] [App.tsx](file:///Users/robertorossa/Desktop/Desarrollo/Asistente/autocompletecv/frontend/src/App.tsx)

**Current State:** Full-screen centered chat interface
**New State:** Split-view with chat panel and browser panel

**Layout:**
```
┌─────────────────────────────────────────┐
│  Chat Panel (Left)  │  Browser (Right)  │
│                     │                   │
│  - Header          │  - Browser Header │
│  - Chat History    │  - URL Bar        │
│  - Input Box       │  - Iframe Content │
│                    │                   │
└─────────────────────────────────────────┘
```

**Features to implement:**
- Responsive split layout (30% chat / 70% browser on desktop)
- Chat history with message bubbles
- Embedded iframe for website display
- Browser chrome UI (URL bar, window controls)
- Empty state when no site is loaded

---

### Frontend - State Management

**New State Variables:**
- `chatHistory`: Array of user/assistant message pairs
- `currentUrl`: Currently displayed URL in iframe  
- `isBrowserVisible`: Toggle browser panel visibility

---

### Frontend - Styling Improvements

**Issues to fix:**
- Iframe not taking full height
- Chat panel scrolling issues
- Message bubble spacing
- Browser header visual polish
- Responsive breakpoints

---

## Technical Constraints

### Iframe Limitations

Many sites prevent iframe embedding via:
- `X-Frame-Options: DENY/SAMEORIGIN`
- `Content-Security-Policy: frame-ancestors`

**Solution Options:**
1. Show error message and fallback to new tab
2. Use backend screenshot instead of iframe
3. Implement browser extension approach (future)

For MVP: Accept limitation and show helpful error message.

---

## Verification Plan

### Manual Testing

1. **Layout Test**: Verify responsive split-view on different screen sizes
2. **Chat Test**: Send multiple messages, verify history displays correctly
3. **Browser Test**: Navigate to various sites (google.com, github.com, wikipedia.org)
4. **Error Handling**: Try sites that block iframes (e.g., facebook.com)
5. **UX Flow**: Complete flow from empty state → navigate → see result

### Success Criteria

- ✅ Split-view layout works on desktop (1920x1080)
- ✅ Chat history preserves all messages
- ✅ Iframe displays navigated sites correctly
- ✅ UI feels polished and professional
- ✅ No visual glitches or layout issues

---

## Future Enhancements (Not in this PRD)

- Mobile responsive layout
- Browser controls (back/forward/refresh)
- Screenshot fallback for blocked sites
- Tab management (multiple sites)
- Resizable panels
