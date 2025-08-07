# AI Services Training Lab Environment

This repository contains a comprehensive learning platform for AI Services training with interactive lab environments.

## 📁 Project Structure

```
AIServicestrck/
├── aiservices.html          # Main curriculum overview page
├── alllabs.html            # Complete labs index (120 labs)
├── content-index.html      # Comprehensive content index
├── lab-sample.html         # Interactive lab environment
├── vm_loader.py           # Python VM loader script
└── ai_services_labs/      # Lab content directory
    └── module_1_python_core_programming/
```

## 🌟 Features

### 1. Interactive Navigation System
- **aiservices.html**: Curriculum overview with trainer info and module navigation
- **alllabs.html**: Complete index of all 120 labs across 4 modules
- **content-index.html**: Organized access to PPT, README, Labs, MCQ, Code Challenges

### 2. Multi-Mode Lab Environment (lab-sample.html)
- **Step-by-step Lab Interface**: Progressive lab completion with collapsible sidebar
- **Multiple VM Modes**:
  - 🖥️ **Terminal**: Command line interface simulation
  - 💻 **VS Code**: Code editor with syntax highlighting
  - 🐍 **Python IDE**: Interactive code execution environment
  - 📓 **Jupyter**: Notebook simulation interface

### 3. Python VM Loader (vm_loader.py)
- Lightweight virtualization without Guacamole
- Real-time Python code execution
- Environment validation and package management
- Session management and progress tracking

## 🚀 Getting Started

### Prerequisites
```bash
# Install Python 3.9+
python --version

# Install required packages
pip install numpy pandas matplotlib requests
```

### Running the Lab Environment

1. **Open the main page**:
   ```bash
   # Open aiservices.html in your browser
   start aiservices.html  # Windows
   open aiservices.html   # macOS
   ```

2. **Start the Python VM**:
   ```bash
   # Check environment
   python vm_loader.py

   # Interactive mode
   python vm_loader.py --interactive
   ```

3. **Navigate between pages**:
   - Use navigation headers on each page
   - Quick access buttons for different content types
   - Direct lab access from content index

## 🎯 Lab Sample Features

### Interactive Elements
- **Progress Tracking**: Visual step completion indicators
- **Collapsible Sidebar**: Expandable/collapsible lab steps
- **VM Simulation**: Multiple development environments
- **Code Execution**: Real-time Python code running

### VM Modes Explained

#### Terminal Mode 🖥️
- Linux-like command line interface
- Pre-configured with Python, Git, and development tools
- Interactive cursor with realistic command outputs

#### VS Code Mode 💻
- Code editor simulation with syntax highlighting
- Multiple file tabs (hello.py, requirements.txt)
- Realistic IDE interface with line numbers

#### Python IDE Mode 🐍
- Interactive Python code execution
- Sample code loading
- Real-time output display
- Error handling and debugging

#### Jupyter Mode 📓
- Notebook-style interface
- Cell-based code execution
- Interactive development environment

## 🔧 Technical Implementation

### Frontend Technologies
- **HTML5**: Semantic structure and accessibility
- **CSS3**: Responsive design with gradient themes
- **JavaScript**: Interactive functionality and VM simulation

### Backend Support
- **Python**: VM loader and code execution
- **Subprocess**: Secure code execution environment
- **Session Management**: Progress tracking and state management

### Key Features
- **Responsive Design**: Mobile and desktop compatibility
- **Progressive Enhancement**: Works without JavaScript
- **Accessibility**: Semantic HTML and keyboard navigation
- **Security**: Sandboxed code execution with timeouts

## 📱 Responsive Design

All pages are fully responsive with:
- Mobile-first design approach
- Flexible grid layouts
- Touch-friendly controls
- Optimized for tablets and phones

## 🔒 Security Features

- **Code Execution Timeout**: 30-second limit for Python execution
- **Temporary Files**: Automatic cleanup after execution
- **Sandboxed Environment**: Isolated code execution
- **Input Validation**: Safe handling of user code

## 📊 Content Organization

### Learning Materials
- **120 Labs**: Across 4 comprehensive modules
- **Presentations**: PowerPoint slides for each topic
- **Documentation**: Detailed README files and guides
- **Assessments**: MCQ quizzes for knowledge testing
- **Code Challenges**: Practical coding exercises
- **Virtual Environment**: Hands-on lab practice

### Module Structure
1. **Module 1**: Python Core Programming (30 labs)
2. **Module 2**: Data Science & Analytics (30 labs)
3. **Module 3**: Machine Learning (30 labs)
4. **Module 4**: AI Services Integration (30 labs)

## 🚦 Usage Instructions

### For Students
1. Start with `aiservices.html` for course overview
2. Navigate to `alllabs.html` for lab selection
3. Use `content-index.html` for specific content types
4. Complete labs using `lab-sample.html` interactive environment

### For Instructors
1. Use `content-index.html` to access all teaching materials
2. Monitor student progress through lab interface
3. Customize lab content in the `ai_services_labs/` directory
4. Run `vm_loader.py` for backend Python execution support

## 🔄 Development Workflow

### Adding New Labs
1. Create lab content in `ai_services_labs/module_X/`
2. Update `alllabs.html` with new lab entries
3. Add lab reference to `content-index.html`
4. Test lab in `lab-sample.html` environment

### Customizing VM Environment
1. Modify `vm_loader.py` for new Python features
2. Update JavaScript in `lab-sample.html` for frontend changes
3. Add new VM modes by extending the mode selector
4. Test code execution and output handling

## 📈 Performance Optimization

- **Lazy Loading**: Content loaded on demand
- **Efficient DOM Manipulation**: Minimal reflows and repaints
- **Optimized CSS**: Reduced bundle size with efficient selectors
- **Compressed Assets**: Minified CSS and JavaScript for production

## 🛠️ Troubleshooting

### Common Issues

1. **Python Code Not Executing**:
   - Check Python installation: `python --version`
   - Verify vm_loader.py permissions
   - Ensure required packages are installed

2. **VM Not Connecting**:
   - Check JavaScript console for errors
   - Verify browser compatibility (modern browsers required)
   - Clear browser cache and refresh

3. **Navigation Issues**:
   - Ensure all HTML files are in the same directory
   - Check file paths in navigation links
   - Verify file permissions

### Browser Compatibility
- **Chrome/Edge**: Full support
- **Firefox**: Full support
- **Safari**: Full support with minor CSS differences
- **Internet Explorer**: Not supported (use modern browser)

## 📞 Support

For technical support or questions:
1. Check browser console for JavaScript errors
2. Verify Python environment with `vm_loader.py`
3. Test individual HTML files for navigation issues
4. Review this README for common solutions

## 🎉 Success Metrics

The lab environment provides:
- ✅ Interactive learning experience
- ✅ Real-time code execution
- ✅ Progressive skill building
- ✅ Comprehensive content organization
- ✅ Mobile-responsive design
- ✅ Secure code execution environment

---

**Ready to start learning?** Open `aiservices.html` and begin your AI Services journey! 🚀
