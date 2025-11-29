import sqlite3
import os

DB = os.path.join(os.path.dirname(__file__), "college_chatbot.db")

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

    # -----------------------------
    # FULL DATASET INSERT BEGINS
    # -----------------------------

    sample = [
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

        # Courses
        ("courses offered", "BE in Civil, Mech, ECE, EEE, CSE, CSE-AIML, CSE-DS, ISE, B.Arch, M.Tech, MBA, MCA."),
        ("CSE program details", "CSE is a 4-year program with modern labs and AI/ML opportunities."),
        ("infrastructure labs", "Departments have ICT-enabled laboratories including research labs."),
        ("computer facilities", "1300+ computers with high-speed Wi-Fi."),
        ("library facilities", "Library is ~3000 sq.m with 450 seating, journals, e-resources."),
        ("internet & wifi access", "Campus-wide internet and Wi-Fi."),

        # Hostel
        ("hostel facility", "Separate boys and girls hostels with mess and 24/7 security."),
        ("hostel capacity", "Boys hostel has ~142 rooms for ~426 students."),
        ("hostel amenities", "Water supply, mess, recreation rooms, CCTV."),
        ("hostel fees", "Around ₹45,000 per year."),
        ("canteen & cafeteria", "Open kitchen cafeteria for meals."),
        ("canteen menu", "Menu updated weekly."),
        ("canteen timing", "Open 9 AM to 6 PM."),
        ("sports & gym", "Cricket, football, basketball, gym, indoor/outdoor games."),
        ("sports registration", "Register in PE department."),
        ("sports room", "Near indoor stadium."),
        ("other facilities", "ATM, guest house, medical center, transport, CCTV."),

        # Campus Life
        ("student clubs & activities", "Tech, cultural, sports, innovation activities."),
        ("innovation & startup support", "Incubation center available."),
        ("seminars & workshops", "Departments conduct seminars, workshops, industrial visits."),
        ("events and festivals", "Technical and cultural fests held regularly."),

        # Exam Cell
        ("exam schedule", "Uploaded on notice board and website."),
        ("marksheet issue", "Contact exam cell."),
        ("revaluation & backlog exams", "Students may apply for revaluation."),
        ("internal marks", "Based on assignments, tests, attendance."),
        ("exam timetable", "Announced on website."),
        ("exam syllabus", "Available on notice board and website."),
        ("result date", "Published on website."),

        # Fees
        ("fee payment mode", "Fees must be paid via DD; no cash/cheques."),
        ("college fees", "Pay online or at accounts office."),
        ("fee receipt", "Issued immediately after payment."),
        ("late fee", "Applicable after due date."),
        ("scholarship opportunities", "Scholarships available through college or NSP."),
        ("scholarship apply", "Apply via National Scholarship Portal or office."),

        # Placements
        ("placement cell", "Training & Placement Cell assists internships and jobs."),
        ("top recruiters", "TCS, Wipro, Mphasis, IBM, Tech Mahindra, etc."),
        ("placement support", "Aptitude, soft skills & interview training."),
        ("placement office", "Located on second floor."),
        ("placement process", "Registration begins in final year."),
        ("companies visiting", "Top IT and core companies."),
        ("internship assistance", "Provided by T&P Cell."),
        ("internship letter", "Collect from department."),

        # Support Services
        ("health & medical facility", "In-campus healthcare available."),
        ("medical room", "Near library first floor."),
        ("transport & bus facility", "Transport available for students."),
        ("transport fee", "Depends on distance."),
        ("bus routes", "Available in transport office."),
        ("security & safety", "CCTV surveillance everywhere."),
        ("lost and found", "Located at security office."),
        ("ragging complaint", "Report to anti-ragging committee."),
        ("no due", "Available at admin office."),
        ("certificate request", "Submit form at admin counter."),

        # Library
        ("library access", "Students can access e-resources."),
        ("library timings", "Open 9 AM to 5 PM."),
        ("library card lost", "Apply for new card."),
        ("is library open today", "Open on working days."),

        # Academics
        ("academic calendar", "Available on website."),
        ("time table", "Posted on notice boards."),
        ("semester start", "As per academic calendar."),
        ("lab timing", "9 AM to 5 PM."),
        ("lab manual", "Download from department site."),
        ("subjects for cse 5th sem", "bcs501, bcs502, bcs503, bcs504, bcs505, bcs506"),
        ("project guide", "Assigned by faculty."),

        # Administration
        ("official website", "Visit bldeacet.ac.in."),
        ("admission office", "Near main entrance."),
        ("office location", "Ground floor."),
        ("staff room", "First floor of departments."),
        ("holiday list", "Available on website."),
        ("today holiday", "Check notice board."),

        # General Info
        ("what is the college timing", "9 AM to 4 PM."),
        ("when does college start", "9 AM."),
        ("what is the dress code", "Formal attire."),
        ("is uniform compulsory", "Yes."),
        ("how many attendance required", "Minimum 75%."),
        ("how to apply for leave", "Apply on portal or handwritten application."),
        ("who is the principal", "Dr. Anita Sharma."),

        # Events
        ("student council", "Represents students."),
        ("cultural fest", "Held in February."),
        ("tech fest", "Showcases student projects."),
        ("ptm date", "Will be announced soon."),

        # *** VTU SYLLABUS SECTION ***
        ("What syllabus does BLDEACET follow?", "VTU B.E Scheme & Syllabus."),
        ("Where can I download the official VTU syllabus?", "On VTU official syllabus page."),
        ("Are the first two semesters common for all branches?", "Yes."),
        ("When do branch-specific subjects start?", "From 3rd semester."),
        ("How many credits required for B.E?", "Around 160 credits."),
        ("What is CBCS?", "Choice Based Credit System."),
        ("What are professional electives?", "Branch-related advanced subjects."),
        ("What are open electives?", "Interdisciplinary subjects."),
        ("How many electives required?", "3–5 professional + 1–2 open electives."),
        ("Are labs mandatory?", "Yes."),
        ("What is passing criteria?", "40% overall."),
        ("How are internals calculated?", "Tests + assignments."),
        ("How to calculate SGPA/CGPA?", "Weighted credit system."),
        ("Where to find model papers?", "On VTU website."),
        ("What is theory exam pattern?", "Module-wise pattern."),
        ("How are lab exams conducted?", "Internal + external examiners."),
        ("What are mini projects?", "Small guided projects."),
        ("How final project evaluated?", "Internal + external viva."),
        ("Is internship mandatory?", "Yes."),
        ("How often VTU updates syllabus?", "Periodically via circulars."),
        ("What if syllabus changes mid-degree?", "Follow original scheme."),
        ("Maximum duration to complete B.E?", "Program duration + grace years."),
        ("Can student reappear?", "Yes."),
        ("How revaluation works?", "Apply after result."),
        ("Is there grace marks?", "Depends on regulations."),
        ("Attendance rules?", "Minimum 75%."),
        ("Where to check VTU circulars?", "VTU website."),
        ("How to apply for transcripts?", "Through college exam section."),
        ("VTU plagiarism rules?", "Strict anti-plagiarism policy."),
        ("What if marksheet has error?", "Report to exam cell."),
        ("Are non-credit courses mandatory?", "Yes, like Constitution, EVS."),
        ("Where to check exam form dates?", "VTU circular section."),
        ("How credit transfer works?", "Follows VTU norms."),

        # CSE DETAILS (from your dataset)
        ("what is the scheme for cse branch", "CSE follows VTU 2022 CBCS & OBE."),
        ("how many credits required to pass cse", "160 credits required."),
        ("what are cse core subjects", "DS, Algorithms, DBMS, OS, CN, OOP, SE, Web Tech."),
        ("cse 5th sem subjects", "Algorithms, CN, DBMS, PE1, OE1."),
        ("cse labs", "DS Lab, Web Tech Lab, DBMS Lab, Python Lab, Network Lab."),
        ("is internship mandatory in cse", "Yes."),
        ("when does internship happen in cse", "After 3rd year."),
        ("cse mini project", "Required in 5th or 6th sem."),
        ("cse final year project rules", "Follow VTU OBE guidelines."),
        ("cse elective subjects", "AI, ML, Cloud, Cybersecurity, IoT, Blockchain."),
        ("attendance required for cse labs", "85%."),
        ("cse semester pattern", "Internals + labs + final exam."),
        ("internal marks for cse subjects", "30 marks (20 test + 10 assignments)."),
        ("lab exam pattern in cse", "50 mark external."),
        ("can cse choose open elective from other branches", "Yes."),
        ("programming languages taught in cse", "C, C++, Java, Python, SQL, HTML, JS."),
        ("is python taught in cse", "Yes."),
        ("difference between professional elective and open elective", "PE = CSE specific, OE = any department."),
        ("cse project domains", "AI, ML, Web, Mobile, Cloud, Security."),
        ("total labs in cse degree", "12–14 labs."),
        ("what is the coding requirement for cse", "Strong coding skills required."),
        ("cse placement opportunities", "High placements in IT companies."),

        # AIML DETAILS
        ("what is the scheme for aiml branch", "VTU 2022 CBCS & OBE for AIML."),
        ("how many credits required for aiml", "160 credits."),
        ("core subjects in aiml", "AI, ML, DL, DS, Python, Algorithms, Statistics."),
        ("aiml 3rd sem subjects", "DSA, Python, Discrete Math, Digital Systems, AI Basics."),
        ("aiml 4th sem subjects", "Algorithms, DBMS, OOP, P&S, AI subjects."),
        ("aiml 5th sem subjects", "ML, OS, CN, PE1, OE1."),
        ("aiml labs", "Python Lab, DS Lab, ML Lab, DL Lab, AI Mini Project Lab."),
        ("what programming languages taught in aiml", "Python, C, Java, R."),
        ("is python important for aiml", "Yes."),
        ("aiml electives", "NLP, CV, Robotics, Big Data, Cloud AI."),
        ("aiml mini project", "Required 5th/6th sem."),
        ("aiml internship requirement", "Mandatory."),
        ("aiml project domains", "NLP, CV, Deep Learning, Speech, Analytics."),
        ("attendance required for aiml labs", "85%."),
        ("internal marks for aiml", "30 marks."),
        ("lab exam pattern aiml", "50 external."),
        ("can aiml students take open electives from other branches", "Yes."),
        ("future scope of aiml branch", "High-demand AI & ML jobs."),
        ("aiml placement opportunities", "AI labs, software MNCs."),
        ("is aiml better than cse", "AIML = specialized, CSE = broader."),
        ("tools used in aiml", "TensorFlow, PyTorch, Jupyter, Sklearn."),
        ("projects required for final year aiml", "Final AI project as per VTU."),

        # ==========================
        #      GENERAL VTU
        # ==========================
        ("What is VTU?", "Visvesvaraya Technological University is the governing body for engineering colleges in Karnataka."),
        ("Is VTU CBCS based?", "Yes, VTU follows the Choice Based Credit System."),
        ("What is the passing criteria?", "40% internal + 40% external with a total of 50% aggregate."),
        ("How is SGPA calculated?", "SGPA = Σ(Credit × Grade Point) / Total Credits."),
        ("Does VTU allow revaluation?", "Yes, students can apply for RV, RT, and challenge revaluation."),
        ("What is fast-track semester?", "A special semester for final-year students to clear backlogs."),
        ("How many attempts are allowed?", "A student can attempt until the scheme remains valid."),
        ("Does VTU follow NEP 2020?", "Newer schemes are aligned with NEP 2020."),
        ("What is the credit requirement for a BE degree?", "Typically 160–175 credits depending on the scheme."),
        ("Where can I download VTU syllabus and scheme?", "From the official VTU website under Scheme & Syllabus section."),
        # ==========================
        #            CSE
        # ==========================
        ("Main focus of CSE syllabus?", "Programming, OS, DBMS, algorithms, AI/ML, cybersecurity, cloud."),
        ("Is syllabus updated?", "Yes. VTU updates every new scheme."),
        ("Languages included?", "Python, Java, C are included."),
        ("Labs included?", "DS Lab, DBMS Lab, Web Tech Lab, ML Lab, Cloud Lab."),
        ("AI/ML included?", "Yes, as core or elective."),
        ("Is internship mandatory?", "Yes, usually sem 6 or 7."),
        ("Common electives?", "AI, ML, Data Mining, Blockchain, Cloud."),
        ("Are CSE subjects difficult?", "Some core subjects are hard."),
        ("Is math needed?", "Math is essential for ML/AI."),
        ("Is coding mandatory?", "Yes, across semesters."),
        ("Major project included?", "Yes, in final year."),
        ("Hardware knowledge needed?", "Only basics."),
        ("Useful certifications?", "Cloud, ML, cybersecurity."),
        ("Open electives allowed?", "Yes."),
        ("Scoring subjects?", "Web Tech, Python."),
        ("Tough subjects?", "Algorithms, OS, Automata."),
        ("Cloud included?", "Yes."),
        ("Difference CSE vs AIML?", "AIML specializes deeper."),
        ("NEP compliance?", "Yes in new schemes."),

        # ==========================
        #            AIML
        # ==========================
        ("What does AIML focus on?", "Artificial Intelligence, Machine Learning, Data Science, Deep Learning."),
        ("Is coding necessary?", "Yes, Python and ML frameworks are essential."),
        ("Key subjects?", "AI, ML, DL, NLP, Data Mining."),
        ("Labs included?", "ML Lab, DL Lab, Data Science Lab."),
        ("Does AIML include mathematics?", "Yes, linear algebra, probability, calculus."),
        ("Is AI hardware included?", "Basic exposure to GPUs and embedded AI."),
        ("Internship required?", "Yes, semester 6 or 7."),
        ("Electives offered?", "Computer Vision, Robotics, Reinforcement Learning."),
        ("Placement opportunities?", "Data science, ML engineering, AI analyst roles."),
        ("Difference AIML vs CSE?", "AIML is depth-focused; CSE is broad."),

        # ==========================
        #            ISE
        # ==========================
        ("What is the focus of ISE?", "Information management, systems design, networks, software engineering."),
        ("Difference between CSE and ISE?", "ISE focuses more on information systems and management."),
        ("Programming languages?", "Python, Java, C, SQL."),
        ("Labs included?", "DBMS Lab, Web Lab, Networks Lab."),
        ("Is math required?", "Yes but slightly lighter than CSE."),
        ("Internship mandatory?", "Yes."),
        ("Electives?", "ERP, Data Analytics, Cloud."),
        ("Scoring subjects?", "Web Tech, DBMS."),
        ("Career opportunities?", "Software dev, analyst, IT support."),
        ("NEP compliant?", "Yes."),
        # ==========================
        #            ECE
        # ==========================
        ("What does ECE cover?", "Electronics, communication systems, embedded systems."),
        ("Is programming required?", "Yes, but less than CSE."),
        ("Key subjects?", "DSP, VLSI, Communication Theory."),
        ("Labs included?", "Analog, Digital, HDL, Communication Lab."),
        ("Does ECE include AI/ML?", "Yes as electives."),
        ("Internship mandatory?", "Yes."),
        ("Electives?", "IoT, Embedded Systems, VLSI."),
        ("Scoring subjects?", "Digital Electronics."),
        ("Tough subjects?", "Signals & Systems, DSP."),
        ("Career options?", "Embedded engineer, telecom engineer, VLSI engineer."),

        # ==========================
        #            EEE
        # ==========================
        ("What does EEE focus on?", "Electrical machines, power systems, control engineering."),
        ("Does EEE require math?", "Yes, heavy math usage."),
        ("Programming needed?", "Basic C, MATLAB."),
        ("Major labs?", "Machines Lab, Power Electronics Lab."),
        ("Internship required?", "Yes."),
        ("Electives?", "Renewable Energy, Smart Grid."),
        ("Scoring subjects?", "Logic Design."),
        ("Tough subjects?", "Power Systems, Machines."),
        ("Job roles?", "Electrical engineer, power plant engineer."),
        ("NEP compliance?", "Yes."),

        # ==========================
        #          MECHANICAL
        # ==========================
        ("What does Mechanical cover?", "Thermodynamics, CAD, manufacturing."),
        ("Is math required?", "Yes."),
        ("Labs included?", "Workshop, Thermal Lab, CAD/CAM."),
        ("Internship mandatory?", "Yes."),
        ("Electives?", "Robotics, Automation."),
        ("Scoring subjects?", "Engineering Drawing."),
        ("Tough subjects?", "Heat Transfer, SOM."),
        ("Career options?", "Design engineer, manufacturing engineer."),
        ("CAD tools used?", "AutoCAD, SolidWorks."),
        ("Projects needed?", "Yes, final year."),

        # ==========================
        #            CIVIL
        # ==========================
        ("What does Civil focus on?", "Construction, structural engineering, geotechnics."),
        ("Math required?", "Yes, moderate to high."),
        ("Key labs?", "Survey Lab, Concrete Lab."),
        ("Internship required?", "Yes."),
        ("Electives?", "Urban Planning, Transportation."),
        ("Scoring subjects?", "Surveying."),
        ("Tough subjects?", "Structural Analysis."),
        ("Career options?", "Site engineer, structural designer."),
        ("CAD tools?", "AutoCAD, STAAD Pro."),
        ("Project requirement?", "Yes."),
             ]

    c.executemany("INSERT INTO faqs(question, answer) VALUES(?, ?)", sample)
    conn.commit()
    conn.close()
    print("Database initialized successfully!")

if __name__ == "__main__":
    init_db()