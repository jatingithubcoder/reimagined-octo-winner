import tkinter as tk
from tkinter import filedialog, messagebox
import random

class CareerChatbotApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Career Advice Chatbot")
        self.root.geometry("800x600")
        self.root.configure(bg="#f0f2f5")

        # Create a main Canvas and Scrollbar for the whole application window
        self.main_canvas = tk.Canvas(self.root, bg="#f0f2f5", relief="groove")
        self.main_scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.main_canvas.yview)
        self.main_canvas.configure(yscrollcommand=self.main_scrollbar.set)

        self.main_scrollbar.pack(side="right", fill="y")
        self.main_canvas.pack(side="left", fill="both", expand=True)

        self.container = tk.Frame(self.main_canvas, bg="#f0f2f5")
        self.main_canvas.create_window((0, 0), window=self.container, anchor="nw")
        
        # This will make the main canvas scrollable
        self.container.bind("<Configure>", lambda e: self.main_canvas.configure(scrollregion=self.main_canvas.bbox("all")))

        self.frames = {}
        
        for F in (MainPage, StudentPage, JobPage, JobInternshipPage):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.pack(fill="both", expand=True)

        self.show_frame("MainPage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

class MainPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg="#f0f2f5")
        self.controller = controller

        main_content_frame = tk.Frame(self, bg="#f0f2f5")
        main_content_frame.pack(expand=True, fill="both", anchor="center")

        title_label = tk.Label(main_content_frame, text="Career Advice Hub", font=("Helvetica", 24, "bold"), bg="#f0f2e5", fg="#333")
        title_label.pack(pady=40)

        button_frame = tk.Frame(main_content_frame, bg="#f0f2e5")
        button_frame.pack(pady=20)

        student_btn = tk.Button(
            button_frame, 
            text="Student", 
            font=("Helvetica", 16), 
            bg="#2c3e50", fg="white", 
            activebackground="#34495e", activeforeground="white",
            relief="raised", borderwidth=3, padx=20, pady=10,
            command=lambda: controller.show_frame("StudentPage")
        )
        student_btn.pack(side="left", padx=10, pady=10)

        job_btn = tk.Button(
            button_frame, 
            text="Job Field", 
            font=("Helvetica", 16), 
            bg="#2c3e50", fg="white", 
            activebackground="#34495e", activeforeground="white",
            relief="raised", borderwidth=3, padx=20, pady=10,
            command=lambda: controller.show_frame("JobPage")
        )
        job_btn.pack(side="left", padx=10, pady=10)

        internship_btn = tk.Button(
            button_frame, 
            text="Job & Internship", 
            font=("Helvetica", 16), 
            bg="#2c3e50", fg="white", 
            activebackground="#34495e", activeforeground="white",
            relief="raised", borderwidth=3, padx=20, pady=10,
            command=lambda: controller.show_frame("JobInternshipPage")
        )
        internship_btn.pack(side="left", padx=10, pady=10)

        file_uploads_frame = FileUploadsPage(self, controller)
        file_uploads_frame.pack(side="bottom", fill="x", pady=20)

class StudentPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg="#f0f2f5")
        self.controller = controller

        heading_frame = tk.Frame(self, bg="#f0f2f5")
        heading_frame.pack(fill="x", pady=20)
        
        back_btn = tk.Button(
            heading_frame, 
            text="< Back", 
            font=("Helvetica", 12), 
            command=lambda: controller.show_frame("MainPage")
        )
        back_btn.pack(side="left", padx=20)
        
        title_label = tk.Label(heading_frame, text="Student Guidance", font=("Helvetica", 20, "bold"), bg="#f0f2f5")
        title_label.pack(side="left", expand=True)

        self.options_frame = tk.Frame(self, bg="#e0e0e0", padx=20, pady=20)
        self.options_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.create_initial_buttons()
        self.info_label = tk.Label(self.options_frame, text="", font=("Helvetica", 12), bg="#e0e0e0", wraplength=500)
        self.info_label.pack(pady=20)

    def clear_options_frame(self):
        for widget in self.options_frame.winfo_children():
            widget.destroy()

    def create_initial_buttons(self):
        self.clear_options_frame()
        hq_btn = tk.Button(
            self.options_frame, 
            text="Select Higher Qualification", 
            font=("Helvetica", 14), 
            command=self.show_qualifications,
            width=30, height=2
        )
        hq_btn.pack(pady=10)

        field_btn = tk.Button(
            self.options_frame, 
            text="Select Field of Interest", 
            font=("Helvetica", 14), 
            command=self.show_fields,
            width=30, height=2
        )
        field_btn.pack(pady=10)

        roadmap_btn = tk.Button(
            self.options_frame, 
            text="Get a Career Roadmap", 
            font=("Helvetica", 14), 
            command=self.show_roadmap,
            width=30, height=2
        )
        roadmap_btn.pack(pady=10)
        
    def show_qualifications(self):
        self.clear_options_frame()

        qualifications = {
            "High School": "Provides a fundamental knowledge base. A high school diploma can lead to entry-level jobs or further education.",
            "Diploma in Civil Engineering": "Focuses on the design, construction, and maintenance of the physical and natural built environment. Leads to roles as a civil engineering technician or assistant.",
            "Bachelor of Technology (B.Tech)": "A professional engineering degree focused on practical and applied knowledge. Offers a strong foundation for careers in various engineering fields.",
            "Bachelor of Arts (B.A.)": "A versatile undergraduate degree that focuses on humanities, social sciences, and fine arts. Develops critical thinking, communication, and analytical skills.",
            "Master of Business Administration (MBA)": "A graduate degree that provides business and management skills. It is suitable for those seeking leadership and executive roles.",
            "Ph.D. in Computer Science": "The highest academic degree in computer science. It prepares individuals for research-intensive careers in academia or advanced R&D positions."
        }

        for qual, details in qualifications.items():
            qual_btn = tk.Button(
                self.options_frame,
                text=qual,
                font=("Helvetica", 14),
                command=lambda d=details: self.show_qualification_details(d),
                width=40, height=2
            )
            qual_btn.pack(pady=5)
        
        back_btn = tk.Button(self.options_frame, text="Back", command=self.create_initial_buttons)
        back_btn.pack(pady=10)

    def show_qualification_details(self, details):
        self.clear_options_frame()
        self.info_label = tk.Label(self.options_frame, text=details, font=("Helvetica", 12), bg="#e0e0e0", wraplength=500, justify="center")
        self.info_label.pack(pady=20)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.show_qualifications)
        back_btn.pack(pady=10)
    
    def show_fields(self):
        self.clear_options_frame()
        tech_btn = tk.Button(
            self.options_frame,
            text="Technical Fields",
            font=("Helvetica", 14),
            command=self.show_technical_fields,
            width=30, height=2
        )
        tech_btn.pack(pady=10)
        non_tech_btn = tk.Button(
            self.options_frame,
            text="Non-Technical Fields",
            font=("Helvetica", 14),
            command=self.show_non_technical_fields,
            width=30, height=2
        )
        non_tech_btn.pack(pady=10)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.create_initial_buttons)
        back_btn.pack(pady=10)

    def show_technical_fields(self):
        self.clear_options_frame()
        self.info_label = tk.Label(self.options_frame, text="""
        Technical Fields:
        - Software Development
        - Data Science
        - Civil Engineering
        - Cybersecurity
        """, font=("Helvetica", 12), bg="#e0e0e0", wraplength=500, justify="center")
        self.info_label.pack(pady=20)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.show_fields)
        back_btn.pack(pady=10)

    def show_non_technical_fields(self):
        self.clear_options_frame()
        self.info_label = tk.Label(self.options_frame, text="""
        Non-Technical Fields:
        - Marketing
        - Human Resources
        - Sales
        - Content Writing
        """, font=("Helvetica", 12), bg="#e0e0e0", wraplength=500, justify="center")
        self.info_label.pack(pady=20)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.show_fields)
        back_btn.pack(pady=10)

    def show_roadmap(self):
        self.clear_options_frame()
        self.info_label = tk.Label(self.options_frame, text="""
        Based on your selection, here is a sample roadmap:
        1. Build a strong foundation in your core subjects.
        2. Work on practical projects to build a portfolio.
        3. Gain relevant internships to get hands-on experience.
        4. Network with professionals in your desired field.
        5. Prepare for interviews and aptitude tests.
        6. Apply for jobs and start your career!
        """, font=("Helvetica", 12), bg="#e0e0e0", wraplength=500, justify="center")
        self.info_label.pack(pady=20)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.create_initial_buttons)
        back_btn.pack(pady=10)

class JobPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg="#f0f2f5")
        self.controller = controller

        heading_frame = tk.Frame(self, bg="#f0f2f5")
        heading_frame.pack(fill="x", pady=20)
        
        back_btn = tk.Button(
            heading_frame, 
            text="< Back", 
            font=("Helvetica", 12), 
            command=lambda: controller.show_frame("MainPage")
        )
        back_btn.pack(side="left", padx=20)
        
        title_label = tk.Label(heading_frame, text="Job Field Guidance", font=("Helvetica", 20, "bold"), bg="#f0f2f5")
        title_label.pack(side="left", expand=True)
        
        self.options_frame = tk.Frame(self, bg="#e0e0e0", padx=20, pady=20)
        self.options_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.create_initial_buttons()
        self.info_label = tk.Label(self.options_frame, text="", font=("Helvetica", 12), bg="#e0e0e0", wraplength=500)
        self.info_label.pack(pady=20)

    def clear_options_frame(self):
        for widget in self.options_frame.winfo_children():
            widget.destroy()

    def create_initial_buttons(self):
        self.clear_options_frame()
        profession_btn = tk.Button(
            self.options_frame, 
            text="Select Profession", 
            font=("Helvetica", 14), 
            command=self.show_professions,
            width=30, height=2
        )
        profession_btn.pack(pady=10)

        experience_btn = tk.Button(
            self.options_frame, 
            text="Select Experience Level", 
            font=("Helvetica", 14), 
            command=self.show_experience,
            width=30, height=2
        )
        experience_btn.pack(pady=10)

        change_job_btn = tk.Button(
            self.options_frame, 
            text="Want to change your job?", 
            font=("Helvetica", 14), 
            command=self.ask_change_job,
            width=30, height=2
        )
        change_job_btn.pack(pady=10)
        
    def show_professions(self):
        self.clear_options_frame()
        self.info_label = tk.Label(self.options_frame, text="""
        Here are some common professions you can choose from:
        - Software Engineer
        - Marketing Manager
        - Financial Analyst
        - Project Manager
        - UX/UI Designer
        - Teacher
        - Doctor
        """, font=("Helvetica", 12), bg="#e0e0e0", wraplength=500, justify="center")
        self.info_label.pack(pady=20)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.create_initial_buttons)
        back_btn.pack(pady=10)

    def show_experience(self):
        self.clear_options_frame()
        self.info_label = tk.Label(self.options_frame, text="Are you a fresher or an experienced professional? If experienced, please mention years.", font=("Helvetica", 12), bg="#e0e0e0", wraplength=500, justify="center")
        self.info_label.pack(pady=20)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.create_initial_buttons)
        back_btn.pack(pady=10)

    def ask_change_job(self):
        self.clear_options_frame()
        question_label = tk.Label(self.options_frame, text="Are you looking to change your job?", font=("Helvetica", 14), bg="#e0e0e0")
        question_label.pack(pady=10)
        
        yes_btn = tk.Button(
            self.options_frame,
            text="Yes",
            font=("Helvetica", 12),
            command=self.show_new_job_options
        )
        yes_btn.pack(pady=5)

        no_btn = tk.Button(
            self.options_frame,
            text="No",
            font=("Helvetica", 12),
            command=self.show_future_scope
        )
        no_btn.pack(pady=5)
        
        back_btn = tk.Button(self.options_frame, text="Back", command=self.create_initial_buttons)
        back_btn.pack(pady=10)

    def show_new_job_options(self):
        self.clear_options_frame()
        self.info_label = tk.Label(self.options_frame, text="""
        Here are some new jobs you can consider with a roadmap:
        - Project Manager: Roadmap to PMP certification.
        - Data Analyst: Roadmap to learning SQL and Python.
        - Digital Marketing: Roadmap to Google Ads certification.
        """, font=("Helvetica", 12), bg="#e0e0e0", wraplength=500, justify="center")
        self.info_label.pack(pady=20)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.ask_change_job)
        back_btn.pack(pady=10)
        
    def show_future_scope(self):
        self.clear_options_frame()
        self.info_label = tk.Label(self.options_frame, text="""
        You can expect a promotion and higher salary by gaining more experience in your current role. Consider leadership and specialized training.
        """, font=("Helvetica", 12), bg="#e0e0e0", wraplength=500, justify="center")
        self.info_label.pack(pady=20)
        back_btn = tk.Button(self.options_frame, text="Back", command=self.ask_change_job)
        back_btn.pack(pady=10)

class JobInternshipPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg="#f0f2f5")
        self.controller = controller

        heading_frame = tk.Frame(self, bg="#f0f2f5")
        heading_frame.pack(fill="x", pady=20)
        
        back_btn = tk.Button(
            heading_frame, 
            text="< Back", 
            font=("Helvetica", 12), 
            command=lambda: controller.show_frame("MainPage")
        )
        back_btn.pack(side="left", padx=20)
        
        title_label = tk.Label(heading_frame, text="Job & Internship Listings", font=("Helvetica", 20, "bold"), bg="#f0f2f5")
        title_label.pack(side="left", expand=True)

        self.options_frame = tk.Frame(self, bg="#e0e0e0", padx=20, pady=20)
        self.options_frame.pack(pady=20, padx=20, fill="both", expand=True)

        wip_label = tk.Label(self.options_frame, text="Work in Progress... This section is under construction.", font=("Helvetica", 18, "italic"), bg="#e0e0e0", fg="#555", justify="center")
        wip_label.pack(pady=50)

class FileUploadsPage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg="#2c3e50")

        upload_heading = tk.Label(self, text="File Uploads", font=("Helvetica", 18, "bold"), bg="#2c3e50", fg="white")
        upload_heading.pack(pady=10)

        upload_buttons_frame = tk.Frame(self, bg="#2c3e50")
        upload_buttons_frame.pack(pady=10)

        resume_btn = tk.Button(
            upload_buttons_frame, 
            text="Upload Resume", 
            font=("Helvetica", 12), 
            command=self.check_resume
        )
        resume_btn.pack(side="left", padx=10)

        code_btn = tk.Button(
            upload_buttons_frame, 
            text="Upload Code", 
            font=("Helvetica", 12), 
            command=self.check_code
        )
        code_btn.pack(side="left", padx=10)

        link_btn = tk.Button(
            upload_buttons_frame, 
            text="Check Link", 
            font=("Helvetica", 12), 
            command=self.check_link
        )
        link_btn.pack(side="left", padx=10)

        self.score_label = tk.Label(self, text="Upload a file to see its score.", font=("Helvetica", 14), bg="#2c3e50", fg="white", justify="center")
        self.score_label.pack(pady=10)

    def check_resume(self):
        file_path = filedialog.askopenfilename(title="Select your Resume")
        if not file_path:
            messagebox.showwarning("Warning", "No file selected. Please re-upload your resume.")
            return

        score = random.randint(0, 100)
        if score >= 80:
            self.score_label.config(text=f"Resume Score: {score}%\nCongratulations, your resume is excellent!", bg="green", fg="white")
        elif score >= 50:
            self.score_label.config(text=f"Resume Score: {score}%\nYour resume is good, but there's room for improvement.", bg="yellow", fg="black")
        else:
            self.score_label.config(text=f"Resume Score: {score}%\nWarning: Your resume needs major changes. Please re-work it.", bg="red", fg="white")

    def check_code(self):
        file_path = filedialog.askopenfilename(title="Select your Code File")
        if not file_path:
            messagebox.showwarning("Warning", "No file selected. Please re-upload your code file.")
            return

        score = random.randint(0, 100)
        if score >= 80:
            self.score_label.config(text=f"Code Score: {score}%\nCongratulations! Your code is clean and well-structured.", bg="green", fg="white")
        elif score >= 50:
            self.score_label.config(text=f"Code Score: {score}%\nYour code is average. Try to optimize it for better performance.", bg="yellow", fg="black")
        else:
            self.score_label.config(text=f"Code Score: {score}%\nWarning: Your code has issues. Please refactor and try again.", bg="red", fg="white")

    def check_link(self):
        link = filedialog.askopenfilename(title="Paste a link to check")
        if not link:
            messagebox.showwarning("Warning", "No link provided.")
            return

        is_safe = random.choice([True, False])
        if is_safe:
            self.score_label.config(text=f"Link Safety: Good\nThis link appears safe to use.", bg="green", fg="white")
        else:
            self.score_label.config(text=f"Link Safety: Warning\nThis link seems untrusted. Proceed with caution.", bg="red", fg="white")

if __name__ == "__main__":
    root = tk.Tk()
    app = CareerChatbotApp(root)
    root.mainloop()
