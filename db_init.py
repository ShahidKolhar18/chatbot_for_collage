import sqlite3
import os

DB = os.path.join(os.path.dirname(__file__), "college_chatbot.db")

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()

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

    sample = [
        ("holiday list", "The holiday list is available on the college website."),
("today holiday", "Check the official college notice board for holiday announcements."),
("marksheet issue", "Contact the exam cell for marksheet corrections or issues."),
("scholarship apply", "Apply for scholarships through the national scholarship portal or college office."),
("hostel fees", "Hostel fees are approximately ₹45,000 per year."),
("hostel rules", "Hostel residents must follow entry timings and maintain attendance."),
("canteen menu", "The canteen menu is updated weekly and displayed at the canteen."),
("ragging complaint", "Report ragging incidents directly to the anti-ragging committee."),
("sports registration", "Register for sports events in the physical education department."),
("sports room", "The sports room is located near the indoor stadium."),
("medical room", "The medical room is on the first floor near the library."),
("parking rules", "Students must park only in designated parking areas."),
("parking fee", "Parking is free for all students."),
("id card apply", "New ID cards can be applied for at the admin office with necessary documents."),
("exam form date", "Exam form dates will be notified on the college website."),
("internal marks", "Internal marks are based on assignments, tests, and attendance."),
("placement office", "The placement office is located on the second floor."),
("placement process", "Placement registration starts at the beginning of the final year."),
("companies visiting", "Top IT and core companies visit during the placement season."),
("college fees", "College fees can be paid online or at the accounts office."),
("fee receipt", "Fee receipts are issued immediately after payment."),
("late fee", "A late fee is applicable if fees are not paid by the due date"),
("exam syllabus", "The exam syllabus is available on the department notice board and website."),
("time table", "The class timetable is posted on the college website and notice boards."),
("academic calendar", "The academic calendar is available on the college website."),
("student council", "The student council represents the student body and organizes events."),
("cultural fest", "The annual cultural fest is held in February with various events."),
("tech fest", "The tech fest showcases innovative projects and competitions."),
("subjects for cse 5th sem"," bcs501, bcs502, bcs503, bcs504, bcs505, bcs506"),
("project guide", "Project guides are assigned by the department faculty."),
("lab timing", "Labs are open from 9 AM to 5 PM on working days."),
("internship letter", "Collect internship letters from your department office."),
("no due", "No-due forms are available at the admin office."),
("library card lost", "Apply for a new library card at the library counter."),
("staff room", "The staff room is located on the first floor of each department."),
("certificate request", "Submit a certificate request form at the admin counter."),
("convocation date", "Convocation dates will be announced after final exams."),
("admission office", "The admission office is located near the main entrance."),
("course duration", "Most undergraduate courses have a duration of 3 years."),
("pg courses", "Postgraduate courses include M.Sc, MBA, and MCA."),
("semester fee", "Semester fees must be paid at the accounts office or online portal."),
("fine for late fee", "Late fee penalties are applied after the due date."),
("result date", "Results will be published on the college website."),
("lost and found", "Visit the security office for lost and found items."),
("transport fee", "Transport fees depend on the distance and route."),
("bus routes", "Bus routes are available at the transport office."),
("canteen timing", "The canteen is open from 9 AM to 6 PM."),
("lab manual", "Lab manuals can be downloaded from the department website."),
("ptm date", "Parent-teacher meeting dates will be announced soon."),
("semester start", "The semester begins as per the academic calendar."),
 ("what is the college timing", "College timings are from 9:00 AM to 4:00 PM."),
    ("clg timing", "College timings are from 9:00 AM to 4:00 PM."),
    ("when does college start", "College starts at 9 AM every day."),
    
    ("what is the dress code", "The college dress code is formal attire on weekdays."),
    ("is uniform compulsory", "Yes, wearing uniform is compulsory on all working days."),
    
    ("how many attendance required", "You must maintain at least 75% attendance."),
    ("minimum attendance", "The minimum attendance required is 75%."),
    ("attendence rule", "You need 75% attendance to be eligible for exams."),
    
    ("what is the fees for bca", "The BCA course fee is approximately ₹60,000 per year."),
    ("bca fees", "The BCA course fee is approximately ₹60,000 per year."),
    
    ("how to apply for leave", "You can apply for leave through the college portal or submit a written application."),
    ("leave application", "Submit your leave request on the college portal or to the admin office."),
    
    ("where is the office", "The college office is located on the ground floor, near the main entrance."),
    ("office location", "The office is on the ground floor near the main gate."),
    
    ("who is the principal", "Dr. Anita Sharma is the current principal of the college."),
    ("principle name", "The principal of the college is Dr. Anita Sharma."),
    
    ("library timings", "The library is open from 9 AM to 5 PM."),
    ("is library open today", "Yes, the library is open from 9 AM to 5 PM on working days."),
    
    ("exam timetable", "The exam timetable will be announced on the college website."),
    ("when is exam", "Exam dates will be updated on the college notice board and website.")

    ]

    c.executemany("INSERT INTO faqs(question, answer) VALUES(?, ?)", sample)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
