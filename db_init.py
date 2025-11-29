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

    # FAQ DATA
    sample = [
        ("college name", "The college is BLDEA’s V.P. Dr. P.G. Halakatti College of Engineering & Technology (BLDEACET), Vijayapura, Karnataka."),
        ("college address", "BLDEACET is located at Ashram Road, Vijayapura – 586103, Karnataka, India."),
        ("contact number", "You can contact BLDEACET at 08352-261120 or mobile: 9513398031 / 9513398032 (Admissions Cell)."),
        ("email", "For enquiries: info@bldeacet.ac.in or admissions@bldeacet.ac.in."),
        ("affiliation", "BLDEACET is affiliated to Visvesvaraya Technological University (VTU), Belagavi."),
        ("approvals", "The college is approved by AICTE and accredited by NBA and NAAC."),
        ("campus size", "BLDEACET campus spreads over about 14.09 acres with academic blocks, hostels, library, labs, and sports facilities."),

        # Admissions & Eligibility
        ("admission process", "Admissions are based on 12th/PUC or equivalent marks. Students may need CET/COMED-K or the college entrance test."),
        ("eligibility for BE", "Pass 12th/PUC with Physics & Mathematics + one optional subject; minimum 45% (40% for SC/ST)."),
        ("admission for PG courses", "For MBA/MCA, a recognized bachelor's degree with 50% (45% for SC/ST/Category-I Karnataka) is required."),
        ("management quota fee", "For 2025–26, CSE management quota fee is ₹3,60,000; other branches may be lower."),
        ("seat allotment test", "If you have not taken CET or COMED-K, you may need to attend the BLDEACET entrance test."),

        # Courses & Academics
        ("courses offered", "BLDEACET offers BE courses in Civil, Mechanical, ECE, EEE, CSE, CSE-AI/ML, CSE-Data Science, ISE, and B.Arch, plus PG programs like M.Tech, MBA, MCA."),
        ("CSE program details", "The CSE department offers a 4-year BE program with modern labs and opportunities in AI/ML and data science."),
        ("infrastructure labs", "Departments have well-equipped, ICT-enabled laboratories including project and research labs."),
        ("computer facilities", "The campus has 1300+ computers with high-speed internet and Wi-Fi."),
        ("library facilities", "The library is ~3000 sq.m with 450 seating capacity, e-resources, journals, and remote access."),
        ("internet & wifi access", "Campus-wide internet and Wi-Fi are available in hostels, labs, and departments."),

        # Hostel & Student Life
        ("hostel facility", "Separate hostels for boys and girls, with mess, recreation rooms, water, and 24/7 security."),
        ("hostel capacity", "Boys' hostel has ~142 rooms accommodating about 426 students."),
        ("hostel amenities", "Hostels include water supply, power backup, hygienic mess, recreation rooms, and CCTV."),
        ("hostel fees", "Hostel fees are approximately ₹45,000 per year."),
        ("canteen & cafeteria", "The campus has a cafeteria with an open kitchen serving meals to students."),
        ("canteen menu", "The canteen menu is updated weekly and displayed at the canteen."),
        ("canteen timing", "The canteen is open from 9 AM to 6 PM."),
        ("sports & gym", "Facilities include cricket, football, basketball, tennis, gymnasium, indoor and outdoor games."),
        ("sports registration", "Register for sports events in the physical education department."),
        ("sports room", "The sports room is located near the indoor stadium."),
        ("other facilities", "Facilities include SBI ATM, guest house, medical center, transport, and CCTV."),

        # Campus Life & Activities
        ("student clubs & activities", "Students can participate in tech, cultural, sports, innovation and social activities."),
        ("innovation & startup support", "The college has an incubation/innovation center for student startups."),
        ("seminars & workshops", "Departments conduct seminars, workshops, industrial visits, and training programs."),
        ("events and festivals", "Technical fests, cultural fests, NSS activities, and club events are held regularly."),

        # Exams, Results, Academic Services
        ("exam schedule", "Exam timetables are published by the exam cell on notice boards and the website."),
        ("marksheet issue", "Contact the exam cell for marksheet corrections or issues."),
        ("revaluation & backlog exams", "Students can apply for revaluation; backlog exams are held as scheduled."),
        ("internal marks", "Internal marks are based on assignments, tests, and attendance."),
        ("exam timetable", "The exam timetable will be announced on the college website."),
        ("exam syllabus", "The exam syllabus is available on the department notice board and website."),
        ("result date", "Results will be published on the college website."),

        # Fees & Scholarships
        ("fee payment mode", "Fees must be paid via DD payable at Vijayapura; cash/cheques are not accepted."),
        ("college fees", "College fees can be paid online or at the accounts office."),
        ("fee receipt", "Fee receipts are issued immediately after payment."),
        ("late fee", "A late fee is applicable if fees are not paid by the due date."),
        ("scholarship opportunities", "Scholarships may be available; check with the admissions/placement office."),
        ("scholarship apply", "Apply for scholarships through the National Scholarship Portal or college office."),

        # Placements & Internships
        ("placement cell", "The Training & Placement Cell supports internships and recruitments."),
        ("top recruiters", "TCS, Wipro, Mphasis, IBM, Tech Mahindra, and other reputed companies visit."),
        ("placement support", "Placement training includes aptitude, soft skills, and interview preparation."),
        ("placement office", "The placement office is located on the second floor."),
        ("placement process", "Placement registration starts at the beginning of the final year."),
        ("companies visiting", "Top IT and core companies visit during the placement season."),
        ("internship assistance", "Internship support is provided through the placement cell."),
        ("internship letter", "Collect internship letters from your department office."),

        # Student Support Services
        ("health & medical facility", "An on-campus health centre/first aid facility is available."),
        ("medical room", "The medical room is on the first floor near the library."),
        ("transport & bus facility", "Transport facility is available for students and staff."),
        ("transport fee", "Transport fees depend on distance and route."),
        ("bus routes", "Bus routes are available at the transport office."),
        ("security & safety", "The campus has CCTV surveillance in important areas."),
        ("lost and found", "Visit the security office for lost and found items."),
        ("ragging complaint", "Report ragging incidents to the anti-ragging committee."),
        ("no due", "No-due forms are available at the admin office."),
        ("certificate request", "Submit a certificate request form at the admin counter."),

        # Library
        ("library access", "Students and scholars can access print and e-resources with remote access."),
        ("library timings", "The library is open from 9 AM to 5 PM."),
        ("library card lost", "Apply for a new library card at the library counter."),
        ("is library open today", "Yes, the library is open from 9 AM to 5 PM on working days."),

        # Academic Info
        ("academic calendar", "The academic calendar is available on the college website."),
        ("time table", "Class timetables are posted on the website and notice boards."),
        ("semester start", "The semester begins as per the academic calendar."),
        ("lab timing", "Labs are open from 9 AM to 5 PM on working days."),
        ("lab manual", "Lab manuals can be downloaded from the department website."),
        ("subjects for cse 5th sem", "bcs501, bcs502, bcs503, bcs504, bcs505, bcs506"),
        ("project guide", "Project guides are assigned by department faculty."),

        # Administrative
        ("official website", "All official information is available at bldeacet.ac.in."),
        ("admission office", "The admission office is located near the main entrance."),
        ("office location", "The office is on the ground floor near the main gate."),
        ("staff room", "Staff rooms are located on the first floor of each department."),
        ("holiday list", "The holiday list is available on the college website."),
        ("today holiday", "Check the official college notice board for holiday announcements."),

        # General College Info
        ("what is the college timing", "College timings are from 9:00 AM to 4:00 PM."),
        ("when does college start", "College starts at 9 AM every day."),
        ("what is the dress code", "The college dress code is formal attire on weekdays."),
        ("is uniform compulsory", "Yes, wearing uniform is compulsory on all working days."),
        ("how many attendance required", "You must maintain at least 75% attendance."),
        ("how to apply for leave", "Apply for leave through the college portal or submit a written application."),
        ("who is the principal", "Dr. Anita Sharma is the current principal of the college."),

        # Events
        ("student council", "The student council represents students and organizes events."),
        ("cultural fest", "The annual cultural fest is held in February."),
        ("tech fest", "The tech fest showcases innovative student projects."),
        ("ptm date", "Parent-teacher meeting dates will be announced soon.")
    ]

    # Insert all FAQs
    c.executemany("INSERT INTO faqs(question, answer) VALUES(?, ?)", sample)

    conn.commit()
    conn.close()
    print("Database initialized successfully!")

if __name__ == "__main__":
    init_db()
