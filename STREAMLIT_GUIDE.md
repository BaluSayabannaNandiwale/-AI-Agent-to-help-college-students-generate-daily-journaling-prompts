# 🌐 Streamlit Web Interface Guide

## Quick Start

### Installation
```bash
pip install -r requirements.txt
```

### Running the App

**Option 1: Command Line**
```bash
streamlit run streamlit_app.py
```

**Option 2: Quick Launch Scripts**
- **Windows:** Double-click `run_streamlit.bat`
- **Linux/Mac:** Run `bash run_streamlit.sh`

The app will automatically open in your browser at `http://localhost:8501`

## Features

### 📝 Create Schedule Tab
- **Exam Details Section:**
  - Enter subjects (comma-separated or individually)
  - Set number of exams
  - Select exam dates using date pickers
  - Assign subjects to each exam
  
- **Study Preferences Section:**
  - Slider to set available study hours per day (1-12 hours)
  - Input fields for weak/strong subjects
  - Checkboxes for study preferences (morning sessions, weekends)

- **Generate Button:**
  - Processes your input through all 4 layers
  - Generates personalized schedule
  - Shows success message when complete

### 📊 View Schedule Tab
- **Summary Metrics:**
  - Total study sessions
  - Total study hours
  - Number of subjects

- **Interactive Schedule Table:**
  - Scrollable table with all study sessions
  - Columns: Date, Day, Subject, Hours, Focus Areas, Notes
  - Download as CSV button

- **Visualizations:**
  - Bar chart showing hours per subject
  - Subject breakdown table

- **Complete Details:**
  - Full formatted schedule output
  - Study tips and recommendations

### 💬 Conversation History Tab
- View all previous interactions
- Expandable conversation cards
- Timestamp for each conversation
- Useful for tracking schedule revisions

## UI Features

### Sidebar
- **About Section:** Explains the 4-layer architecture
- **Settings:**
  - Toggle to show/hide technical details
  - Clear conversation button

### Responsive Design
- Wide layout for better table viewing
- Organized tabs for different functions
- Clean, modern interface

## Tips for Best Results

1. **Be Specific:** Enter exact exam dates and subjects
2. **Mention Weak Subjects:** This helps the agent allocate more time
3. **Set Realistic Hours:** Don't overestimate your daily study capacity
4. **Review the Schedule:** Check the "View Schedule" tab for details
5. **Download CSV:** Export your schedule for offline use

## Troubleshooting

### App Won't Start
- Make sure Streamlit is installed: `pip install streamlit`
- Check Python version (3.7+)
- Try running: `python -m streamlit run streamlit_app.py`

### Schedule Not Generating
- Check that you've entered at least one subject
- Ensure exam dates are in the future
- Verify hours per day is set correctly

### Port Already in Use
- Streamlit will try to use port 8501
- If busy, it will try 8502, 8503, etc.
- Or specify a port: `streamlit run streamlit_app.py --server.port 8504`

## Keyboard Shortcuts

- `R` - Rerun the app
- `C` - Clear cache
- `?` - Show keyboard shortcuts

## Next Steps

After generating your schedule:
1. Review the daily breakdown
2. Check subject hour allocations
3. Download the CSV for your calendar
4. Adjust preferences and regenerate if needed

---

**Enjoy your personalized study schedule!** 📚✨

