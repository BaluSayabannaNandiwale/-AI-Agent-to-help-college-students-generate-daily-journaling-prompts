"""
Streamlit Web Interface for AI Study Schedule Agent
A user-friendly web UI for the 4-layer AI Agent
"""

import streamlit as st
from datetime import datetime, timedelta
from study_schedule_agent import StudyScheduleAgent
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="AI Study Schedule Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #ff7f0e;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    .info-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        margin: 1rem 0;
    }
    .warning-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #fff3cd;
        border: 1px solid #ffeeba;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = StudyScheduleAgent()
    st.session_state.schedule_generated = False
    st.session_state.conversation_history = []

# Header
st.markdown('<div class="main-header">📚 AI Study Schedule Assistant</div>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This AI Agent helps you create personalized study schedules using a 4-layer architecture:
    
    1. **Input Understanding** - Extracts your requirements
    2. **State Tracker** - Remembers your exams and preferences
    3. **Task Planner** - Calculates priorities and time allocation
    4. **Output Generator** - Creates your personalized schedule
    
    ### How to Use:
    1. Enter your exam information
    2. Specify your available study hours
    3. Mention any subjects you find difficult
    4. Get your personalized schedule!
    """)
    
    st.markdown("---")
    st.header("⚙️ Settings")
    
    # Option to show technical details
    show_details = st.checkbox("Show Technical Details", value=False)
    
    # Option to clear conversation
    if st.button("🔄 Clear Conversation"):
        st.session_state.agent = StudyScheduleAgent()
        st.session_state.schedule_generated = False
        st.session_state.conversation_history = []
        st.rerun()

# Main content area
tab1, tab2, tab3 = st.tabs(["📝 Create Schedule", "📊 View Schedule", "💬 Conversation History"])

with tab1:
    st.markdown('<div class="sub-header">Enter Your Exam Information</div>', unsafe_allow_html=True)
    
    # Input form
    with st.form("schedule_form", clear_on_submit=False):
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📅 Exam Details")
            
            # Subject input
            subject_input = st.text_input(
                "Subjects (comma-separated)",
                placeholder="e.g., math, history, physics",
                help="Enter all subjects you need to study for"
            )
            
            # Exam dates
            num_exams = st.number_input(
                "Number of Exams",
                min_value=1,
                max_value=10,
                value=2,
                help="How many different exam dates do you have?"
            )
            
            exam_dates_input = []
            exam_subjects = []
            
            for i in range(num_exams):
                col_date, col_subj = st.columns(2)
                with col_date:
                    date = st.date_input(
                        f"Exam {i+1} Date",
                        value=datetime.now().date() + timedelta(days=14),
                        min_value=datetime.now().date(),
                        key=f"date_{i}"
                    )
                with col_subj:
                    subject = st.text_input(
                        f"Subject for Exam {i+1}",
                        placeholder="e.g., math",
                        key=f"subject_{i}"
                    )
                if subject:
                    exam_dates_input.append((date, subject))
                    exam_subjects.append(subject)
        
        with col2:
            st.subheader("⏰ Study Preferences")
            
            # Available hours
            hours_per_day = st.slider(
                "Available Study Hours Per Day",
                min_value=1.0,
                max_value=12.0,
                value=3.0,
                step=0.5,
                help="How many hours can you study each day?"
            )
            
            # Weak subjects
            weak_subjects = st.text_input(
                "Subjects You Find Difficult (optional)",
                placeholder="e.g., math, physics",
                help="Mention subjects you struggle with - they'll get more study time"
            )
            
            # Strong subjects
            strong_subjects = st.text_input(
                "Subjects You're Good At (optional)",
                placeholder="e.g., history",
                help="Subjects you're confident in - they'll need less time"
            )
            
            # Study preferences
            st.markdown("**Additional Preferences:**")
            prefer_mornings = st.checkbox("Prefer morning study sessions")
            include_weekends = st.checkbox("Include weekends in schedule", value=True)
        
        # Submit button
        submitted = st.form_submit_button("🚀 Generate Schedule", use_container_width=True)
    
    # Process form submission
    if submitted:
        if not subject_input and not exam_subjects:
            st.error("⚠️ Please enter at least one subject!")
        elif not any(exam_subjects):
            st.error("⚠️ Please specify subjects for your exams!")
        else:
            with st.spinner("🤖 AI Agent is creating your personalized schedule..."):
                # Build user input string
                user_input_parts = []
                
                # Add exam information
                exam_info = []
                for date, subject in exam_dates_input:
                    if subject:
                        date_str = date.strftime("%B %d")
                        exam_info.append(f"{subject} exam on {date_str}")
                
                if exam_info:
                    user_input_parts.append(f"I have {' and '.join(exam_info)}")
                
                # Add subjects if provided separately
                if subject_input:
                    subjects_list = [s.strip() for s in subject_input.split(",")]
                    user_input_parts.append(f"I need to study {', '.join(subjects_list)}")
                
                # Add hours
                user_input_parts.append(f"I can study {hours_per_day} hours per day")
                
                # Add weak subjects
                if weak_subjects:
                    weak_list = [s.strip() for s in weak_subjects.split(",")]
                    user_input_parts.append(f"I'm weak in {', '.join(weak_list)}")
                
                # Add strong subjects
                if strong_subjects:
                    strong_list = [s.strip() for s in strong_subjects.split(",")]
                    user_input_parts.append(f"I'm good at {', '.join(strong_list)}")
                
                # Combine into full input
                full_input = ". ".join(user_input_parts) + "."
                
                # Process with agent
                try:
                    result = st.session_state.agent.process(full_input)
                    
                    # Store in session state
                    st.session_state.schedule_generated = True
                    st.session_state.last_result = result
                    st.session_state.last_input = full_input
                    st.session_state.conversation_history.append({
                        "input": full_input,
                        "output": result,
                        "timestamp": datetime.now()
                    })
                    
                    st.success("✅ Schedule generated successfully!")
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"❌ Error generating schedule: {str(e)}")
                    if show_details:
                        st.exception(e)

with tab2:
    st.markdown('<div class="sub-header">Your Study Schedule</div>', unsafe_allow_html=True)
    
    if st.session_state.schedule_generated and 'last_result' in st.session_state:
        result = st.session_state.last_result
        
        # Parse and display the result
        if show_details:
            # Show full technical output
            st.markdown("### Full Agent Output")
            with st.expander("View Technical Details", expanded=False):
                st.text(result)
            st.markdown("---")
        
        # Extract and display schedule table
        if "Daily Schedule" in result:
            # Find the schedule section
            schedule_start = result.find("### Daily Schedule")
            if schedule_start != -1:
                schedule_section = result[schedule_start:]
                
                # Try to extract table data
                lines = schedule_section.split('\n')
                table_started = False
                table_data = []
                
                for line in lines:
                    if '| Date |' in line:
                        table_started = True
                        continue
                    if table_started and line.startswith('|') and '---' not in line:
                        parts = [p.strip() for p in line.split('|')[1:-1]]
                        if len(parts) >= 6:
                            table_data.append({
                                "Date": parts[0],
                                "Day": parts[1],
                                "Subject": parts[2],
                                "Hours": parts[3],
                                "Focus Areas": parts[4],
                                "Notes": parts[5]
                            })
                
                if table_data:
                    df = pd.DataFrame(table_data)
                    
                    # Display summary
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Study Sessions", len(df))
                    with col2:
                        total_hours = sum([float(h.replace('h', '')) for h in df['Hours'] if 'h' in h])
                        st.metric("Total Study Hours", f"{total_hours:.1f}h")
                    with col3:
                        unique_subjects = df['Subject'].nunique()
                        st.metric("Subjects", unique_subjects)
                    
                    st.markdown("---")
                    
                    # Display schedule table
                    st.markdown("### 📅 Daily Schedule")
                    st.dataframe(
                        df,
                        use_container_width=True,
                        hide_index=True,
                        height=400
                    )
                    
                    # Download button
                    csv = df.to_csv(index=False)
                    st.download_button(
                        label="📥 Download Schedule as CSV",
                        data=csv,
                        file_name=f"study_schedule_{datetime.now().strftime('%Y%m%d')}.csv",
                        mime="text/csv"
                    )
                    
                    # Subject breakdown
                    st.markdown("---")
                    st.markdown("### 📊 Study Hours by Subject")
                    subject_hours = df.groupby('Subject')['Hours'].apply(
                        lambda x: sum([float(h.replace('h', '')) for h in x if 'h' in h])
                    ).reset_index()
                    subject_hours.columns = ['Subject', 'Total Hours']
                    subject_hours = subject_hours.sort_values('Total Hours', ascending=False)
                    
                    col1, col2 = st.columns([2, 1])
                    with col1:
                        st.bar_chart(subject_hours.set_index('Subject'))
                    with col2:
                        st.dataframe(subject_hours, hide_index=True)
        
        # Display the full formatted output
        st.markdown("---")
        st.markdown("### 📋 Complete Schedule Details")
        st.markdown(result)
        
    else:
        st.info("👆 Go to the 'Create Schedule' tab to generate your first schedule!")

with tab3:
    st.markdown('<div class="sub-header">Conversation History</div>', unsafe_allow_html=True)
    
    if st.session_state.conversation_history:
        for i, conv in enumerate(reversed(st.session_state.conversation_history)):
            with st.expander(f"Conversation {len(st.session_state.conversation_history) - i} - {conv['timestamp'].strftime('%Y-%m-%d %H:%M:%S')}", expanded=(i == 0)):
                st.markdown("**User Input:**")
                st.info(conv['input'])
                st.markdown("**Agent Response:**")
                st.markdown(conv['output'])
    else:
        st.info("No conversation history yet. Start by creating a schedule!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>Built with ❤️ using Streamlit and the 4-Layer AI Agent Architecture</p>
    <p>AI Study Schedule Assistant v1.0</p>
</div>
""", unsafe_allow_html=True)

