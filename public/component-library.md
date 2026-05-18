# Fahmak Chatbot UI - Component Library Documentation

## Overview

This document provides comprehensive documentation for the reusable component library of the Fahmak Mental Health Chatbot UI. Each component is designed with pixel-perfect precision, accessibility standards, and responsive behavior in mind.

## Design Principles

1. **Mental Health Focus**: Calming color palette, gentle animations, and stress-reducing interactions
2. **Accessibility First**: WCAG 2.1 AA compliance, keyboard navigation, and screen reader support
3. **Responsive Design**: Mobile-first approach with fluid typography and adaptive layouts
4. **Performance Optimized**: Minimal CSS, efficient animations, and lazy loading
5. **Consistency**: Unified design tokens and standardized interactions

## Component Architecture

### Design Token System

```css
/* Color Tokens */
--color-primary-bg: #E8F4FF;
--color-card-bg: #FFFFFF;
--color-accent-green: #CDEEDC;
--color-text-primary: #6B7280;
--color-text-secondary: #9CA3AF;

/* Typography Tokens */
--font-family-primary: 'Roboto', system-ui, sans-serif;
--font-size-base: 1rem;
--font-weight-normal: 400;
--line-height-normal: 1.5;

/* Spacing Tokens */
--space-unit: 0.25rem;
--space-1: calc(var(--space-unit) * 1);   /* 4px */
--space-2: calc(var(--space-unit) * 2);   /* 8px */

/* Layout Tokens */
--container-max: 1400px;
--border-radius: 12px;
--shadow-md: 0 2px 4px rgba(0, 0, 0, 0.1);
```

## Component Categories

### 1. Layout Components

#### Container Component
**Purpose**: Main application wrapper with responsive constraints
**Usage**: Wraps entire application content
**Responsive**: Adapts padding and max-width based on viewport

```html
<div class="container">
  <!-- Application content -->
</div>
```

**CSS Classes**:
- `.container`: Base container with max-width and centering
- `.container--fluid`: Full-width container without max constraints
- `.container--narrow`: Constrained width for focused content

#### Main Layout Component
**Purpose**: Creates the primary two-column layout structure
**Usage**: Houses sidebar and main content areas
**Responsive**: Transforms to single column on mobile

```html
<div class="main-layout">
  <aside class="sidebar">...</aside>
  <main class="chat-area">...</main>
</div>
```

**CSS Classes**:
- `.main-layout`: Flexbox layout with responsive gap
- `.main-layout--reversed`: Reverses column order
- `.main-layout--stacked`: Forces single column layout

### 2. Navigation Components

#### Top Bar Component
**Purpose**: Primary navigation and user menu
**Usage**: Fixed header with logo and user controls
**Responsive**: Adjusts height and spacing for mobile

```html
<header class="top-bar">
  <div class="logo">
    <img src="logo.svg" alt="Fahmak" class="logo__image">
    <h1 class="logo__text">Fahmak</h1>
  </div>
  <div class="user-menu">
    <img src="avatar.png" alt="User" class="user-menu__avatar">
    <span class="user-menu__name">John Doe</span>
    <svg class="user-menu__dropdown">...</svg>
  </div>
</header>
```

**CSS Classes**:
- `.top-bar`: Fixed header with shadow and border
- `.logo`: Brand identity container
- `.user-menu`: User profile dropdown trigger
- `.user-menu__avatar`: Circular user avatar
- `.user-menu__dropdown`: Chevron icon with rotation

#### Chat Header Component
**Purpose**: Contextual information for current conversation
**Usage**: Shows conversation title and actions
**Responsive**: Adjusts font sizes and spacing

```html
<div class="chat-header">
  <div class="chat-header__info">
    <h2 class="chat-header__title">Mental Health Support</h2>
    <p class="chat-header__subtitle">AI Assistant</p>
  </div>
  <div class="chat-header__actions">
    <button class="btn btn--ghost">...</button>
  </div>
</div>
```

**CSS Classes**:
- `.chat-header`: Sticky header with border separation
- `.chat-header__title`: Main conversation title
- `.chat-header__subtitle`: Supporting information
- `.chat-header__actions`: Action button container

### 3. Card Components

#### Base Card Component
**Purpose**: Content container with elevation and hover effects
**Usage**: Wraps related content with consistent styling
**Responsive**: Adjusts padding and shadow intensity

```html
<div class="card">
  <div class="card__header">
    <h3 class="card__title">Card Title</h3>
    <p class="card__subtitle">Card description</p>
  </div>
  <div class="card__content">
    <!-- Card content -->
  </div>
  <div class="card__footer">
    <!-- Card actions -->
  </div>
</div>
```

**CSS Classes**:
- `.card`: Base card with shadow and border radius
- `.card__header`: Card title and subtitle section
- `.card__content`: Main card content area
- `.card__footer`: Card action buttons area
- `.card--interactive`: Adds hover effects for clickable cards
- `.card--elevated`: Enhanced shadow for important cards

#### User Profile Card
**Purpose**: Displays user information with status
**Usage**: Sidebar user profile section
**Responsive**: Adapts layout for mobile screens

```html
<div class="card user-profile-card">
  <button class="user-profile-card__edit-btn" aria-label="Edit profile">
    <svg class="user-profile-card__edit-icon">...</svg>
  </button>
  <img src="avatar.png" alt="John Doe" class="user-profile-card__avatar">
  <div class="user-profile-card__info">
    <h2 class="user-profile-card__name">John Doe</h2>
    <p class="user-profile-card__status">Online</p>
  </div>
</div>
```

**CSS Classes**:
- `.user-profile-card`: Specialized card for user profiles
- `.user-profile-card__avatar`: Large circular avatar with border
- `.user-profile-card__name`: User name with appropriate font weight
- `.user-profile-card__status`: Online status with pulse indicator
- `.user-profile-card__edit-btn`: Positioned edit button

### 4. Button Components

#### Base Button Component
**Purpose**: Interactive elements with consistent styling
**Usage**: All interactive actions throughout the application
**Responsive**: Adjusts touch target sizes for mobile

```html
<button class="btn btn--primary">
  <svg class="btn__icon">...</svg>
  <span class="btn__text">Primary Action</span>
</button>

<a href="#" class="btn btn--secondary">Secondary Link</a>

<button class="btn btn--ghost" aria-label="Close">
  <svg class="btn__icon">...</svg>
</button>
```

**CSS Classes**:
- `.btn`: Base button with proper focus states
- `.btn--primary`: Primary action with green background
- `.btn--secondary`: Secondary action with border
- `.btn--ghost`: Minimal button for subtle actions
- `.btn--sm`: Small button variant
- `.btn--lg`: Large button variant
- `.btn--block`: Full-width button
- `.btn__icon`: Icon within button
- `.btn__text`: Button text content

#### New Conversation Button
**Purpose**: Prominent call-to-action for starting chats
**Usage**: Sidebar conversation starter
**Responsive**: Full width on mobile, auto width on desktop

```html
<button class="new-conversation-btn">
  <svg class="new-conversation-btn__icon">...</svg>
  <span>New Conversation</span>
</button>
```

**CSS Classes**:
- `.new-conversation-btn`: Full-width primary action button
- `.new-conversation-btn__icon`: Plus icon for new conversation

### 5. Form Components

#### Input Component
**Purpose**: Text input fields with consistent styling
**Usage**: Search fields, text inputs, form fields
**Responsive**: Adjusts padding and font sizes

```html
<div class="input-group">
  <label for="search" class="input-group__label">Search</label>
  <input type="text" id="search" class="input" placeholder="Search conversations...">
</div>

<div class="search-input">
  <svg class="search-input__icon">...</svg>
  <input type="text" class="search-input__field" placeholder="Search...">
</div>
```

**CSS Classes**:
- `.input`: Base input field with focus states
- `.input--error`: Error state styling
- `.input--success`: Success state styling
- `.input--large`: Larger input variant
- `.search-input`: Search input with icon
- `.search-input__field`: Input field with icon padding
- `.search-input__icon`: Positioned search icon

#### Textarea Component
**Purpose**: Multi-line text input for chat messages
**Usage**: Chat input area with auto-resize
**Responsive**: Adjusts height and padding

```html
<textarea class="textarea" placeholder="Type your message..." rows="1"></textarea>

<div class="chat-input">
  <textarea class="chat-input__field" placeholder="Type a message..."></textarea>
  <button class="chat-input__send-btn" aria-label="Send message">
    <svg class="chat-input__send-icon">...</svg>
  </button>
</div>
```

**CSS Classes**:
- `.textarea`: Base textarea with resize controls
- `.chat-input`: Chat input container with button
- `.chat-input__field`: Auto-resizing message input
- `.chat-input__send-btn`: Send button with icon
- `.chat-input__send-icon`: Send icon styling

### 6. Message Components

#### Message Bubble Component
**Purpose**: Displays chat messages with user/bot distinction
**Usage**: All chat message displays
**Responsive**: Adjusts width and padding for screen size

```html
<div class="message message--user">
  <div class="message__bubble">
    I'm feeling anxious about my upcoming exam.
  </div>
  <time class="message__timestamp">2:30 PM</time>
</div>

<div class="message message--bot">
  <div class="message__bubble">
    I understand that exam anxiety can be overwhelming. Let's work through some breathing techniques together.
  </div>
  <time class="message__timestamp">2:30 PM</time>
</div>
```

**CSS Classes**:
- `.message`: Base message container
- `.message--user`: User message styling (green background)
- `.message--bot`: Bot message styling (gray background)
- `.message__bubble`: Message content bubble
- `.message__timestamp`: Message time indicator

#### Typing Indicator Component
**Purpose**: Shows when AI is generating a response
**Usage**: Temporary indicator during AI processing
**Responsive**: Scales with font size

```html
<div class="typing-indicator" aria-label="AI is typing">
  <span class="typing-indicator__dot"></span>
  <span class="typing-indicator__dot"></span>
  <span class="typing-indicator__dot"></span>
</div>
```

**CSS Classes**:
- `.typing-indicator`: Container for typing animation
- `.typing-indicator__dot`: Animated typing dots

### 7. Chat History Components

#### Chat History Component
**Purpose**: Displays conversation history list
**Usage**: Sidebar conversation list
**Responsive**: Collapsible on mobile, always visible on desktop

```html
<div class="chat-history">
  <div class="chat-history__header">
    <h3 class="chat-history__title">Conversations</h3>
    <div class="chat-history__search">
      <div class="search-input">
        <svg class="search-input__icon">...</svg>
        <input type="text" class="search-input__field" placeholder="Search...">
      </div>
    </div>
  </div>
  <div class="chat-history__list">
    <div class="chat-history__item chat-history__item--active">
      <div class="chat-history__item-title">Mental Health Support</div>
      <div class="chat-history__item-preview">I've been feeling overwhelmed lately...</div>
      <time class="chat-history__item-time">Today</time>
    </div>
  </div>
</div>
```

**CSS Classes**:
- `.chat-history`: Scrollable conversation list container
- `.chat-history__header`: Search and title section
- `.chat-history__title`: Section heading
- `.chat-history__search`: Search input container
- `.chat-history__list`: Conversation items container
- `.chat-history__item`: Individual conversation item
- `.chat-history__item--active`: Active conversation state
- `.chat-history__item-title`: Conversation title
- `.chat-history__item-preview`: Message preview
- `.chat-history__item-time`: Timestamp

## Component States

### Interactive States

#### Hover States
- All interactive elements have hover effects
- Subtle transformations and shadow enhancements
- Color adjustments for better visual feedback

#### Focus States
- Visible focus indicators with 2px green outline
- Proper focus order and keyboard navigation
- Focus-visible support for keyboard users

#### Active States
- Pressed button states with reduced shadows
- Active navigation items with background colors
- Loading states with disabled interactions

#### Disabled States
- Reduced opacity (0.5) for disabled elements
- Cursor changes to not-allowed
- No hover or focus effects

### Validation States

#### Error States
- Red border color for invalid inputs
- Error message text below inputs
- Icon indicators for visual feedback

#### Success States
- Green border color for valid inputs
- Success icons for confirmation
- Positive feedback messaging

## Responsive Behavior

### Mobile Adaptations (320px - 767px)
- Single column layout
- Collapsible sidebar with hamburger menu
- Touch-optimized button sizes (44px minimum)
- Simplified navigation with icon-only buttons
- Reduced animation complexity for performance

### Tablet Adaptations (768px - 1023px)
- Two-column layout with collapsible sidebar
- Adjusted spacing and font sizes
- Touch-optimized interactions
- Enhanced hover states where supported

### Desktop Adaptations (1024px+)
- Full three-column layout
- Enhanced hover effects and animations
- Complex interaction patterns
- Maximum content width optimization

## Accessibility Features

### Keyboard Navigation
- Tab order follows visual hierarchy
- Skip links for main content areas
- Keyboard shortcuts for common actions
- Focus management for dynamic content

### Screen Reader Support
- Semantic HTML structure
- ARIA labels for interactive elements
- Live regions for dynamic updates
- Proper heading hierarchy

### Visual Accessibility
- High contrast mode support
- Reduced motion preferences respected
- Color-blind friendly palette
- Minimum contrast ratios maintained

## Performance Optimizations

### CSS Architecture
- Utility classes for common patterns
- Composable component classes
- Efficient selector specificity
- Minimized CSS file size

### Animation Performance
- Hardware-accelerated transforms
- Efficient keyframe animations
- Reduced motion support
- Optimized transition properties

### Image Optimization
- Responsive image sizing
- Lazy loading for off-screen content
- SVG icons for scalability
- WebP format with fallbacks

## Implementation Guidelines

### HTML Structure
- Semantic markup for accessibility
- Proper nesting and hierarchy
- Meaningful class names
- Data attributes for JavaScript hooks

### CSS Best Practices
- Mobile-first approach
- Consistent use of design tokens
- BEM methodology for class naming
- Progressive enhancement

### JavaScript Integration
- Component-based architecture
- Event delegation for performance
- State management patterns
- Progressive enhancement approach

## Testing Requirements

### Visual Testing
- Cross-browser consistency
- Responsive breakpoint testing
- High contrast mode verification
- Color accuracy validation

### Accessibility Testing
- Keyboard navigation testing
- Screen reader compatibility
- Color contrast verification
- Focus indicator visibility

### Performance Testing
- CSS file size optimization
- Animation performance metrics
- Loading time benchmarks
- Memory usage monitoring

## Maintenance Guidelines

### Updating Components
- Maintain backward compatibility
- Document breaking changes
- Update design tokens consistently
- Test across all breakpoints

### Adding New Components
- Follow established naming conventions
- Include all interactive states
- Ensure accessibility compliance
- Document responsive behavior

### Deprecation Process
- Clear deprecation warnings
- Migration path documentation
- Graceful degradation support
- Timeline for removal

This component library provides a solid foundation for building consistent, accessible, and performant user interfaces for the Fahmak Mental Health Chatbot application.