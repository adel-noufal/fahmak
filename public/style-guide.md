# Fahmak Chatbot UI - Style Guide

## Color Palette

### Primary Colors
- **Background Blue**: `#E8F4FF` (Light Blue)
  - Usage: Main background color
  - Purpose: Creates a calming, peaceful atmosphere

- **Card White**: `#FFFFFF` (Pure White)
  - Usage: Card backgrounds, message bubbles
  - Purpose: Clean, readable content areas

- **Accent Green**: `#CDEEDC` (Pastel Green)
  - Usage: User messages, buttons, active states
  - Purpose: Positive, growth-oriented interactions

### Text Colors
- **Primary Text**: `#6B7280` (Light Gray)
  - Usage: Main text content
  - Purpose: High readability without being harsh

- **Secondary Text**: `#9CA3AF` (Lighter Gray)
  - Usage: Timestamps, secondary information
  - Purpose: Subtle information hierarchy

### Interactive Colors
- **Bot Bubble**: `#F3F4F6` (Light Gray)
  - Usage: Bot message backgrounds
  - Purpose: Distinguish bot from user messages

- **Border Color**: `#E5E7EB` (Very Light Gray)
  - Usage: Separators, borders
  - Purpose: Subtle visual separation

## Typography

### Font Family
- **Primary**: Roboto (Google Fonts)
- **Fallback**: system-ui, -apple-system, sans-serif

### Font Sizes
- **Large Headings**: 1.5rem (24px)
- **Medium Headings**: 1.25rem (20px)
- **Regular Text**: 1rem (16px)
- **Small Text**: 0.875rem (14px)
- **Extra Small**: 0.75rem (12px)

### Font Weights
- **Light**: 300
- **Regular**: 400
- **Medium**: 500
- **Bold**: 600
- **Extra Bold**: 700

## Spacing System

### Base Unit: 0.25rem (4px)
- **xs**: 0.25rem (4px)
- **sm**: 0.5rem (8px)
- **md**: 0.75rem (12px)
- **lg**: 1rem (16px)
- **xl**: 1.5rem (24px)
- **2xl**: 2rem (32px)
- **3xl**: 3rem (48px)

## Border Radius

### Standard Radius: 12px
- Used for: Cards, message bubbles, buttons
- Purpose: Friendly, approachable appearance

### Small Radius: 8px
- Used for: Small elements, hover states
- Purpose: Subtle rounding for smaller items

### Circle: 50%
- Used for: Avatars, circular elements
- Purpose: Perfect circles for profile images

## Shadows

### Light Shadow
```css
box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
```
- Used for: Top bar, subtle elevation

### Medium Shadow
```css
box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
```
- Used for: Cards, elevated elements

### Hover Shadow
```css
box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
```
- Used for: Interactive elements on hover

## Component Specifications

### Message Bubbles
- **User Messages**: Background `#CDEEDC`, Text `#6B7280`
- **Bot Messages**: Background `#F3F4F6`, Text `#6B7280`
- **Border Radius**: 12px
- **Padding**: 0.75rem 1rem
- **Max Width**: 70% (desktop), 85% (mobile)

### Buttons
- **Primary Button**: Background `#CDEEDC`, Text `#6B7280`
- **Hover State**: Darker green `#b8d9c7`
- **Border Radius**: 12px
- **Padding**: 0.75rem 1rem
- **Transition**: 0.3s ease

### Cards
- **Background**: `#FFFFFF`
- **Border Radius**: 12px
- **Shadow**: 0 2px 8px rgba(0, 0, 0, 0.1)
- **Padding**: 1.5rem

## Responsive Breakpoints

### Mobile: 480px and below
- Single column layout
- Collapsible sidebar
- Larger touch targets
- Simplified navigation

### Tablet: 481px - 768px
- Two-column layout where appropriate
- Adjusted spacing
- Optimized for touch

### Desktop: 769px and above
- Full three-column layout
- Hover states enabled
- Maximum content width: 1400px

## Accessibility Guidelines

### Color Contrast
- All text meets WCAG 2.1 AA standards
- Minimum contrast ratio: 4.5:1 for normal text
- Minimum contrast ratio: 3:1 for large text

### Focus States
- Visible focus indicators on all interactive elements
- Focus color: `#CDEEDC` with 3px offset
- Keyboard navigation support throughout

### Screen Reader Support
- ARIA labels on all interactive elements
- Semantic HTML structure
- Alt text for all images

## Animation Guidelines

### Transitions
- **Duration**: 0.3s
- **Easing**: ease
- **Properties**: opacity, transform, background-color

### Micro-interactions
- Button hover: slight scale increase (1.02)
- Message appearance: fade in with slide
- Typing indicator: pulsing dots animation

## Usage Examples

### Creating a Card
```css
.card {
    background: var(--card-bg);
    border-radius: var(--radius);
    box-shadow: 0 2px 8px var(--shadow);
    padding: 1.5rem;
    transition: var(--transition);
}

.card:hover {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}
```

### Message Bubble
```css
.message-bubble {
    padding: 0.75rem 1rem;
    border-radius: var(--radius);
    max-width: 70%;
    word-wrap: break-word;
}

.user .message-bubble {
    background: var(--user-bubble);
    color: var(--text-primary);
}
```

### Button Styling
```css
.button {
    background: var(--accent-green);
    color: var(--text-primary);
    border: none;
    border-radius: var(--radius);
    padding: 0.75rem 1rem;
    transition: var(--transition);
    cursor: pointer;
}

.button:hover {
    background: #b8d9c7;
    transform: translateY(-1px);
}
```