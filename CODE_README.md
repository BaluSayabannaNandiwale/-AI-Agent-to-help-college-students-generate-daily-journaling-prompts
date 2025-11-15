# 💻 AI Study Schedule Agent - Code Implementation

This directory contains a **Python implementation** of the 4-layer AI Agent architecture for creating personalized study schedules.

## 📁 Files

- **`study_schedule_agent.py`** - Main implementation with all 4 layers
- **`test_agent.py`** - Test suite with various test cases
- **`streamlit_app.py`** - 🆕 Interactive web UI (Streamlit)
- **`requirements.txt`** - Python dependencies
- **`STREAMLIT_GUIDE.md`** - Guide for using the web interface
- **`CODE_README.md`** - This file

## 🏗️ Architecture

The code implements the 4-layer architecture as classes:

### Layer 1: `InputUnderstandingLayer`
- Parses user input to extract structured information
- Detects intent, subjects, hours, constraints
- Identifies missing information

### Layer 2: `StateTrackerLayer`
- Maintains agent state (exams, hours, preferences)
- Updates state based on new input
- Tracks priority subjects

### Layer 3: `TaskPlannerLayer`
- Calculates available time
- Prioritizes subjects (date + difficulty)
- Allocates time to each subject
- Plans review sessions

### Layer 4: `OutputGeneratorLayer`
- Generates study sessions
- Formats schedule as markdown table
- Adds study tips

### Main Class: `StudyScheduleAgent`
- Orchestrates all 4 layers
- Processes user input end-to-end

## 🚀 Quick Start

### 🌐 Web Interface (Recommended)

The easiest way to use the agent is through the Streamlit web interface:

```bash
streamlit run streamlit_app.py
```

Then open your browser to `http://localhost:8501` and use the interactive UI!

**Features:**
- 📝 Easy form-based input
- 📊 Interactive schedule visualization
- 📥 Download schedule as CSV
- 💬 Conversation history
- 📈 Subject hour breakdown charts

See `STREAMLIT_GUIDE.md` for detailed instructions.

### 💻 Command Line Usage

```python
from study_schedule_agent import StudyScheduleAgent

# Create agent
agent = StudyScheduleAgent()

# Process user input
user_input = "I have a math exam on March 15th and history on March 20th. I can study 3 hours per day. I'm weak in math."
result = agent.process(user_input)
print(result)
```

### 🧪 Run Tests

```bash
python test_agent.py
```

This will run 5 test cases:
1. Normal input
2. Vague input (should ask for clarification)
3. Edge case (multiple exams)
4. Empty input (error handling)
5. Schedule revision (state tracking)

## 📊 Example Output

```
**INPUT UNDERSTANDING:**

- Intent: create_schedule
- Exam Dates: not specified
- Subjects: ['math', 'history']
- Available Hours: 3.0
- Constraints/Preferences: {'math': 'weak'}
- Missing Information: Exam dates

**CURRENT STATE:**

- Active Exams: 2 exams
  • math: 2024-03-15 (difficulty: weak)
  • history: 2024-03-20 (difficulty: medium)
- Study Capacity: 3.0 hours/day
- Priority Subjects: ['math']

**TASK PLANNING:**

Total Days Available: 14
Total Hours Available: 42.0

**Subject Priorities:**
- math: Priority 5/5
- history: Priority 3/5

**Time Allocation:**
- math: 28.0 hours
- history: 10.0 hours
- Buffer: 4.0 hours

## Your Personalized Study Schedule
...
```

## 🔧 Implementation Details

### Data Structures

- **`Exam`**: Represents an exam with subject, date, and difficulty
- **`StudySession`**: Represents a single study session
- **`AgentState`**: Maintains all state information

### Key Features

1. **Modular Design**: Each layer is a separate class, easy to test and modify
2. **State Management**: Uses dataclasses to maintain state across interactions
3. **Priority Calculation**: Multi-factor prioritization (date proximity + difficulty)
4. **Time Allocation**: Proportional allocation with extra time for weak subjects
5. **Review Scheduling**: Automatically schedules review sessions 1-2 days before exams

## 🧪 Testing

The test suite covers:
- ✅ Normal use cases
- ✅ Edge cases (multiple exams, overlapping dates)
- ✅ Error handling (empty input, vague input)
- ✅ State tracking (revisions)

## 🔄 Extending the Code

### To Add Better Date Parsing:

```python
from dateutil import parser

# In InputUnderstandingLayer.parse_input():
try:
    exam_date = parser.parse(date_string)
    result["exam_dates"].append(exam_date)
except:
    # Handle error
```

### To Integrate with OpenAI API:

```python
import openai

class LLMInputUnderstandingLayer(InputUnderstandingLayer):
    def parse_input(self, user_input: str):
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{
                "role": "system",
                "content": "Extract exam dates, subjects, and hours from user input..."
            }]
        )
        # Parse response
```

### To Add Database Persistence:

```python
import sqlite3

class PersistentStateTracker(StateTrackerLayer):
    def __init__(self, db_path="agent_state.db"):
        super().__init__()
        self.db_path = db_path
        self.load_state()
    
    def save_state(self):
        # Save to database
        pass
    
    def load_state(self):
        # Load from database
        pass
```

## 📝 Notes

- **Current Limitations**: 
  - Date parsing is simplified (uses regex patterns)
  - In production, use proper NLP/LLM for better parsing
  - State is in-memory (not persisted)
  
- **Production Considerations**:
  - Add database for state persistence
  - Use LLM API for better input understanding
  - Add user authentication
  - Add web interface (Flask/FastAPI)
  - Add calendar integration (Google Calendar, etc.)

## 🎓 Learning Points

This implementation demonstrates:
1. **Separation of Concerns**: Each layer has a single responsibility
2. **State Management**: How to maintain context across interactions
3. **Algorithm Design**: Prioritization and time allocation logic
4. **Error Handling**: Graceful handling of missing/invalid input
5. **Testing**: Comprehensive test coverage

## 📚 Related Files

- See `AI_Agent_Assignment_Submission.md` for the full assignment documentation
- See `Prompts_Reference.md` for the prompt-based approach (ChatGPT)
- See `Example_ChatGPT_Interactions.md` for conversation examples

---

**This code demonstrates the 4-layer architecture in a runnable Python implementation!** 🚀

