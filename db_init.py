import sqlite3
import os
import re

DB = os.path.join(os.path.dirname(__file__), "college_chatbot.db")

# ============================================================
# SMART UG/PG ANSWER LOGIC (AUTO DETECTION)
# ============================================================

UG_LIST = """UG Departments:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)"""

PG_LIST = """PG Departments:
• M.Tech in Computer Science & Engineering
• M.Tech in Structural Engineering
• M.Tech in Thermal/Design Engineering
• M.Tech in Microelectronics & Control Systems
• MBA (Master of Business Administration)
• MCA (Master of Computer Applications)"""

UG_KEYS = [r"\bug\b", r"undergraduate", r"\bbe\b", r"ug branches?", r"ug departments?"]
PG_KEYS = [r"\bpg\b", r"postgraduate", r"m\.?tech", r"mba", r"mca"]
BOTH_KEYS = [r"ug and pg", r"\bboth\b", r"all departments", r"all programs"]

def smart_department_answer(user_q: str, default_answer: str):
    q = user_q.lower().strip()

    # Both
    for p in BOTH_KEYS:
        if re.search(p, q):
            return UG_LIST + "\n\n" + PG_LIST

    # PG
    for p in PG_KEYS:
        if re.search(p, q):
            return PG_LIST

    # UG
    for p in UG_KEYS:
        if re.search(p, q):
            return UG_LIST

    # Generic department query → UG only
    if "department" in q or "branch" in q:
        return UG_LIST

    return default_answer

# ============================================================
# DATABASE INITIALIZATION
# ============================================================

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    # Create tables
    c.execute("""CREATE TABLE IF NOT EXISTS faqs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        answer TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS unanswered (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )""")

    # --------------------------------
    # FULL DATASET INSERT BEGINS
    # (your dataset exactly as provided)
    # --------------------------------

    sample = [
        

        # Basic Info
        ("college name", "The college is BLDEA’s V.P. Dr. P.G. Halakatti College of Engineering & Technology (BLDEACET), Vijayapura, Karnataka."),
        ("college address", "BLDEACET is located at Ashram Road, Vijayapura – 586103, Karnataka, India."),
        ("contact number", "You can contact BLDEACET at 08352-261120 or mobile: 9513398031 / 9513398032 (Admissions Cell)."),
        ("email", "For enquiries: info@bldeacet.ac.in or admissions@bldeacet.ac.in."),
        ("affiliation", "BLDEACET is affiliated to Visvesvaraya Technological University (VTU), Belagavi."),
        ("approvals", "The college is approved by AICTE and accredited by NBA and NAAC."),
        ("campus size", "BLDEACET campus spreads over about 14.09 acres with academic blocks, hostels, library, labs, and sports facilities."),

        # Admissions
        ("admission process", "Admissions are based on 12th/PUC marks. Students may need CET/COMED-K or college entrance test."),
        ("eligibility for BE", "Pass 12th/PUC with Physics & Mathematics + one optional subject; minimum 45% (40% for SC/ST)."),
        ("admission for PG courses", "MBA/MCA require bachelor’s degree with 50% (45% for SC/ST/Category-I Karnataka)."),
        ("management quota fee", "For 2025–26, CSE management quota fee is ₹3,60,000; others may be lower."),
        ("seat allotment test", "If no CET/COMED-K, you may need BLDEACET entrance test."),

        # Departments (multiple question variants — standardized answer)
        ("How many departments does our college have?",
         """We have 9 major undergraduate departments and about 12–15 total academic departments including PG and supporting sections."""
        ),
        ("Total departments in this college?",
         """The college has 9 core undergraduate departments and around 12–15 departments overall."""
        ),
        ("Can you tell me how many departments are there?",
         """There are 9 main UG departments, and in total nearly 12–15 academic departments when PG programs are included."""
        ),
        ("What is the count of departments in our institute?",
         """Our institute offers 9 UG branches and roughly 12–15 departments in all."""
        ),
        ("Number of departments available in this college?",
         """There are 9 primary undergraduate departments, with the full academic structure having about 12–15 departments."""
        ),
        ("How many academic departments are offered here?",
         """This college provides 9 core UG departments and approximately 12–15 departments overall."""
        ),
        ("Departments count in our engineering college?",
         """We have 9 main branches at UG level and nearly 12–15 departments including PG specializations."""
        ),
        ("How many branches/departments exist in the college?",
         """The college runs 9 UG engineering/architecture departments and around 12–15 total departments."""
        ),
        ("What is the total number of UG departments?",
         """There are 9 undergraduate departments, while the overall academic departments total around 12–15."""
        ),
        ("Could you list how many departments the college has?",
         """The college has 9 UG departments and about 12–15 departments in total including PG and support departments."""
        ),

        # Courses / Facilities
        ("courses offered", "BE in Civil, Mechanical, ECE, EEE, CSE, CSE-AIML, CSE-DS, ISE, B.Arch, M.Tech, MBA, MCA."),
        ("CSE program details", "CSE is a 4-year program with modern labs and AI/ML opportunities."),
        ("infrastructure labs", "Departments have ICT-enabled laboratories including research and project labs."),
        ("computer facilities", "1300+ computers with high-speed Wi-Fi."),
        ("library facilities", "Library is ~3000 sq.m with 450 seating capacity, journals and e-resources."),
        ("internet & wifi access", "Campus-wide internet and Wi-Fi access for students and staff."),

        # UG & PG standardized lists (canonical; used by all department-list QAs)
        ("What are the UG and PG departments in our college?",
         """UG Departments:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)

PG Departments:
• M.Tech in Computer Science & Engineering
• M.Tech in Structural Engineering
• M.Tech in Thermal/Design Engineering
• M.Tech in Microelectronics & Control Systems
• MBA (Master of Business Administration)
• MCA (Master of Computer Applications)"""
        ),

        ("List all UG and PG programs available.",
         """UG Programs:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)

PG Programs:
• M.Tech – Computer Science & Engineering
• M.Tech – Structural Engineering
• M.Tech – Thermal/Design Engineering
• M.Tech – Microelectronics & Control Systems
• MCA (Master of Computer Applications)
• MBA (Master of Business Administration)"""
        ),

        ("Can you give me the list of UG and PG departments?",
         """UG Departments:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)

PG Departments:
• M.Tech in Computer Science & Engineering
• M.Tech in Structural Engineering
• M.Tech in Thermal/Design Engineering
• M.Tech in Microelectronics & Control Systems
• MBA (Master of Business Administration)
• MCA (Master of Computer Applications)"""
        ),
("What UG programs are offered?",
     "UG Programs:\n• Computer Science & Engineering (CSE)\n• CSE – AI & Machine Learning (AIML)\n• Information Science & Engineering (ISE)\n• Electronics & Communication Engineering (ECE)\n• Electrical & Electronics Engineering (EEE)\n• Mechanical Engineering (ME)\n• Automobile Engineering\n• Civil Engineering\n• Architecture (B.Arch)"),

    ("List all undergraduate courses available.",
     "Undergraduate Programs:\n• CSE\n• AIML\n• ISE\n• ECE\n• EEE\n• Mechanical Engineering\n• Automobile Engineering\n• Civil Engineering\n• B.Arch"),

    ("Which UG degrees does the college offer?",
     "UG Degree Programs:\n• Computer Science & Engineering\n• AI & Machine Learning\n• Information Science Engineering\n• Electronics & Communication Engineering\n• Electrical & Electronics Engineering\n• Mechanical Engineering\n• Automobile Engineering\n• Civil Engineering\n• Architecture"),

    ("Can you list all UG programs?",
     "UG Courses:\n• CSE\n• AIML\n• ISE\n• ECE\n• EEE\n• ME\n• Automobile Engineering\n• Civil Engineering\n• Architecture"),

    ("What are the undergraduate options available?",
     "UG Options:\n• Computer Science Engineering\n• AI & ML\n• Information Science Engineering\n• Electronics & Communication Engineering\n• Electrical & Electronics Engineering\n• Mechanical Engineering\n• Automobile Engineering\n• Civil Engineering\n• B.Arch"),

    # ---------------- PG PROGRAM VARIATIONS ----------------
    ("What PG programs does the college offer?",
     "PG Programs:\n• M.Tech – Computer Science & Engineering\n• M.Tech – Structural Engineering\n• M.Tech – Thermal/Design Engineering\n• M.Tech – Microelectronics & Control Systems\n• MCA – Master of Computer Applications\n• MBA – Master of Business Administration"),

    ("List all postgraduate courses available.",
     "Postgraduate Programs:\n• M.Tech in CSE\n• M.Tech in Structural Engineering\n• M.Tech in Thermal/Design\n• M.Tech in Microelectronics & Control Systems\n• MCA\n• MBA"),

    ("Which PG degrees are offered by the institution?",
     "PG Degree Programs:\n• M.Tech (CSE)\n• M.Tech (Structural)\n• M.Tech (Thermal/Design)\n• M.Tech (Microelectronics & Control Systems)\n• MCA\n• MBA"),

    ("Provide the list of all PG programs.",
     "PG Courses:\n• M.Tech – CSE\n• M.Tech – Structural\n• M.Tech – Thermal/Design\n• M.Tech – Microelectronics & Control Systems\n• MCA\n• MBA"),

    ("What postgraduate options are available?",
     "PG Options:\n• M.Tech in Computer Science & Engineering\n• M.Tech in Structural Engineering\n• M.Tech in Thermal/Design Engineering\n• M.Tech in Microelectronics & Control Systems\n• MCA\n• MBA"),

        ("Provide separate lists of UG and PG offerings.",
         """UG Offerings:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)

PG Offerings:
• M.Tech in Computer Science & Engineering
• M.Tech in Structural Engineering
• M.Tech in Thermal/Design Engineering
• M.Tech in Microelectronics & Control Systems
• MBA (Master of Business Administration)
• MCA (Master of Computer Applications)"""
        ),

        ("Which are the UG branches and which are the PG courses?",
         """UG Branches:
• Computer Science & Engineering (CSE)
• CSE – AIML
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)

PG Courses:
• M.Tech in Computer Science & Engineering
• M.Tech in Structural Engineering
• M.Tech in Thermal/Design Engineering
• M.Tech in Microelectronics & Control Systems
• MBA (Master of Business Administration)
• MCA (Master of Computer Applications)"""
        ),

        # Department single-liners and variations (duplicates kept — standardized answer reused)
        ("What are the departments available in our college?",
         """Departments:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)"""
        ),

        ("Can you show the list of all departments?",
         """Departments:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)"""
        ),

        ("Which engineering departments are offered?",
         """Engineering Departments:
• Computer Science & Engineering (CSE)
• CSE – AIML
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering"""
        ),

        ("What branches can I apply for in BE?",
         """BE Branches available:
• Computer Science & Engineering (CSE)
• CSE – AI & ML (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering"""
        ),

        ("Give me the full department list of this college.",
         """Full department list:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)"""
        ),

        ("How many and which departments does the college offer?",
         """The college offers 9 main departments:
• Computer Science & Engineering (CSE)
• CSE – AIML
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)"""
        ),

        ("Show me the list of UG engineering programs.",
         """UG Engineering Programs:
• Computer Science & Engineering (CSE)
• CSE – AIML
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering"""
        ),

        ("What departments are offered for undergraduate students?",
         """Undergraduate Departments:
• Computer Science & Engineering (CSE)
• CSE – AIML
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)"""
        ),

        ("Provide me a list of all the academic departments.",
         """Academic Departments:
• Computer Science & Engineering (CSE)
• CSE – Artificial Intelligence & Machine Learning (AIML)
• Information Science & Engineering (ISE)
• Electronics & Communication Engineering (ECE)
• Electrical & Electronics Engineering (EEE)
• Mechanical Engineering (ME)
• Automobile Engineering
• Civil Engineering
• Architecture (B.Arch)"""
        ),

        # Hostels & Facilities
        ("hostel facility", "Separate boys' and girls' hostels with mess facilities and 24/7 security."),
        ("hostel capacity", "Boys hostel has around 142 rooms accommodating approximately 426 students."),
        ("hostel amenities",
         """Hostel amenities:
• Water supply
• Mess and dining facilities
• Recreation rooms
• CCTV surveillance
• Medical support"""
        ),
        ("hostel fees", "Around ₹45,000 per year (approximate; subject to change)."),
        ("canteen & cafeteria", "Open kitchen cafeteria providing breakfast, lunch and snacks."),
        ("canteen menu", "Menu is updated weekly by the cafeteria management."),
        ("canteen timing", "Typically open from 9:00 AM to 6:00 PM on working days."),

        # Sports & Campus Life
        ("sports & gym",
         """Sports & Gym facilities:
• Cricket
• Football
• Basketball
• Gymnasium
• Indoor/outdoor games"""
        ),
        ("sports registration", "Register for sports activities at the Physical Education department."),
        ("sports room", "Sports and equipment room located near the indoor stadium."),
        ("student clubs & activities", "Tech clubs, cultural clubs, innovation cells, and sports clubs organize regular events."),
        ("innovation & startup support", "An incubation center supports student startups and mentoring."),
        ("seminars & workshops", "Departments regularly conduct seminars, workshops and industrial visits."),
        ("events and festivals", "Technical and cultural fests are held annually; dates are notified on the notice board and website."),

        # Exam Cell & Academics
        ("exam schedule", "Exam schedule is uploaded on the college notice board and official website."),
        ("marksheet issue", "Contact the Exam Cell for issuance of marksheets and related queries."),
        ("revaluation & backlog exams", "Students may apply for revaluation and appear for backlog/fast-track examinations as per VTU rules."),
        ("internal marks", "Internal marks are calculated from tests, assignments and attendance."),
        ("exam timetable", "Exam timetables are announced on the website and departmental notice boards."),
        ("exam syllabus", "Syllabus is available on the VTU website and college departmental pages."),
        ("result date", "Results are published on the college website and VTU portal."),
        ("subjects for cse 5th sem",
         """CSE 5th Semester Subjects:
• BCS501
• BCS502
• BCS503
• BCS504
• BCS505
• BCS506"""
        ),
        ("project guide", "Project guides are assigned by the department faculty based on project area and availability."),

        # Administration & General Info
        ("official website", "Visit http://bldeacet.ac.in for official notifications, circulars and contact details."),
        ("admission office", "Admission office is located near the main entrance of the college."),
        ("office location", "Administrative offices are on the ground floor of the main academic block."),
        ("staff room", "Department staff rooms are located on the first floor of each department block."),
        ("holiday list", "Holiday list is published annually and is available on the college website."),
        ("today holiday", "Check the official holiday list on the website or the notice board to confirm if today is a holiday."),
        ("what is the college timing", "The standard college timing is 9:00 AM to 4:00 PM on working days."),
        ("when does college start", "Regular classes generally start at 9:00 AM."),
        ("what is the dress code", "Formal attire is recommended; specific departments may have uniform requirements for labs."),
        ("is uniform compulsory", "Yes, students are expected to follow the college uniform policy when specified."),
        ("how many attendance required", "Minimum 75% attendance is required to appear for end-semester examinations."),
        ("how to apply for leave", "Apply on the college portal or submit a handwritten application to the class teacher/office."),
        ("who is the principal", "Dr. Manjunatha. P."),

        # Events & Student Council
        ("student council", "Student council represents the student body and organizes student-related activities."),
        ("cultural fest", "Cultural fest is usually held in February; dates are announced every academic year."),
        ("tech fest", "Technical fest showcases student projects, workshops, and competitions."),
        ("ptm date", "Parent-Teacher Meeting (PTM) dates are announced by departments and published on the notice board."),

        # VTU Syllabus & Rules
        ("What syllabus does BLDEACET follow?", "BLDEACET follows the VTU (Visvesvaraya Technological University) B.E. Scheme & Syllabus as per the applicable academic year and scheme."),
        ("Where can I download the official VTU syllabus?", "The official VTU syllabus and scheme can be downloaded from the VTU website under Scheme & Syllabus section."),
        ("Are the first two semesters common for all branches?", "Yes, the first two semesters are typically common for all engineering branches."),
        ("When do branch-specific subjects start?", "Branch-specific subjects usually begin from the 3rd semester onwards."),
        ("How many credits required for B.E?", "Typically around 160 credits are required for the B.E. degree depending on the scheme."),
        ("What is CBCS?", "Choice Based Credit System (CBCS) allows students to choose from core, elective and open elective subjects."),
        ("What are professional electives?", "Professional electives are advanced subjects specific to a student's branch."),
        ("What are open electives?", "Open electives are interdisciplinary subjects that students may choose from other departments."),
        ("How many electives required?", "Typically 3–5 professional electives and 1–2 open electives as per the scheme."),
        ("Are labs mandatory?", "Yes, laboratory sessions and lab examinations are mandatory as per VTU norms."),
        ("What is passing criteria?", "Passing criteria generally requires 40% in internal assessments and 40% in external exams with the overall passing marks as per VTU regulations."),
        ("How are internals calculated?", "Internal marks typically include tests, assignments, quizzes and attendance components."),
        ("How to calculate SGPA/CGPA?", "SGPA = Σ(Credit × Grade Point) / Total Credits for the semester. CGPA is the weighted average across semesters."),
        ("Where to find model papers?", "Model question papers and resources are available on the VTU official website."),
        ("What is theory exam pattern?", "VTU follows a module-wise pattern with objective and descriptive questions as per the scheme."),
        ("How are lab exams conducted?", "Lab exams are conducted with internal and external examiners; details are decided by the department and VTU."),
        ("What are mini projects?", "Mini projects are small guided projects undertaken typically in 5th/6th semesters to develop practical skills."),
        ("How final project evaluated?", "Final project evaluation includes internal assessment, external viva voce and project reports as per VTU guidelines."),
        ("Is internship mandatory?", "Yes, internships are generally mandatory and scheduled as per the academic scheme."),
        ("How often VTU updates syllabus?", "VTU updates syllabus periodically and releases circulars for new schemes."),
        ("What if syllabus changes mid-degree?", "Students generally follow the scheme under which they were admitted; transitional provisions are provided by VTU."),
        ("Maximum duration to complete B.E?", "Maximum allowed duration is based on VTU rules including grace years; check the scheme document for specifics."),
        ("Can student reappear?", "Yes, students can appear for supplementary or backlog exams as per VTU rules."),
        ("How revaluation works?", "Students can apply for revaluation or challenge revaluation within the prescribed window after results."),
        ("Is there grace marks?", "Grace marks policies are governed by VTU and communicated via circulars."),
        ("Attendance rules?", "Minimum 75% attendance required to be eligible for end-semester exams, subject to condonation rules."),
        ("Where to check VTU circulars?", "VTU circulars and notifications are available on the VTU website under 'Circulars' and 'Notifications'."),
        ("How to apply for transcripts?", "Apply for transcripts through the college exam section as per the procedure provided by VTU and college."),
        ("VTU plagiarism rules?", "VTU enforces anti-plagiarism measures for project reports and dissertations; follow the prescribed norms."),
        ("What if marksheet has error?", "Report any discrepancy to the Exam Cell immediately for correction."),
        ("Are non-credit courses mandatory?", "Certain non-credit courses (e.g., Constitution, EVS) are prescribed and must be completed as per the scheme."),
        ("Where to check exam form dates?", "Exam form submission dates are published via VTU circulars and college announcements."),
        ("How credit transfer works?", "Credit transfer follows VTU norms; students should contact the exam section for formalities."),

        # CSE specifics
        ("what is the scheme for cse branch", "CSE follows VTU 2022 CBCS & OBE scheme (where applicable)."),
        ("how many credits required to pass cse", "Typically 160 credits are required for the CSE degree under the current scheme."),
        ("what are cse core subjects",
         """CSE Core Subjects:
• Data Structures
• Algorithms
• Database Management Systems
• Operating Systems
• Computer Networks
• Object Oriented Programming
• Software Engineering
• Web Technologies"""
        ),
        ("cse 5th sem subjects",
         """CSE 5th Semester Subjects:
• Algorithms
• Computer Networks
• Database Management Systems
• Professional Elective-I
• Open Elective-I"""
        ),
        ("cse labs",
         """CSE Labs:
• Data Structures Lab
• Web Technologies Lab
• DBMS Lab
• Python Lab
• Network Lab"""
        ),
        ("is internship mandatory in cse", "Yes, internship is mandatory and scheduled as per the academic rules, usually in semester 6 or 7."),
        ("when does internship happen in cse", "Internships typically occur after the 3rd year or during semester 6/7 depending on the placement/internship policy."),
        ("cse mini project", "Mini project is usually required in 5th or 6th semester to demonstrate practical skills."),
        ("cse final year project rules", "Final year projects follow VTU OBE guidelines including project proposal, mid-evaluation and final evaluation with viva."),
        ("cse elective subjects",
         """CSE Electives:
• Artificial Intelligence
• Machine Learning
• Cloud Computing
• Cybersecurity
• Internet of Things (IoT)
• Blockchain"""
        ),
        ("attendance required for cse labs", "Practical attendance requirements are typically higher (e.g., 85% for lab sessions) as per departmental rules."),
        ("cse semester pattern", "Evaluation includes internals, lab assessments, and end-semester theory exams."),
        ("internal marks for cse subjects", "Internal assessment often totals 30 marks (example: 20 marks for tests + 10 marks for assignments)."),
        ("lab exam pattern in cse", "Lab exams are usually evaluated with internal and external examiners and are often 50 marks external."),
        ("can cse choose open elective from other branches", "Yes, students may choose approved open electives from other departments."),
        ("programming languages taught in cse",
         """Programming languages taught in CSE:
• C
• C++
• Java
• Python
• SQL
• HTML
• JavaScript"""
        ),
        ("is python taught in cse", "Yes, Python is included in the curriculum and lab work."),
        ("difference between professional elective and open elective", "Professional electives are branch-specific; open electives can be chosen from other departments."),
        ("cse project domains",
         """CSE Project Domains:
• Artificial Intelligence
• Machine Learning
• Web Development
• Mobile Development
• Cloud Computing
• Cybersecurity"""
        ),
        ("total labs in cse degree", "Typically 12–14 labs across the degree (depends on scheme and electives)."),
        ("what is the coding requirement for cse", "Strong coding and problem-solving skills are expected; programming assignments are integral."),
        ("cse placement opportunities", "High placements in IT and product companies including internships and campus drives."),

        # AIML specifics
        ("what is the scheme for aiml branch", "AIML follows the VTU 2022 CBCS & OBE scheme (where applicable)."),
        ("how many credits required for aiml", "Typically 160 credits are required for the AIML degree."),
        ("core subjects in aiml",
         """AIML Core Subjects:
• Artificial Intelligence
• Machine Learning
• Deep Learning
• Data Science
• Python Programming
• Algorithms
• Statistics"""
        ),
        ("aiml 3rd sem subjects",
         """AIML 3rd Semester Subjects:
• Data Structures & Algorithms
• Python Programming
• Discrete Mathematics
• Digital Systems
• Basics of AI"""
        ),
        ("aiml 4th sem subjects",
         """AIML 4th Semester Subjects:
• Algorithms
• Database Management Systems
• Object Oriented Programming
• Probability & Statistics
• AI Foundation Subjects"""
        ),
        ("aiml 5th sem subjects",
         """AIML 5th Semester Subjects:
• Machine Learning
• Operating Systems
• Computer Networks
• Professional Elective-I
• Open Elective-I"""
        ),
        ("aiml labs",
         """AIML Labs:
• Python Lab
• Data Structures Lab
• Machine Learning Lab
• Deep Learning Lab
• AI Mini Project Lab"""
        ),
        ("what programming languages taught in aiml",
         """Programming languages taught in AIML:
• Python
• C
• Java
• R"""
        ),
        ("is python important for aiml", "Yes, Python is essential for AIML and commonly used in assignments and labs."),
        ("aiml electives",
         """AIML Electives:
• Natural Language Processing (NLP)
• Computer Vision
• Robotics
• Big Data
• Cloud AI"""
        ),
        ("aiml mini project", "Mini project is typically in 5th/6th semester to apply AI/ML concepts."),
        ("aiml internship requirement", "Internship is mandatory and scheduled similar to CSE."),
        ("aiml project domains",
         """AIML Project Domains:
• Natural Language Processing (NLP)
• Computer Vision
• Deep Learning
• Speech Processing
• Data Analytics"""
        ),
        ("attendance required for aiml labs", "Typically 85% attendance required for practical sessions."),
        ("internal marks for aiml", "Internal evaluation usually comprises tests, assignments and lab performance totaling internal marks."),
        ("lab exam pattern aiml", "Lab exams generally have internal and external evaluation components."),
        ("can aiml students take open electives from other branches", "Yes, approved open electives from other departments are allowed."),
        ("future scope of aiml branch", "High demand in AI & ML fields across industry and research."),
        ("aiml placement opportunities", "Placements typically include roles in AI labs, software companies, data science teams."),
        ("is aiml better than cse", "AIML is more specialized in AI/ML while CSE offers a broader computer science foundation."),
        ("tools used in aiml",
         """AIML Tools:
• TensorFlow
• PyTorch
• Jupyter Notebooks
• scikit-learn"""
        ),
        ("projects required for final year aiml", "A final year AI/ML project is typically required and evaluated per VTU guidelines."),

        # ISE specifics
        ("What is the focus of ISE?", "Information systems design, software engineering, databases, networking and information management."),
        ("Difference between CSE and ISE?", "ISE focuses more on information systems, applications, and management aspects compared to the broader CSE syllabus."),
        ("Programming languages for ISE",
         """Programming languages for ISE:
• Python
• Java
• C
• SQL"""
        ),
        ("ISE labs",
         """ISE Labs:
• DBMS Lab
• Web Technologies Lab
• Networks Lab"""
        ),
        ("Is math required for ISE?", "Yes, but typically slightly lighter compared to CSE."),
        ("ISE internship mandatory?", "Yes, internships are mandatory as per the scheme."),
        ("ISE electives", "Electives may include ERP, Data Analytics, Cloud Computing."),
        ("Scoring subjects in ISE", "Web Technologies and DBMS generally score well."),
        ("Career opportunities for ISE", "Roles include software developer, system analyst, database administrator."),
        ("NEP compliance for ISE", "Newer schemes are aligned with NEP 2020 where applicable."),

        # ECE specifics
        ("What does ECE cover?", "Electronics, communication systems, embedded systems, signal processing and VLSI."),
        ("Is programming required for ECE?", "Yes, programming is required but less intensive than CSE."),
        ("Key subjects in ECE", "DSP, VLSI, Communication Theory, Microprocessors."),
        ("ECE labs",
         """ECE Labs:
• Analog Lab
• Digital Lab
• HDL Lab
• Communication Lab"""
        ),
        ("Does ECE include AI/ML?", "AI/ML can be included as electives in later semesters."),
        ("ECE internship required?", "Yes, internships are mandatory."),
        ("ECE electives", "IoT, Embedded Systems, VLSI are common electives."),
        ("Scoring subjects for ECE", "Digital Electronics often scores well."),
        ("Tough subjects in ECE", "Signals & Systems, DSP are considered challenging."),
        ("Career options for ECE", "Embedded engineer, telecom engineer, VLSI engineer."),

        # EEE specifics
        ("What does EEE focus on?", "Electrical machines, power systems, control systems, and power electronics."),
        ("Does EEE require math?", "Yes, significant mathematics is used in electrical engineering."),
        ("Programming needed for EEE?", "Basic programming and tools like MATLAB are commonly used."),
        ("Major labs in EEE",
         """EEE Major Labs:
• Machines Lab
• Power Electronics Lab
• Control Systems Lab"""
        ),
        ("EEE internship required?", "Yes, industry internships are usually mandatory."),
        ("EEE electives", "Renewable Energy, Smart Grid, Power System Protection."),
        ("Scoring subjects for EEE", "Logic Design and Electrical Machines can be scoring subjects."),
        ("Tough subjects for EEE", "Power Systems and Machines are often challenging."),
        ("Job roles after EEE", "Electrical engineer, power plant engineer, maintenance engineer."),
        ("NEP compliance for EEE", "New schemes are aligned with NEP where applicable."),

        # Mechanical specifics
        ("What does Mechanical cover?", "Thermodynamics, strength of materials, CAD/CAM, manufacturing processes."),
        ("Is math required for Mechanical?", "Yes, mathematics is required especially for thermodynamics and strength of materials."),
        ("Mechanical labs",
         """Mechanical Labs:
• Workshop
• Thermal Lab
• CAD/CAM Lab"""
        ),
        ("Mechanical internship mandatory?", "Yes, internships are mandatory as per the scheme."),
        ("Mechanical electives", "Robotics, Automation, Manufacturing electives."),
        ("Scoring subjects for Mechanical", "Engineering Drawing, Workshop subjects generally score well."),
        ("Tough subjects for Mechanical", "Heat Transfer, Strength of Materials are considered tough."),
        ("Career options for Mechanical", "Design engineer, manufacturing engineer, production engineer."),
        ("CAD tools used in Mechanical",
         """CAD Tools:
• AutoCAD
• SolidWorks"""
        ),
        ("Project requirement for Mechanical", "Final year project submission as per VTU guidelines."),

        # Civil specifics
        ("What does Civil focus on?", "Construction engineering, structural engineering, geotechnics and surveying."),
        ("Math required for Civil?", "Yes, Civil requires moderate to substantial mathematics."),
        ("Civil labs",
         """Civil Labs:
• Survey Lab
• Concrete Lab
• Geotechnical Lab"""
        ),
        ("Civil internship required?", "Yes, internships and site visits are required."),
        ("Civil electives", "Urban Planning, Transportation Engineering, Environmental Engineering."),
        ("Scoring subjects for Civil", "Surveying is commonly scoring."),
        ("Tough subjects for Civil", "Structural Analysis and Design are considered challenging."),
        ("Career options for Civil", "Site engineer, structural designer, project manager."),
        ("CAD tools for Civil",
         """Civil CAD Tools:
• AutoCAD
• STAAD Pro"""
        ),
        ("Civil project requirement", "Final year projects and practical site work required."),

        # Host of other general FAQs
        ("library access", "Students have access to physical and electronic resources in the college library."),
        ("library timings", "Library hours are typically 9:00 AM to 5:00 PM on working days; check the notice board for changes."),
        ("library card lost", "Apply for a duplicate library card at the library counter."),
        ("is library open today", "Library is open on working days; check the official timetable for holidays."),

        ("fee payment mode", "Fees can be paid via online transfer modes or at the accounts office as per the published instructions."),
        ("college fees", "Payable online or at the accounts office; refer to fee schedule issued by the college."),
        ("fee receipt", "Receipts are issued immediately after payment is processed."),
        ("late fee", "Late fee charges apply after the due date as notified by the accounts office."),
        ("scholarship opportunities", "Scholarships are available through college and central/state scholarship schemes; apply via the National Scholarship Portal or college office."),
        ("scholarship apply", "Apply for scholarships online through the National Scholarship Portal or submit forms to the scholarship cell in college."),

        # Placements & Training
        ("placement cell", "The Training & Placement Cell assists students with internships, placements, and soft-skill training."),
        ("top recruiters",
         """Top recruiters:
• TCS
• Wipro
• Mphasis
• IBM
• Tech Mahindra
• Other visiting companies (varies by year)"""
        ),
        ("placement support", "Placement cell conducts aptitude training, soft skills, mock interviews and resume workshops."),
        ("placement office", "The Placement Office is located on the second floor of the administrative block."),
        ("placement process", "Students register with the placement cell and follow the process outlined for pre-placement talks, written tests and interviews."),
        ("companies visiting",
         """Companies visiting (examples):
• IT companies
• Product companies
• Core engineering companies
• Startups"""
        ),
        ("internship assistance", "Placement cell assists in identifying internship opportunities and obtaining internship letters."),
        ("internship letter", "Internship offer/appointment letters are issued by companies; collect official documentation from the placement office if needed."),

        # Support Services
        ("health & medical facility", "In-campus healthcare services are available for students and staff; contact the medical room for assistance."),
        ("medical room", "The medical room is located near the library on the first floor."),
        ("transport & bus facility", "College transport is provided on specific routes; contact transport office for details and fees."),
        ("transport fee", "Transport fee depends on the route and distance; consult the transport office for exact amounts."),
        ("bus routes",
         """Bus routes (contact transport office for exact routes):
• Route A
• Route B
• Route C
(Actual route names/numbers are provided by the transport office)"""
        ),
        ("security & safety", "Campus security includes CCTV surveillance and on-duty security personnel."),
        ("lost and found", "Lost & found is handled by the security office at the main gate."),
        ("ragging complaint", "Report any ragging incidents immediately to the anti-ragging committee or call the helpline."),
        ("no due", "No-due certificates are issued by the accounts/administration after clearance of dues."),
        ("certificate request", "Submit certificate request forms at the administration counter as per the procedure."),

        # VTU General
        ("What is VTU?", "Visvesvaraya Technological University (VTU) is the affiliating university that governs technical education for affiliated colleges in Karnataka."),
        ("Is VTU CBCS based?", "Yes, VTU follows the Choice Based Credit System (CBCS) in current schemes."),
        ("What is the passing criteria?", "Passing criteria are defined in the VTU regulations — typically a minimum of 40% in externals with overall passing marks as per scheme."),
        ("How is SGPA calculated?", "SGPA = Σ(Credit × Grade Point) / Total Credits for the semester."),
        ("Does VTU allow revaluation?", "Yes, VTU allows revaluation, challenge valuation and re-counting within the stipulated window."),
        ("What is fast-track semester?", "A fast-track semester is arranged for eligible students to clear backlogs as per VTU regulations."),
        ("How many attempts are allowed?", "Students may attempt exams until the scheme validity period; consult VTU regulations for exact attempt rules."),
        ("Does VTU follow NEP 2020?", "Recent schemes are aligned with NEP 2020 where applicable."),
        ("What is the credit requirement for a BE degree?", "Typically 160–175 credits depending on the particular VTU scheme and branch."),
        ("Where can I download VTU syllabus and scheme?", "The VTU official website provides downloadable scheme and syllabus PDFs under the Scheme & Syllabus section."),

        # End of dataset marker (small example duplicates & variations)
        ("main focus of cse syllabus", "Programming, operating systems, DBMS, algorithms, AI/ML and cybersecurity are primary focuses of the CSE syllabus."),
        ("is syllabus updated", "VTU periodically updates the syllabus; new schemes are notified on the VTU website."),
        ("languages included", "Programming languages like Python, Java and C are part of the curriculum."),
        ("labs included",
         """Labs included:
• Data Structures Lab
• DBMS Lab
• Web Technologies Lab
• ML Lab
• Cloud Lab"""
        ),
        ("AI/ML included", "AI/ML is included as a core or elective subject depending on the semester and scheme."),
        ("is internship mandatory", "Internships are generally mandatory and scheduled by the department."),
        ("common electives",
         """Common electives:
• AI
• ML
• Data Mining
• Blockchain
• Cloud Computing"""
        ),
        ("are CSE subjects difficult", "Some core subjects like Algorithms and OS are challenging, but consistent study and lab practice helps."),
        ("is math needed", "Mathematics is important, especially for ML/AI and algorithms."),
        ("is coding mandatory", "Yes — coding assignments and labs are integral to the syllabus."),
        ("major project included", "A major project is included in the final year as per VTU guidelines."),
        ("hardware knowledge needed", "Only basic hardware knowledge is usually required for CSE students."),
        ("useful certifications",
         """Useful certifications:
• Cloud certifications
• Machine Learning certifications
• Cybersecurity certifications"""
        ),
        ("open electives allowed", "Open electives are allowed as per the scheme and departmental approvals."),
        ("scoring subjects", "Subjects like Web Technologies and Python-based courses often have good scoring potential."),
        ("tough subjects", "Algorithms and Operating Systems are often considered tough by students."),
        ("cloud included", "Cloud computing topics may be included as electives or modules."),
        ("difference CSE vs AIML", "CSE is a broad discipline; AIML focuses specifically on AI and ML technologies."),
        ("NEP compliance", "Newer academic schemes have been aligned to NEP where applicable."),

        # Small final note entry
        ("db initialized", "This database was initialized with the standard BLDEACET FAQ dataset. Use the chatbot queries to retrieve answers."),

    
    ]

    c.executemany("INSERT INTO faqs(question, answer) VALUES(?, ?)", sample)
    conn.commit()
    conn.close()
    print("Database initialized successfully with {} entries.".format(len(sample)))


# ============================================================
# LOOKUP + SMART OUTPUT HANDLER
# ============================================================

def get_answer(user_question):
    """Returns the best possible answer + UG/PG auto selection."""

    conn = sqlite3.connect(DB)
    c = conn.cursor()

    q = user_question.lower().strip()

    # Exact match
    c.execute("SELECT answer FROM faqs WHERE lower(question)=?", (q,))
    row = c.fetchone()
    conn.close()

    if row:
        return smart_department_answer(user_question, row[0])

    # No match → fallback
    return "Sorry, I don't know the exact answer yet."


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    init_db()
