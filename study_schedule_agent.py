"""
AI Study Schedule Agent - 4-Layer Architecture Implementation

This module implements a Study Schedule AI Agent using the 4-layer prompt architecture:
1. Input Understanding
2. State Tracker
3. Task Planner
4. Output Generator
"""

from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum


class SubjectPriority(Enum):
    """Priority levels for subjects"""
    VERY_HIGH = 5
    HIGH = 4
    MEDIUM = 3
    LOW = 2
    VERY_LOW = 1


@dataclass
class Exam:
    """Represents an exam with date and subject"""
    subject: str
    date: datetime
    difficulty: str = "medium"  # weak, medium, strong
    
    def days_until(self, current_date: datetime) -> int:
        """Calculate days until exam from current date"""
        return (self.date - current_date).days


@dataclass
class StudySession:
    """Represents a single study session"""
    date: datetime
    subject: str
    hours: float
    focus_areas: str
    notes: str = ""
    is_review: bool = False


@dataclass
class AgentState:
    """Maintains the agent's memory/state"""
    student_name: Optional[str] = None
    exams: List[Exam] = field(default_factory=list)
    available_hours_per_day: float = 0.0
    preferences: Dict[str, str] = field(default_factory=dict)
    previous_schedule: Optional[List[StudySession]] = None
    last_update: Optional[datetime] = None
    
    def add_exam(self, exam: Exam):
        """Add a new exam to the list"""
        self.exams.append(exam)
        self.last_update = datetime.now()
    
    def update_hours(self, hours: float):
        """Update available study hours per day"""
        self.available_hours_per_day = hours
        self.last_update = datetime.now()
    
    def get_priority_subjects(self) -> List[str]:
        """Get list of subjects marked as weak/high priority"""
        return [exam.subject for exam in self.exams if exam.difficulty == "weak"]


class InputUnderstandingLayer:
    """Layer 1: Understands and extracts information from user input"""
    
    @staticmethod
    def parse_input(user_input: str, current_date: datetime = None) -> Dict:
        """
        Parse user input to extract structured information
        
        Args:
            user_input: Raw user input text
            current_date: Current date for relative date parsing
            
        Returns:
            Dictionary with extracted information
        """
        if current_date is None:
            current_date = datetime.now()
        
        result = {
            "intent": "create_schedule",  # default
            "exam_dates": [],
            "subjects": [],
            "available_hours": None,
            "constraints": {},
            "missing_info": []
        }
        
        user_lower = user_input.lower()
        
        # Detect intent
        if "revise" in user_lower or "update" in user_lower:
            result["intent"] = "revise_schedule"
        elif "add" in user_lower:
            result["intent"] = "add_exam"
        
        # Extract exam dates and subjects (simplified parsing)
        # In a real implementation, this would use NLP/LLM
        import re
        
        # Look for date patterns
        date_patterns = [
            r'(\w+)\s+(\d{1,2})(?:st|nd|rd|th)?',  # "March 15th"
            r'(\d{1,2})[/-](\d{1,2})[/-](\d{4})',  # "03/15/2024"
            r'in\s+(\d+)\s+weeks?',  # "in 2 weeks"
            r'in\s+(\d+)\s+days?',   # "in 14 days"
        ]
        
        # Extract subjects (common subject names)
        subjects = ["math", "mathematics", "history", "physics", "chemistry", 
                   "biology", "english", "literature", "computer science", "cs"]
        found_subjects = [s for s in subjects if s in user_lower]
        result["subjects"] = found_subjects
        
        # Extract hours
        hours_match = re.search(r'(\d+(?:\.\d+)?)\s*hours?', user_lower)
        if hours_match:
            result["available_hours"] = float(hours_match.group(1))
        
        # Extract difficulty/constraints - be more precise
        # Look for patterns like "weak in math", "bad at math", "struggling with math"
        weak_patterns = [
            r'weak\s+(?:in|at|with)\s+(\w+)',
            r'bad\s+at\s+(\w+)',
            r'struggling\s+(?:with|in)\s+(\w+)',
            r'i\'?m\s+weak\s+(?:in|at)\s+(\w+)',
        ]
        for pattern in weak_patterns:
            matches = re.finditer(pattern, user_lower)
            for match in matches:
                subject_candidate = match.group(1)
                # Check if it matches any known subject
                for subject in found_subjects:
                    if subject in subject_candidate or subject_candidate in subject:
                        result["constraints"][subject] = "weak"
                        break
        
        # Look for easy/good at patterns
        easy_patterns = [
            r'easy\s+(?:in|at|with)\s+(\w+)',
            r'good\s+at\s+(\w+)',
            r'strong\s+(?:in|at)\s+(\w+)',
        ]
        for pattern in easy_patterns:
            matches = re.finditer(pattern, user_lower)
            for match in matches:
                subject_candidate = match.group(1)
                for subject in found_subjects:
                    if subject in subject_candidate or subject_candidate in subject:
                        result["constraints"][subject] = "strong"
                        break
        
        # Parse dates - try to extract "March 15th" or "March 15" format
        month_names = {
            'january': 1, 'february': 2, 'march': 3, 'april': 4,
            'may': 5, 'june': 6, 'july': 7, 'august': 8,
            'september': 9, 'october': 10, 'november': 11, 'december': 12
        }
        
        # Pattern: "month day" or "month dayth" (e.g., "March 15th", "march 15")
        date_pattern = r'(\w+)\s+(\d{1,2})(?:st|nd|rd|th)?'
        date_matches = re.finditer(date_pattern, user_lower)
        
        for match in date_matches:
            month_str = match.group(1).lower()
            day = int(match.group(2))
            
            if month_str in month_names:
                month = month_names[month_str]
                # Assume current year, or next year if month has passed
                year = current_date.year
                if month < current_date.month:
                    year += 1
                elif month == current_date.month and day < current_date.day:
                    year += 1
                
                try:
                    exam_date = datetime(year, month, day)
                    result["exam_dates"].append(exam_date)
                except ValueError:
                    pass  # Invalid date, skip
        
        # Check for missing information
        if not result["exam_dates"] and not any("in" in user_lower and re.search(r'in\s+\d+\s+(?:days?|weeks?)', user_lower) for _ in [1]):
            result["missing_info"].append("Exam dates")
        if not result["subjects"]:
            result["missing_info"].append("Subjects to study")
        if result["available_hours"] is None:
            result["missing_info"].append("Available study hours per day")
        
        return result
    
    @staticmethod
    def format_understanding(parsed: Dict) -> str:
        """Format the understanding in a readable way"""
        output = "**INPUT UNDERSTANDING:**\n\n"
        output += f"- Intent: {parsed['intent']}\n"
        output += f"- Exam Dates: {parsed['exam_dates'] or 'not specified'}\n"
        output += f"- Subjects: {parsed['subjects'] or 'not specified'}\n"
        output += f"- Available Hours: {parsed['available_hours'] or 'not specified'}\n"
        output += f"- Constraints/Preferences: {parsed['constraints']}\n"
        if parsed['missing_info']:
            output += f"- Missing Information: {', '.join(parsed['missing_info'])}\n"
        return output


class StateTrackerLayer:
    """Layer 2: Maintains state/memory across conversations"""
    
    def __init__(self):
        self.state = AgentState()
    
    def update_from_input(self, parsed_input: Dict, current_date: datetime = None):
        """Update state based on parsed input"""
        if current_date is None:
            current_date = datetime.now()
        
        # Update available hours
        if parsed_input.get("available_hours"):
            old_hours = self.state.available_hours_per_day
            self.state.update_hours(parsed_input["available_hours"])
            if old_hours > 0:
                return f"Updated study capacity from {old_hours}h/day to {parsed_input['available_hours']}h/day"
        
        # Add exams - use parsed dates if available
        exam_dates = parsed_input.get("exam_dates", [])
        subjects = parsed_input.get("subjects", [])
        
        # If we have dates, try to match them with subjects
        # Simple heuristic: match in order or by proximity in text
        for i, subject in enumerate(subjects):
            # Check if exam already exists
            existing = [e for e in self.state.exams if e.subject.lower() == subject.lower()]
            if not existing:
                # Try to find a date for this subject
                exam_date = None
                if i < len(exam_dates):
                    exam_date = exam_dates[i]
                elif exam_dates:
                    # Use the last available date
                    exam_date = exam_dates[-1]
                else:
                    # Default: 2 weeks from now
                    exam_date = current_date + timedelta(days=14)
                
                exam = Exam(
                    subject=subject,
                    date=exam_date,
                    difficulty=parsed_input.get("constraints", {}).get(subject, "medium")
                )
                self.state.add_exam(exam)
        
        return "State updated"
    
    def get_state_summary(self) -> str:
        """Get a summary of current state"""
        output = "**CURRENT STATE:**\n\n"
        output += f"- Active Exams: {len(self.state.exams)} exams\n"
        for exam in self.state.exams:
            output += f"  • {exam.subject}: {exam.date.strftime('%Y-%m-%d')} (difficulty: {exam.difficulty})\n"
        output += f"- Study Capacity: {self.state.available_hours_per_day} hours/day\n"
        output += f"- Priority Subjects: {self.state.get_priority_subjects()}\n"
        return output


class TaskPlannerLayer:
    """Layer 3: Plans how to create the schedule"""
    
    def __init__(self, state: AgentState):
        self.state = state
        self.current_date = datetime.now()
    
    def calculate_time_available(self) -> Dict:
        """Step 1: Calculate total time available"""
        if not self.state.exams:
            return {"total_days": 0, "total_hours": 0}
        
        # Find earliest and latest exam
        exam_dates = [exam.date for exam in self.state.exams]
        earliest_exam = min(exam_dates)
        latest_exam = max(exam_dates)
        
        days_until_first = (earliest_exam - self.current_date).days
        days_until_last = (latest_exam - self.current_date).days
        
        total_days = days_until_first
        total_hours = total_days * self.state.available_hours_per_day
        
        return {
            "total_days": total_days,
            "total_hours": total_hours,
            "days_until_first": days_until_first,
            "days_until_last": days_until_last,
            "overlapping": days_until_last - days_until_first < 7  # Exams within a week
        }
    
    def prioritize_subjects(self) -> Dict[str, int]:
        """Step 2: Prioritize subjects based on date and difficulty"""
        priorities = {}
        
        for exam in self.state.exams:
            days_until = exam.days_until(self.current_date)
            priority_score = 3  # Base priority
            
            # Factor 1: Date proximity (earlier = higher priority)
            if days_until <= 7:
                priority_score += 2
            elif days_until <= 14:
                priority_score += 1
            
            # Factor 2: Difficulty (weak = higher priority)
            if exam.difficulty == "weak":
                priority_score += 2
            elif exam.difficulty == "strong":
                priority_score -= 1
            
            priorities[exam.subject] = min(priority_score, 5)  # Cap at 5
        
        return priorities
    
    def allocate_time(self, priorities: Dict[str, int], total_hours: float) -> Dict[str, float]:
        """Step 3: Allocate time to each subject"""
        # Calculate total priority points
        total_priority = sum(priorities.values())
        if total_priority == 0:
            total_priority = len(priorities) * 3  # Default
        
        allocations = {}
        buffer_hours = total_hours * 0.1  # 10% buffer
        study_hours = total_hours - buffer_hours
        
        for subject, priority in priorities.items():
            # Allocate based on priority proportion
            proportion = priority / total_priority
            base_hours = study_hours * proportion
            
            # Add extra time for weak subjects
            exam = next((e for e in self.state.exams if e.subject == subject), None)
            if exam and exam.difficulty == "weak":
                base_hours *= 1.4  # 40% more time
            
            allocations[subject] = round(base_hours, 1)
        
        allocations["_buffer"] = buffer_hours
        return allocations
    
    def create_plan(self) -> Dict:
        """Create the complete plan"""
        time_info = self.calculate_time_available()
        priorities = self.prioritize_subjects()
        allocations = self.allocate_time(priorities, time_info["total_hours"])
        
        return {
            "time_info": time_info,
            "priorities": priorities,
            "allocations": allocations,
            "review_strategy": "Review sessions 1-2 days before each exam"
        }
    
    def format_plan(self, plan: Dict) -> str:
        """Format the plan for display"""
        output = "**TASK PLANNING:**\n\n"
        output += f"Total Days Available: {plan['time_info']['total_days']}\n"
        output += f"Total Hours Available: {plan['time_info']['total_hours']}\n"
        output += "\n**Subject Priorities:**\n"
        for subject, priority in plan['priorities'].items():
            output += f"- {subject}: Priority {priority}/5\n"
        output += "\n**Time Allocation:**\n"
        for subject, hours in plan['allocations'].items():
            if subject != "_buffer":
                output += f"- {subject}: {hours} hours\n"
        output += f"- Buffer: {plan['allocations'].get('_buffer', 0)} hours\n"
        output += f"\n**Review Strategy:** {plan['review_strategy']}\n"
        return output


class OutputGeneratorLayer:
    """Layer 4: Generates the final formatted schedule"""
    
    def __init__(self, state: AgentState, plan: Dict):
        self.state = state
        self.plan = plan
        self.current_date = datetime.now()
    
    def generate_schedule(self) -> List[StudySession]:
        """Generate the actual study sessions"""
        sessions = []
        allocations = self.plan["allocations"]
        time_info = self.plan["time_info"]
        
        # Remove buffer from allocations for scheduling
        subject_allocations = {k: v for k, v in allocations.items() if k != "_buffer"}
        
        # Calculate hours per subject per day (simplified distribution)
        total_days = time_info["total_days"]
        if total_days == 0:
            return sessions
        
        # Distribute hours across days
        current_date = self.current_date
        day_index = 0
        
        # Simple round-robin distribution
        subjects = list(subject_allocations.keys())
        subject_hours_remaining = subject_allocations.copy()
        
        while day_index < total_days and any(h > 0.1 for h in subject_hours_remaining.values()):
            date = current_date + timedelta(days=day_index)
            
            # Check if this is a review day (1-2 days before an exam)
            is_review_day = False
            for exam in self.state.exams:
                days_until = exam.days_until(date)
                if 1 <= days_until <= 2:
                    is_review_day = True
                    # Add review session
                    sessions.append(StudySession(
                        date=date,
                        subject=exam.subject,
                        hours=min(2.0, subject_hours_remaining.get(exam.subject, 0)),
                        focus_areas="Review all topics",
                        notes="[REVIEW]",
                        is_review=True
                    ))
                    if exam.subject in subject_hours_remaining:
                        subject_hours_remaining[exam.subject] -= 2.0
            
            if not is_review_day:
                # Regular study day - distribute hours
                hours_today = 0
                for subject in subjects:
                    if hours_today >= self.state.available_hours_per_day:
                        break
                    if subject_hours_remaining.get(subject, 0) > 0.1:
                        hours = min(2.0, subject_hours_remaining[subject], 
                                  self.state.available_hours_per_day - hours_today)
                        if hours > 0.1:
                            sessions.append(StudySession(
                                date=date,
                                subject=subject,
                                hours=round(hours, 1),
                                focus_areas=f"Study {subject} topics",
                                notes=""
                            ))
                            subject_hours_remaining[subject] -= hours
                            hours_today += hours
            
            day_index += 1
        
        return sessions
    
    def format_schedule(self, sessions: List[StudySession]) -> str:
        """Format the schedule as a readable output"""
        if not sessions:
            return "**No schedule generated. Please provide exam information.**"
        
        output = "## Your Personalized Study Schedule\n\n"
        
        # Overview
        time_info = self.plan["time_info"]
        priority_subjects = self.state.get_priority_subjects()
        output += f"**Overview:** You have {time_info['total_days']} days until your first exam. "
        output += f"Based on your {self.state.available_hours_per_day} hours/day availability"
        if priority_subjects:
            output += f" and need to focus on {', '.join(priority_subjects)}"
        output += ", here's your personalized plan.\n\n"
        
        # Daily Schedule Table
        output += "### Daily Schedule\n\n"
        output += "| Date | Day | Subject | Hours | Focus Areas | Notes |\n"
        output += "|------|-----|---------|-------|-------------|-------|\n"
        
        for session in sessions:
            date_str = session.date.strftime("%b %d")
            day_str = session.date.strftime("%a")
            review_marker = "[REVIEW]" if session.is_review else ""
            notes_str = f"{review_marker} {session.notes}".strip()
            output += f"| {date_str} | {day_str} | {session.subject} | {session.hours}h | {session.focus_areas} | {notes_str} |\n"
        
        # Weekly Overview
        output += "\n### Weekly Overview\n"
        # Group by week (simplified)
        subject_totals = {}
        for session in sessions:
            if session.subject not in subject_totals:
                subject_totals[session.subject] = 0
            subject_totals[session.subject] += session.hours
        
        output += "- "
        output += ", ".join([f"{subj} ({hours}h)" for subj, hours in subject_totals.items()])
        output += "\n"
        
        # Study Tips
        output += "\n### Study Tips\n"
        tips = [
            "Maintain consistency - don't skip study days",
            "Focus on active practice over passive reading",
            "Use spaced repetition to reinforce learning",
            "Take breaks every 90 minutes to maintain focus",
            "Review days are critical - don't add new material"
        ]
        for i, tip in enumerate(tips, 1):
            output += f"{i}. {tip}\n"
        
        return output


class StudyScheduleAgent:
    """Main agent class that orchestrates all 4 layers"""
    
    def __init__(self):
        self.input_layer = InputUnderstandingLayer()
        self.state_tracker = StateTrackerLayer()
        self.current_date = datetime.now()
    
    def process(self, user_input: str) -> str:
        """
        Process user input through all 4 layers
        
        Args:
            user_input: Raw user input
            
        Returns:
            Formatted response
        """
        # Layer 1: Input Understanding
        parsed = self.input_layer.parse_input(user_input, self.current_date)
        understanding = self.input_layer.format_understanding(parsed)
        
        # Check for missing information
        if parsed["missing_info"]:
            return understanding + "\n\n**Please provide the missing information to continue.**"
        
        # Layer 2: State Tracker
        state_update = self.state_tracker.update_from_input(parsed, self.current_date)
        state_summary = self.state_tracker.get_state_summary()
        
        # Layer 3: Task Planner
        planner = TaskPlannerLayer(self.state_tracker.state)
        plan = planner.create_plan()
        plan_output = planner.format_plan(plan)
        
        # Layer 4: Output Generator
        generator = OutputGeneratorLayer(self.state_tracker.state, plan)
        sessions = generator.generate_schedule()
        schedule_output = generator.format_schedule(sessions)
        
        # Combine all outputs
        result = understanding + "\n\n" + state_summary + "\n\n" + plan_output + "\n\n" + schedule_output
        
        return result


# Example usage
if __name__ == "__main__":
    agent = StudyScheduleAgent()
    
    # Test input
    test_input = "I have a math exam on March 15th and history on March 20th. I can study 3 hours per day. I'm weak in math."
    
    print("=" * 80)
    print("AI STUDY SCHEDULE AGENT - TEST")
    print("=" * 80)
    print(f"\nUser Input: {test_input}\n")
    print("=" * 80)
    print("\nAgent Response:\n")
    print(agent.process(test_input))
    print("=" * 80)
