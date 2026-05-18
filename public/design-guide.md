Fahmak — Design Guide
======================

This document captures the production-ready design tokens, typography, spacing, layout grid, component rules, responsive breakpoints, and implementation notes for the Fahmak Chat UI so developers and designers can reproduce the reference screenshot with high fidelity.

1. Color Palette (primary reference colors)
-----------------------------------------

- Background (page): Light Blue
  - HEX: #E8F4FF
  - RGB: 232, 244, 255

- Card / Surfaces: White
  - HEX: #FFFFFF
  - RGB: 255, 255, 255

- Accent (Pastel Green):
  - HEX: #CDEEDC
  - RGB: 205, 238, 220

- Bot bubble (light neutral):
  - HEX: #F3F4F6
  - RGB: 243, 244, 246

- Text primary (dark gray):
  - HEX: #6B7280
  - RGB: 107, 114, 128

- Text secondary (muted gray):
  - HEX: #9CA3AF
  - RGB: 156, 163, 175

- Borders: Light Gray
  - HEX: #E5E7EB
  - RGB: 229, 231, 235

- Shadow (CSS rgba): rgba(0,0,0,0.10)


2. Typography
-------------

- Primary font-family: Roboto (fallback: system-ui, -apple-system, 'Segoe UI')
  - We included Roboto weights: 400 (regular), 500 (medium), 700 (bold).

- Suggested sizes / line-heights (desktop baseline):
  - H1 / Logo: 24px (1.5rem), weight 700, line-height 1.2
  - Chat header / section title: 18px (1.125rem), weight 600, line-height 1.3
  - Card title / user name: 20px (1.25rem), weight 600, line-height 1.2
  - Body / messages: 14px (0.875rem), weight 400/500, line-height 1.6
  - Timestamps and micro copy: 12px (0.75rem), weight 400, line-height 1.4

Accessibility note: Keep contrast of primary text >= 4.5:1 over white when possible. Use color tools to verify.


3. Layout Grid & Spacing
------------------------

- Max content width: 1400px centered.
- Layout columns (desktop): left sidebar fixed 300px, center flexible, optional right column reserved.
- Gutters: 16px (1rem) between major columns; internal padding uses 16px / 12px increments.

Spacing tokens (CSS custom properties suggested):

- --space-xs: 4px
- --space-sm: 8px
- --space-md: 12px
- --space: 16px
- --space-lg: 24px
- --space-xl: 32px

Radii:

- Card / bubble radius: 12px

Shadows:

- Card shadow: 0 2px 8px rgba(0,0,0,0.10)


4. Image & Icon Treatments
--------------------------

- Avatars: circular, 1px soft border or none. Use a high contrast fallback SVG when image not available.
- Logo: vector (SVG) to scale crisply. Place left in top bar and text "Fahmak" to the right.
- Inline icons: use SVG for crisp rendering and consistent stroke color; stroke color should follow --text-secondary by default.


5. Component rules
------------------

- Buttons: rounded 12px, primary button uses --accent-green background, hover slightly darker and translateY(-1px) with transition 0.24s.
- Bubbles: max-width 70% (desktop) for readable lines. Right-aligned for user, left-aligned for Fahmak. Subtle inner padding: 12px vertical, 16px horizontal.
- Typing indicator: three dots with scale animation; color uses --text-secondary.


6. Responsive rules & breakpoints
--------------------------------

- Desktop (>= 1024px): Sidebar visible (300px), chat center expanded.
- Tablet (768px - 1023px): Sidebar collapses to a collapsible drawer; center remains primary. Reduce max-widths and scale fonts down by ~5%.
- Mobile (< 768px): Sidebar becomes full-screen drawer; top bar compact (logo & hamburger), chat area full width. Bubbles max-width to 85%.

Breakpoint tokens:

- --bp-sm: 480px
- --bp-md: 768px
- --bp-lg: 1024px

Scaling rules: Use proportional scaling for container padding and font sizes (use clamp() or media queries). For example:

- Base body text: clamp(13px, 1.6vw, 14px)
- Header fonts: clamp(16px, 2.2vw, 20px)


7. Pixel-precision & 1:1 matching guidance
----------------------------------------

- Use the provided CSS variables for precise color matches.
- Export assets from the design tool at 1x (SVG for vector). Keep UI in rem units based on 16px root for stable pixel math.
- Where exact pixel-perfect spacing is required, measure in design tool and plug values into CSS variables (e.g., margins, paddings, gap sizes).


8. Implementation & component library
------------------------------------

- Recommended component breakdown for reusable library (Figma/React):
  - TopBar (Logo + UserMenu)
  - Sidebar (UserProfileCard + ChatHistoryList + NewConversationBtn)
  - ChatArea (ChatHeader, MessagesList, TypingIndicator, ChatInput)
  - MessageBubble (props: sender, timestamp, content)

- Export tokens as CSS custom properties or a JSON tokens file for use in Figma/Dev.


9. Figma/Sketch handoff notes
----------------------------

- Create a file with components set as reusable symbols/instances. Use Auto Layout for containers.
- Export a single page with desktop/tablet/mobile frames using the same tokens.
- Provide an assets folder with SVG icons and exported avatars. Include a README with token mapping.


10. API hooks & endpoints (frontend placeholders)
-----------------------------------------------

- POST /api/send — body: { message, conversation_id }
  - Response: { response: "bot text", conversation_id }

- GET /api/history — returns list: { conversations: [ {id, title, timestamp, last_preview} ] }

- GET /api/conversation/{id} — returns conversation object { id, title, messages: [{type, content, timestamp}] }

- POST /api/conversation/clear — body: { conversation_id }

For integrating real AI backends (Gemini, Grok, etc.) do this at backend:

- 1) Backend receives POST /api/send with conversation_id + message.
- 2) Backend forwards message to the selected AI provider via their SDK / REST API. Keep provider credentials in server env vars.
- 3) Backend returns the provider response (text) as { response } to the frontend.

Important: Do not store API keys in frontend. Follow provider-specific rate limits and privacy rules.


11. Notes on matching texture/effects
-----------------------------------

- Shadows: use the provided shadow token.
- Card and bubble corners: exact 12px radius.
- Subtle background gradient is optional, but the provided flat background (#E8F4FF) is most accurate.

---
End of design guide. Use this file as the authoritative token source for development and for Figma exports.
