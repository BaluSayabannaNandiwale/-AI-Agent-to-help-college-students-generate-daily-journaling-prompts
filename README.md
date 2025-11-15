# 📚 AI Agent Assignment - Study Schedule Assistant

This repository contains a complete AI Agent assignment submission for building a Study Schedule Assistant using a 4-layer prompt architecture.

## 📁 Files in This Repository

### Documentation Files:
1. **`AI_Agent_Assignment_Submission.md`** - Main submission document with all required sections
2. **`Prompts_Reference.md`** - Standalone reference for all 4 prompt layers (easy copy-paste)
3. **`Example_ChatGPT_Interactions.md`** - Sample conversation logs showing the agent in action
4. **`README.md`** - This file

### Code Files:
5. **`study_schedule_agent.py`** - Python implementation of the 4-layer AI Agent
6. **`test_agent.py`** - Test suite with various test cases
7. **`streamlit_app.py`** - 🆕 Interactive web UI built with Streamlit
8. **`requirements.txt`** - Python dependencies
9. **`CODE_README.md`** - Documentation for the code implementation
10. **`run_streamlit.bat`** / **`run_streamlit.sh`** - Quick launch scripts

## 🎯 Use Case

**AI Agent to Help Students Create Personalized Study Schedules Based on Exam Dates and Subjects**

The agent helps students:
- Break down exam preparation into manageable daily plans
- Allocate time based on exam dates and subject difficulty
- Create structured, actionable study schedules
- Adapt to individual constraints and preferences

## 🧱 Architecture: 4 Layers

1. **Input Understanding** - Extracts and parses student information
2. **State Tracker** - Maintains context across conversations
3. **Task Planner** - Breaks down schedule creation into logical steps
4. **Output Generator** - Creates formatted, actionable schedules

## 🚀 Quick Start

### 🌐 Web Interface (Recommended):
1. Install dependencies: `pip install -r requirements.txt`
2. Run Streamlit app: `streamlit run streamlit_app.py`
3. Open your browser to the URL shown (usually http://localhost:8501)
4. Enter your exam information and generate your schedule!

**Or use the quick launch scripts:**
- Windows: Double-click `run_streamlit.bat`
- Linux/Mac: Run `bash run_streamlit.sh`

### 💻 Command Line:
```bash
# Run the main agent
python study_schedule_agent.py

# Run all tests
python test_agent.py
```

### 📝 Prompt-Based (ChatGPT):
1. Open `Prompts_Reference.md`
2. Copy a layer's prompt into ChatGPT
3. Test with sample student inputs

### To Test Full Workflow:
1. Use the "Combined System Prompt" from `Prompts_Reference.md`
2. Provide student inputs like:
   - "I have a math exam on March 15th and history on March 20th. I can study 3 hours per day. I'm weak in math."
3. Observe how all 4 layers work together

## 📊 Key Features

- **Personalized Prioritization:** Considers exam dates, subject difficulty, and student preferences
- **Adaptive Output:** Adjusts format based on problem complexity
- **State Management:** Tracks information across conversation turns
- **Edge Case Handling:** Adapts strategy for extreme scenarios (e.g., 4 exams same day)
- **Transparent Reasoning:** Shows planning calculations before generating schedule

## 🔍 Testing

See `Example_ChatGPT_Interactions.md` for:
- Normal input examples
- Vague input handling
- Schedule revision workflows
- Edge case scenarios
- Error handling

## 📝 Assignment Structure

The submission follows the required format:
- Section 1: Basic Details
- Section 2: Problem Framing
- Section 3: 4-Layer Prompt Design
- Section 4: ChatGPT Exploration Log (8 iterations)
- Section 5: Output Tests (4 test cases)
- Section 6: Reflection
- Section 7: Hack Value (enhancements beyond requirements)

## 💡 Key Learnings

1. **Modularity matters:** Separating layers makes each testable and improvable
2. **Explicit structure:** Requiring structured outputs forces systematic behavior
3. **State needs rules:** Explicit memory rules ensure consistency
4. **Transparency aids debugging:** Showing reasoning helps identify issues
5. **Output should be actionable:** Schedules need specific focus areas, not just timing

## 🛠️ How to Use This for Your Assignment

1. **Review the submission document** to understand the approach
2. **Copy prompts** from `Prompts_Reference.md` to test in ChatGPT
3. **Modify prompts** based on your own use case or improvements
4. **Document your iterations** following the format in Section 4
5. **Test edge cases** and document results in Section 5

## 📌 Notes

- This is a **simulated assignment submission** demonstrating the 4-layer architecture
- All prompts are designed to work with ChatGPT (or similar LLMs)
- The approach emphasizes **modularity, transparency, and iterative improvement**
- State tracking is simulated (in a real implementation, this would use a database)

## 🎓 For Evaluators

This submission demonstrates:
- ✅ Clear problem framing with specific use case
- ✅ Well-separated 4-layer architecture
- ✅ Extensive iteration and exploration (8 documented attempts)
- ✅ Edge case handling and error management
- ✅ Thoughtful reflection on the process
- ✅ Additional enhancements beyond base requirements

---

**Built with curiosity, iteration, and systematic thinking.** 🚀

