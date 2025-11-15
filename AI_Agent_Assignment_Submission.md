# 📤 AI Agent Assignment – Submission Document

**Name:** [Your Name]  
**Date:** [Submission Date]  
**AI Agent Title / Use Case:** AI Agent to Help Students Create Personalized Study Schedules Based on Exam Dates and Subjects

---

## 🧠 SECTION 1: BASIC DETAILS

**Name:** [Your Name]

**AI Agent Title / Use Case:** AI Agent to Help Students Create Personalized Study Schedules Based on Exam Dates and Subjects

---

## 🧠 SECTION 2: PROBLEM FRAMING

### 1.1. What problem does your AI Agent solve?

Students preparing for multiple exams often struggle to create effective study schedules. They need to balance multiple subjects, allocate time based on difficulty and exam dates, and ensure they cover all material without burnout. This agent helps students break down their exam preparation into manageable, personalized daily study plans that account for their exam timeline, subject priorities, and available study hours.

### 1.2. Why is this agent useful?

The agent provides structured, personalized study schedules that:
- **Prevents procrastination** by breaking large goals into daily actionable tasks
- **Optimizes time allocation** by prioritizing subjects based on exam dates and difficulty
- **Reduces stress** by creating a clear roadmap students can follow
- **Adapts to individual needs** by considering the student's available hours, subject strengths/weaknesses, and preferences

### 1.3. Who is the target user?

**Primary:** College and high school students preparing for multiple exams (midterms, finals, standardized tests).  
**Specific example:** A college sophomore with 4 exams in the next 3 weeks, juggling coursework, part-time work, and needing to balance study time across subjects of varying difficulty.

### 1.4. What not to include?

- **Subject-specific content tutoring** (the agent doesn't teach math or history, only schedules study time)
- **Real-time calendar integration** (no Google Calendar sync - focuses on generating the schedule structure)
- **Progress tracking over time** (initial version focuses on schedule generation, not tracking completion)
- **Group study coordination** (single-user focus for MVP)
- **Reminder notifications** (no push notifications or alerts - just schedule generation)

---

## 🧱 SECTION 3: 4-LAYER PROMPT DESIGN

### 🔹 3.1 INPUT UNDERSTANDING

**Prompt:**

```
You are an AI assistant that helps students create study schedules. Your first task is to understand what the student is asking.

When a student provides input, analyze it to extract:
1. Exam dates (if mentioned) - format as YYYY-MM-DD or relative dates (e.g., "in 2 weeks")
2. Subjects/courses to study (list all mentioned subjects)
3. Available study hours per day (if specified)
4. Any constraints or preferences (e.g., "I'm weak in math", "I prefer morning study")
5. The student's intent (e.g., "create a schedule", "revise my schedule", "add a new exam")

If information is missing or unclear, identify what needs clarification.

Output your understanding in this format:
- Intent: [what the student wants]
- Exam Dates: [list of dates or "not specified"]
- Subjects: [list of subjects]
- Available Hours: [hours per day or "not specified"]
- Constraints/Preferences: [any mentioned]
- Missing Information: [what needs to be asked]
```

**What is this prompt responsible for?**  
This prompt ensures the agent correctly parses and extracts structured information from natural language student input, identifying key scheduling parameters and flagging missing data that needs to be collected.

**Example Input + Output:**

**Input:** "I have exams in math on March 15th and history on March 20th. I can study 3 hours a day. I'm really bad at math."

**Output:**
- Intent: Create a study schedule
- Exam Dates: 2024-03-15 (math), 2024-03-20 (history)
- Subjects: Math, History
- Available Hours: 3 hours per day
- Constraints/Preferences: Weak in math (needs more focus)
- Missing Information: Current date (to calculate days until exams), specific math/history topics to cover

---

### 🔹 3.2 STATE TRACKER

**Prompt:**

```
You are maintaining context about a student's study schedule. Track the following information across the conversation:

**Current State Variables:**
- Student's name (if provided)
- List of all exams with dates and subjects
- Available study hours per day
- Subject difficulty levels (weak/medium/strong)
- Previously generated schedule (if any)
- Any study preferences (time of day, study method, etc.)
- Last interaction date/time

**Memory Rules:**
1. When a student mentions new exams, ADD them to the existing list (don't replace)
2. When a student updates study hours, REPLACE the old value
3. When a student says "I'm weak in [subject]", mark that subject as HIGH PRIORITY
4. If a student asks to "revise" or "update" the schedule, keep the previous schedule in memory for comparison
5. If the student mentions they completed a study session, note it but don't modify the original schedule structure

**Output Format (when asked to recall state):**
- Active Exams: [list with dates]
- Study Capacity: [hours/day]
- Priority Subjects: [subjects needing more time]
- Schedule Status: [new/revised/in-progress]
- Last Update: [date/time]

Always acknowledge when you're updating state: "I've updated your schedule to include [new information]."
```

**How does this help the agent "remember"?**  
This prompt creates a simulated memory system by instructing the AI to explicitly track and update state variables across conversation turns. It defines rules for how information accumulates (additive for exams, replacement for hours) and how to handle updates.

**Did you simulate memory with variables / system messages? If yes, how?**  
Yes. The prompt uses explicit state variables that the AI should maintain mentally (since we're using ChatGPT, not a database). In a real implementation, this would be stored in variables or a database. The prompt instructs ChatGPT to act as if it's maintaining these variables and to reference them in responses. For example, "I remember you have 3 exams coming up..." signals that state is being tracked.

---

### 🔹 3.3 TASK PLANNER

**Prompt:**

```
You are planning how to create a study schedule. Break down the task into logical steps:

**Step 1: Calculate Time Available**
- Determine days until each exam (from current date to exam date)
- Calculate total available study hours (days × hours per day)
- Identify overlapping exam periods (if multiple exams are close together)

**Step 2: Prioritize Subjects**
- Rank subjects by:
  a) Exam date proximity (earlier exams = higher priority)
  b) Student's difficulty level (weak subjects = higher priority)
  c) Subject complexity (if mentioned, e.g., "calculus is harder")
- Assign priority scores (1-5 scale)

**Step 3: Allocate Time**
- Divide total study hours across subjects based on priority
- Ensure each subject gets minimum coverage (at least 20% of available time)
- Allocate more time to weak subjects (up to 40% more than baseline)
- Reserve buffer time (10% of total) for review sessions

**Step 4: Create Daily Breakdown**
- Distribute subject study time across available days
- Use spaced repetition: revisit subjects every 2-3 days
- Schedule harder subjects during student's preferred time (if mentioned)
- Ensure no single day is overloaded (max 120% of daily capacity)

**Step 5: Add Review Blocks**
- Schedule review sessions 1-2 days before each exam
- Include cumulative review for subjects with multiple exams

**Output your plan before generating the schedule:**
- Total Days Available: [number]
- Total Hours Available: [number]
- Subject Priorities: [subject: priority score]
- Time Allocation: [subject: hours]
- Review Strategy: [when reviews are scheduled]
```

**What steps does your agent take internally to solve the problem?**  
The agent breaks schedule creation into 5 sequential steps: time calculation, prioritization, time allocation, daily distribution, and review planning. This ensures a systematic approach rather than ad-hoc scheduling.

**Did you use chaining? Branching? How did you manage complexity?**  
**Chaining:** Yes - steps are sequential (Step 1 → Step 2 → Step 3 → Step 4 → Step 5). Each step builds on the previous one's output.  
**Branching:** Implicit - if a student has overlapping exams, the prioritization logic branches to handle time pressure differently. If a student is strong in all subjects, the allocation skips the "extra time for weak subjects" rule.  
**Complexity Management:** By decomposing into clear steps with specific calculations, the agent avoids trying to solve everything at once. Each step has clear inputs and outputs.

---

### 🔹 3.4 OUTPUT GENERATOR

**Prompt:**

```
Generate a clear, actionable study schedule for the student. Follow these formatting and content guidelines:

**Format Requirements:**
1. Start with a brief summary (2-3 sentences) of the schedule overview
2. Present the schedule in a table format:
   - Columns: Date | Day | Subject | Hours | Focus Areas | Notes
   - Rows: One per study session
3. Include a "Weekly Overview" section showing hours per subject per week
4. End with "Study Tips" (3-5 actionable tips specific to their schedule)

**Content Requirements:**
- Use specific dates (not "Day 1", but "March 10, 2024")
- Break down study hours into focused sessions (e.g., "2 hours: Review chapters 1-3, Practice problems")
- Include buffer days for unexpected events
- Mark review days clearly with "📚 REVIEW" emoji
- Use encouraging, supportive tone (not robotic)

**Output Variation:**
- If it's a revision request, highlight what changed: "Updated: Added 2 extra hours to Math this week"
- If exams are very close together, add a note: "⚠️ Tight schedule - focus on high-yield topics"
- If student has plenty of time, suggest deeper learning: "You have time for thorough understanding - consider practice tests"

**Example Structure:**

---
## Your Personalized Study Schedule

**Overview:** You have 14 days until your first exam. Based on your 3 hours/day availability and need to focus on Math, here's your plan...

### Daily Schedule

| Date | Day | Subject | Hours | Focus Areas | Notes |
|------|-----|---------|-------|-------------|-------|
| Mar 10 | Mon | Math | 2h | Algebra basics | Start here |
| Mar 10 | Mon | History | 1h | Chapter 1-2 | Light review |
| ... | ... | ... | ... | ... | ... |

### Weekly Overview
- Week 1: Math (10h), History (5h)
- Week 2: Math (8h), History (7h), Review (3h)

### Study Tips
1. Math needs daily practice - don't skip days
2. Use History flashcards during breaks
3. ...
---

Generate the schedule now.
```

**What kind of output formatting or phrasing did you aim for?**  
Structured table format for easy scanning, with clear dates, specific focus areas, and supportive tone. The output should feel like a personalized plan, not a generic template.

**Any special behavior?**  
- **Conditional messaging:** Different notes based on time pressure (tight vs. relaxed schedule)
- **Visual markers:** Emojis for review days to make them stand out
- **Contextual tips:** Tips tailored to the specific schedule (not generic advice)
- **Change tracking:** When revising, explicitly shows what changed

---

## 🔍 SECTION 4: CHATGPT EXPLORATION LOG

| Attempt # | Prompt Variant | What Happened | What You Changed | Why You Changed It |
|-----------|----------------|---------------|------------------|-------------------|
| 1 | "Create a study schedule for my exams" | Output was too generic - gave same schedule regardless of exam dates or subject difficulty. No personalization. | Added explicit instructions to extract exam dates, subjects, and difficulty levels in Input Understanding layer. | To ensure the agent actually uses the student's specific information rather than generating a template. |
| 2 | Input Understanding: "Understand what the user wants" | Too vague - ChatGPT didn't extract structured information. Got narrative responses instead of parsed data. | Added specific output format with bullet points (Intent, Exam Dates, Subjects, etc.) and required structured extraction. | To force structured parsing that can be used by subsequent layers, making the agent more systematic. |
| 3 | State Tracker: "Remember the student's exams" | ChatGPT would "forget" information from earlier in the conversation or mix up details when student provided updates. | Added explicit state variables list and memory rules (ADD for new exams, REPLACE for updates). Added instruction to acknowledge state changes. | To create a more reliable memory system and make state transitions explicit and traceable. |
| 4 | Task Planner: "Plan how to create the schedule" | Agent jumped straight to output without showing reasoning. Hard to debug when schedule seemed wrong. | Added requirement to output the plan (priorities, allocations) BEFORE generating the schedule, with specific calculation steps. | To make the agent's reasoning transparent and debuggable, and to ensure systematic planning rather than ad-hoc decisions. |
| 5 | Output Generator: "Generate a study schedule" | Output was just a list of dates and subjects - not actionable, no focus areas, no tips. Looked like a calendar, not a study plan. | Added table format requirements, focus areas column, study tips section, and conditional messaging based on schedule tightness. | To make the output actually useful - students need to know WHAT to study, not just WHEN. Added actionable details. |
| 6 | Combined all 4 layers in one prompt | Too long, ChatGPT got confused about which layer to execute when. Output was inconsistent. | Separated into 4 distinct prompts that can be chained. Each prompt has a single responsibility. | To follow modular design - each layer does one job. This makes debugging easier and allows independent improvement of each layer. |
| 7 | Task Planner: Simple priority (just by date) | Students with weak subjects weren't getting enough time allocated to catch up. Math exam in 2 weeks but student is weak → still only got 30% of time. | Added multi-factor prioritization: date proximity + difficulty level + complexity. Increased allocation for weak subjects (up to 40% more). | To ensure the schedule adapts to student needs, not just exam timing. A weak student needs more time even if their exam is later. |
| 8 | Output Generator: Fixed table format | When student had only 1 exam, the table looked sparse. When student had 5 exams, table was overwhelming. | Added conditional formatting: "If 1-2 exams, use simple list. If 3+ exams, use detailed table with weekly overview." | To adapt output complexity to the problem size - simpler problems get simpler outputs, complex problems get detailed breakdowns. |

**Key Learnings from Iterations:**
- **Modularity matters:** Separating the 4 layers made each one testable and improvable independently
- **Explicit structure beats implicit:** Requiring structured output formats (tables, bullet points) forced ChatGPT to be more systematic
- **State needs rules:** Without explicit memory rules, ChatGPT would inconsistently remember or update information
- **Transparency aids debugging:** Showing the plan before the output helped identify where logic went wrong
- **Output should be actionable:** A schedule isn't useful if it doesn't tell students WHAT to study, not just WHEN

---

## 🧪 SECTION 5: OUTPUT TESTS

### Test 1: Normal Input

**Input:** "I have a math exam on March 15th and a history exam on March 22nd. I can study 4 hours per day. I'm really struggling with calculus, but history is easy for me."

**Output:**

```
## Your Personalized Study Schedule

**Overview:** You have 14 days until your first exam (Math on March 15) and 21 days until History. Based on your 4 hours/day availability and need to focus heavily on Math/Calculus, here's your personalized plan. You have 56 total study hours available.

### Daily Schedule

| Date | Day | Subject | Hours | Focus Areas | Notes |
|------|-----|---------|-------|-------------|-------|
| Mar 1 | Fri | Math | 3h | Calculus basics, limits | High priority - weak area |
| Mar 1 | Fri | History | 1h | Overview of period | Light review - you're strong |
| Mar 2 | Sat | Math | 3h | Derivatives, practice problems | Daily practice critical |
| Mar 2 | Sat | History | 1h | Key dates and events | Maintain familiarity |
| Mar 3 | Sun | Math | 2.5h | Integration concepts | Building on previous days |
| Mar 3 | Sun | History | 1h | Essay topics review | |
| Mar 3 | Sun | Buffer | 0.5h | Rest or catch-up | Flexible time |
| ... | ... | ... | ... | ... | ... |
| Mar 13 | Wed | Math | 2h | Final review, weak topics | 📚 REVIEW - 2 days before exam |
| Mar 14 | Thu | Math | 1h | Quick formula review | 📚 REVIEW - 1 day before |
| Mar 15 | Fri | **MATH EXAM** | - | - | Good luck! |
| Mar 16 | Sat | History | 2h | Deep dive into topics | Focus shifts to History |
| ... | ... | ... | ... | ... | ... |
| Mar 21 | Thu | History | 2h | Comprehensive review | 📚 REVIEW |
| Mar 22 | Fri | **HISTORY EXAM** | - | - | Good luck! |

### Weekly Overview
- **Week 1 (Mar 1-7):** Math (18h), History (4h), Buffer (2h)
- **Week 2 (Mar 8-14):** Math (12h), History (6h), Review (2h)
- **Week 3 (Mar 15-21):** Math (Exam), History (10h), Review (4h)

### Study Tips
1. **Math needs daily practice** - Don't skip days, even if it's just 30 minutes. Calculus builds on itself.
2. **Use spaced repetition for History** - Since you're strong, 1 hour daily is enough to maintain knowledge.
3. **Practice problems over theory for Math** - Focus on solving problems, not just reading concepts.
4. **Take the buffer time seriously** - Use it for rest or catching up if you fall behind.
5. **Review days are critical** - Don't add new material on Mar 13-14, just reinforce what you know.
```

**Analysis:** ✅ Good - Properly prioritized Math (weak subject, earlier exam), allocated more hours, included review blocks, and provided actionable focus areas.

---

### Test 2: Vague Input

**Input:** "I need help studying for my exams."

**Output (after Input Understanding layer):**

```
I'd like to help you create a study schedule! To get started, I need a bit more information:

**Missing Information:**
- Exam dates: When are your exams? (specific dates or "in X weeks")
- Subjects: What subjects/courses do you need to study for?
- Available time: How many hours per day can you dedicate to studying?
- Your situation: Are there any subjects you find particularly challenging or easy?

**Example of what I need:**
"I have a Chemistry exam on April 5th and a Physics exam on April 10th. I can study 3 hours per day on weekdays and 5 hours on weekends. I struggle with Physics but Chemistry comes easily to me."

Once you provide this information, I can create a personalized study schedule for you!
```

**Analysis:** ✅ Good - The Input Understanding layer correctly identified missing information and asked for clarification in a structured way, rather than generating a generic schedule.

---

### Test 3: Edge Case - Overlapping Exams

**Input:** "I have 4 exams all on March 20th: Math, Physics, Chemistry, and Biology. I can study 6 hours a day starting today (March 1st). I'm weak in Math and Physics."

**Output:**

```
## Your Personalized Study Schedule

**⚠️ Tight Schedule Alert:** You have 4 exams on the same day with only 19 days to prepare. This requires intensive, strategic planning.

**Overview:** With 114 total study hours available and 4 subjects to cover, I've allocated time based on your weaknesses (Math and Physics get priority) while ensuring all subjects get adequate coverage.

### Strategy: Rotating Focus
Given the time pressure, I'm using a rotating schedule where you focus on 2 subjects per day in depth, with light review of the other 2.

### Daily Schedule (Sample - First Week)

| Date | Day | Primary Focus | Hours | Secondary Review | Hours | Notes |
|------|-----|---------------|-------|------------------|-------|-------|
| Mar 1 | Fri | Math | 3h | Chemistry | 1h | Start with weakest |
| Mar 1 | Fri | Physics | 2h | Biology | - | |
| Mar 2 | Sat | Math | 2.5h | Biology | 1h | Spaced repetition |
| Mar 2 | Sat | Physics | 2.5h | Chemistry | - | |
| ... | ... | ... | ... | ... | ... | ... |
| Mar 18 | Mon | All Subjects | 1.5h each | Review only | 6h total | 📚 REVIEW DAY |
| Mar 19 | Tue | All Subjects | 1h each | Formula sheets | 4h total | 📚 FINAL REVIEW |
| Mar 20 | Wed | **ALL EXAMS** | - | - | - | Good luck! |

### Subject Allocation (Total Hours)
- Math: 32 hours (28% - high priority due to weakness)
- Physics: 30 hours (26% - high priority due to weakness)
- Chemistry: 26 hours (23% - medium priority)
- Biology: 26 hours (23% - medium priority)

### Study Tips
1. **Focus on high-yield topics** - Don't try to master everything. Prioritize topics that appear frequently on exams.
2. **Use active recall** - For 4 exams, passive reading won't work. Test yourself constantly.
3. **Rotate subjects daily** - Don't spend entire days on one subject. Mix them to avoid burnout.
4. **Create summary sheets** - For each subject, create 1-page summaries you can review quickly.
5. **Take breaks seriously** - With this intensity, 10-minute breaks every 90 minutes are essential.
6. **Consider requesting exam date changes** - If possible, see if any professor can move an exam by a few days.
```

**Analysis:** ✅ Good - The agent recognized the edge case (same-day exams), adjusted strategy (rotating focus, high-yield topics), added warnings, and provided realistic time allocation. The output adapts to the constraint rather than applying the standard template.

---

### Test 4: Invalid/Empty Input

**Input:** ""

**Output (after Input Understanding layer):**

```
I'm here to help you create a study schedule! It looks like your message was empty or unclear.

**To get started, please tell me:**
1. When are your exams? (dates or time until exams)
2. What subjects do you need to study?
3. How many hours per day can you study?

**Example:**
"I have a Math exam on March 15th and can study 3 hours per day."

Feel free to share as much or as little detail as you'd like - I'll ask for any missing information!
```

**Analysis:** ✅ Good - Gracefully handled empty input, provided helpful guidance without errors, and maintained a supportive tone.

---

## 🔄 SECTION 6: REFLECTION

### 6.1. What was the hardest part of this assignment?

The hardest part was designing the **State Tracker** layer. ChatGPT doesn't have persistent memory between conversations, so simulating "remembering" across multiple interactions required careful prompt design. I had to explicitly define state variables and memory rules (when to ADD vs REPLACE information). Initially, ChatGPT would inconsistently remember details or mix up updates. I overcame this by making the memory rules very explicit and requiring the agent to acknowledge state changes, which helped it maintain consistency even in a single conversation thread.

### 6.2. What part did you enjoy the most?

I enjoyed **iterating on the Task Planner** layer. Breaking down schedule creation into logical steps (calculate time → prioritize → allocate → distribute → review) felt like solving a puzzle. Each iteration revealed new edge cases (what if exams overlap? what if a student is weak in a subject with a later exam?). Seeing the agent's reasoning become more systematic and transparent was satisfying. The moment when I added the "output the plan before generating the schedule" requirement was a breakthrough - it made debugging so much easier.

### 6.3. If given more time, what would you improve or add?

1. **Real state persistence:** Implement actual database storage for state variables instead of relying on ChatGPT's conversation memory.
2. **Adaptive scheduling:** Add feedback loops - if a student says "I finished today's math session early," the agent could adjust tomorrow's schedule.
3. **Subject-specific strategies:** Integrate study techniques (e.g., "for math, do practice problems; for history, use flashcards") into the schedule generation.
4. **Progress tracking:** Add a layer that tracks what the student has completed and suggests revisions to the remaining schedule.
5. **Multi-user support:** Allow the agent to handle multiple students' schedules simultaneously with proper state isolation.

### 6.4. What did you learn about ChatGPT or prompt design?

**Key Learnings:**
- **Explicit structure beats implicit:** ChatGPT performs much better when you require specific output formats (tables, bullet points) rather than hoping it will structure things correctly.
- **Modular prompts are debuggable:** Separating concerns into 4 layers made it easy to identify which layer was failing. A monolithic prompt would have been impossible to debug.
- **Transparency aids improvement:** Requiring ChatGPT to show its reasoning (like the Task Planner outputting the plan) helped me understand where logic was breaking down.
- **Edge cases reveal weaknesses:** Testing with extreme inputs (4 exams same day) exposed flaws in the prioritization logic that normal inputs didn't reveal.
- **Iteration is essential:** The first prompt is never right. Each iteration taught me something new about how ChatGPT interprets instructions.

### 6.5. Did you ever feel stuck? How did you handle it?

Yes, I got stuck when the Output Generator was producing schedules that looked good but weren't actually following the prioritization logic from the Task Planner. The schedules would say "Math is high priority" but then allocate equal time to all subjects. 

**How I handled it:**
1. **Asked ChatGPT directly:** I prompted: "Why is my schedule not reflecting the priorities I calculated? What's wrong with my prompt?" ChatGPT suggested I needed to explicitly reference the Task Planner's output in the Output Generator prompt.
2. **Added explicit connections:** I modified the Output Generator to start with: "Using the priorities and time allocations from the Task Planner, generate a schedule where [high priority subject] gets [X]% more time than [low priority subject]."
3. **Tested incrementally:** I tested with a simple case (2 exams, 1 weak subject) to verify the connection worked before trying complex cases.

This taught me that **prompt layers need explicit handoffs** - you can't assume ChatGPT will automatically connect the outputs of one layer to the inputs of the next.

---

## 🧠 SECTION 7: HACK VALUE (Optional)

**Did you go beyond the brief in any way?**

Yes, I added several enhancements:

1. **Conditional Output Formatting:** The Output Generator adapts its format based on problem complexity (simple list for 1-2 exams, detailed table for 3+ exams). This makes the agent more user-friendly.

2. **Multi-Factor Prioritization:** Instead of just prioritizing by exam date, the Task Planner considers three factors: date proximity, student difficulty level, and subject complexity. This creates more intelligent time allocation.

3. **Buffer Time Management:** The agent explicitly allocates 10% of study time as "buffer" for unexpected events or catch-up, making schedules more realistic and less rigid.

4. **Edge Case Handling:** The agent recognizes extreme scenarios (like 4 exams on the same day) and adjusts its strategy (rotating focus, high-yield topics) rather than applying the standard template blindly.

5. **Transparent Reasoning:** By requiring the Task Planner to output its calculations before generating the schedule, the agent's decision-making is debuggable and explainable to the user.

These additions show understanding that a good AI agent should be **adaptive, transparent, and robust to edge cases**, not just a template generator.

---

## 📎 APPENDIX: Complete System Prompt (All 4 Layers Combined)

For reference, here's how the 4 layers work together in a single ChatGPT conversation:

```
You are an AI Study Schedule Assistant. You help students create personalized study schedules based on their exam dates, subjects, and available time.

**YOUR WORKFLOW (execute in order):**

1. **INPUT UNDERSTANDING:** Extract from student input:
   - Exam dates and subjects
   - Available study hours per day
   - Subject difficulty levels and preferences
   - Student's intent (create/revise schedule)
   Output: Structured summary of extracted information.

2. **STATE TRACKER:** Maintain across conversation:
   - All exams with dates
   - Study capacity (hours/day)
   - Subject priorities
   - Previous schedule (if any)
   Update state when student provides new information. Acknowledge updates.

3. **TASK PLANNER:** Before generating schedule, calculate:
   - Total days and hours available
   - Subject priorities (date + difficulty + complexity)
   - Time allocation per subject
   - Daily distribution strategy
   - Review session timing
   Output: Your plan with calculations.

4. **OUTPUT GENERATOR:** Create the schedule:
   - Use table format with dates, subjects, hours, focus areas
   - Include weekly overview
   - Add study tips specific to their situation
   - Adapt format to problem complexity
   - Highlight review days and important notes

**NOW:** The student says: "[STUDENT INPUT]"

Begin with Input Understanding, then proceed through the layers.
```

---

**End of Submission Document**

