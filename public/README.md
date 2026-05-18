# Fahmak - Mental Health Chatbot Web UI

A clean, responsive web UI for a text-only mental health chatbot designed for teenagers and young adults. Built with vanilla HTML, CSS, and JavaScript for maximum compatibility and performance.

## 🎯 Project Overview

Fahmak is a supportive mental health chatbot interface that provides a safe space for users to discuss their feelings and receive empathetic responses. The UI is designed to be calming, accessible, and easy to use across all devices.

### Key Features
- **Clean, Calming Design**: Light blue background with pastel green accents
- **Fully Responsive**: Works seamlessly on desktop, tablet, and mobile devices
- **Real-time Chat**: Interactive messaging with typing indicators
- **Conversation History**: Save and revisit previous conversations
- **Export Functionality**: Download conversations as text files
- **Accessibility**: Keyboard navigation and screen reader support
- **Mobile-First**: Optimized for mobile users with collapsible sidebar

## 🚀 Quick Start

### Option 1: Local Development Server
```bash
# Navigate to the public directory
cd public

# Start a local HTTP server (Python)
python -m http.server 8000

# Or using Node.js
npx http-server -p 8000

# Open in browser
http://localhost:8000
```

### Option 2: Direct File Access
Simply open `index.html` in your web browser. Note: Some features may be limited without a local server.

## 📁 Project Structure

```
public/
├── index.html              # Main HTML structure
├── style.css               # Complete stylesheet
├── script.js               # JavaScript functionality
├── ai-api-integration.md   # API integration guide
├── api-integration.md      # Backend API documentation
├── style-guide.md          # Design system documentation
├── assets/                 # SVG icons and graphics
│   ├── logo.svg
│   ├── send-icon.svg
│   ├── clear-icon.svg
│   ├── export-icon.svg
│   ├── new-conversation-icon.svg
│   ├── edit-icon.svg
│   └── menu-icon.svg
└── README.md              # This file
```

## 🎨 Design System

### Color Palette
- **Background**: `#E8F4FF` (Light Blue)
- **Cards**: `#FFFFFF` (White)
- **Accent**: `#CDEEDC` (Pastel Green)
- **Text Primary**: `#1F2937` (Dark Gray)
- **Text Secondary**: `#6B7280` (Medium Gray)
- **User Messages**: `#DBEAFE` (Light Blue)
- **Bot Messages**: `#F3F4F6` (Light Gray)

### Typography
- **Primary Font**: 'Poppins', sans-serif
- **Fallback**: System fonts
- **Sizes**: Responsive scaling from 14px to 18px

### Spacing
- **Base Unit**: 8px
- **Border Radius**: 12px for cards, 8px for buttons
- **Shadows**: Subtle elevation effects

## 🔧 API Integration

The UI is ready to connect with any backend API. See `ai-api-integration.md` for detailed instructions on integrating with:

- **Google Gemini API** - Advanced conversational AI
- **Grok API** - Real-time chat capabilities
- **Custom Backend** - Your own AI service

### Quick API Setup

1. **Update API Endpoints** in `script.js`:
```javascript
const API_ENDPOINTS = {
    sendMessage: 'http://your-backend.com/api/send',
    getHistory: 'http://your-backend.com/api/history',
    getConversation: 'http://your-backend.com/api/conversation/',
    deleteMessage: 'http://your-backend.com/api/message/delete',
    clearConversation: 'http://your-backend.com/api/conversation/clear'
};
```

2. **Backend Requirements**:
   - POST `/api/send` - Send message and get AI response
   - GET `/api/history` - Get conversation history
   - GET `/api/conversation/:id` - Get specific conversation
   - DELETE `/api/message/delete` - Delete a message
   - POST `/api/conversation/clear` - Clear conversation

## 📱 Mobile Features

- **Collapsible Sidebar**: Swipe or tap menu icon
- **Touch-Optimized**: Large tap targets and swipe gestures
- **Responsive Typography**: Auto-scaling text
- **Offline Support**: Basic functionality without internet
- **Progressive Web App**: Can be installed on mobile devices

## ♿ Accessibility

- **Keyboard Navigation**: Full keyboard support
- **Screen Reader**: ARIA labels and semantic HTML
- **High Contrast**: Meets WCAG 2.1 AA standards
- **Focus Indicators**: Clear focus states
- **Text Scaling**: Supports browser text scaling

## 🔒 Privacy & Security

- **Local Storage**: Conversations stored locally by default
- **No Tracking**: No analytics or user tracking
- **Secure API**: Ready for HTTPS implementation
- **Content Filtering**: Placeholder for inappropriate content filtering

## 🛠️ Customization

### Changing Colors
Edit the CSS custom properties in `style.css`:
```css
:root {
    --primary-bg: #E8F4FF;
    --card-bg: #FFFFFF;
    --accent-color: #CDEEDC;
    /* Add your custom colors */
}
```

### Modifying Layout
The layout uses CSS Grid and Flexbox for easy customization:
- **Grid Areas**: Defined in `.app-container`
- **Responsive Breakpoints**: Mobile-first approach
- **Component Isolation**: Each component has dedicated styles

### Adding New Features
1. **HTML**: Add new elements to `index.html`
2. **CSS**: Style in `style.css` following BEM methodology
3. **JavaScript**: Add functionality to `script.js`

## 🚀 Deployment Options

### Static Hosting (Recommended)
- **Netlify**: Drag & drop deployment
- **Vercel**: Git-based deployment
- **GitHub Pages**: Free hosting for public repos
- **Firebase Hosting**: Google's free static hosting

### Backend Integration
- **Node.js/Express**: Full backend implementation
- **Python/Flask**: Python backend option
- **Serverless**: AWS Lambda, Vercel Functions
- **Docker**: Containerized deployment

## 📊 Performance

- **Lightning Fast**: < 50KB total page size
- **Zero Dependencies**: No external libraries
- **Optimized Images**: SVG icons only
- **Lazy Loading**: Components load as needed
- **Caching**: Service worker ready

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test on multiple devices
5. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 🆘 Support

For issues and questions:
1. Check the documentation files
2. Review the API integration guides
3. Test with different browsers
4. Check browser console for errors

## 🔮 Future Enhancements

- [ ] Voice input support
- [ ] Multi-language support
- [ ] Dark mode toggle
- [ ] Advanced conversation search
- [ ] User authentication
- [ ] Cloud sync capabilities
- [ ] Professional therapist connection
- [ ] Mood tracking features

---

**Built with ❤️ for mental health support**