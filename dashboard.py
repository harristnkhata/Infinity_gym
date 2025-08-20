import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class Dashboard:
    def __init__(self, username):
        self.username = username

        # ---------- APP SETUP ----------
        self.app = ctk.CTk()
        self.app.title("Workout Dashboard")
        self.app.geometry("1000x600")

        ctk.set_appearance_mode("system")   # "dark", "light", or "system"
        ctk.set_default_color_theme("blue")

        self.sidebar()
        self.main_content()
        self.chart()
        self.profile_panel()

        self.app.mainloop()

    # ---------- SIDEBAR ----------
    def sidebar(self):
        sidebar = ctk.CTkFrame(self.app, width=80, corner_radius=0)
        sidebar.pack(side="left", fill="y")

        buttons = ["🏠 Dashboard", "📊 Statistics", "💪 Workouts", "📅 Classes", "⚙️ Settings"]
        for b in buttons:
            btn = ctk.CTkButton(sidebar, text=b, width=60, height=40)
            btn.pack(pady=15)

    # ---------- MAIN CONTENT ----------
    def main_content(self):
        self.main_frame = ctk.CTkFrame(self.app, corner_radius=10)
        self.main_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        title = ctk.CTkLabel(self.main_frame, text="Marathon Run", font=("Arial", 28, "bold"))
        title.pack(pady=10)

        stats_frame = ctk.CTkFrame(self.main_frame)
        stats_frame.pack(pady=10)

        ctk.CTkLabel(stats_frame, text="🏃 8 KM/H\nBest Speed", font=("Arial", 14)).grid(row=0, column=0, padx=20)
        ctk.CTkLabel(stats_frame, text="🔥 355 KCal\nCalories", font=("Arial", 14)).grid(row=0, column=1, padx=20)
        ctk.CTkLabel(stats_frame, text="⏱ 45.3 Min\nDuration", font=("Arial", 14)).grid(row=0, column=2, padx=20)

    # ---------- CHART (Matplotlib) ----------
    def chart(self):
        fig, ax = plt.subplots(figsize=(4,2), dpi=100)
        ax.plot(["Sun","Mon","Tue","Wed","Thu","Fri","Sat"], [5,7,10,15,8,6,12], marker="o")
        ax.set_title("Weekly Performance")
        ax.set_ylabel("KM")

        canvas = FigureCanvasTkAgg(fig, master=self.main_frame)
        canvas.get_tk_widget().pack(pady=20)

    # ---------- RIGHT PROFILE PANEL ----------
    def profile_panel(self):
        profile_frame = ctk.CTkFrame(self.app, width=250, corner_radius=10)
        profile_frame.pack(side="right", fill="y", padx=10, pady=10)

        user_pic = ctk.CTkLabel(profile_frame, text="👤", font=("Arial", 60))
        user_pic.pack(pady=10)

        # ✅ display username passed from login
        ctk.CTkLabel(profile_frame, text=self.username, font=("Arial", 18, "bold")).pack()
        ctk.CTkLabel(profile_frame, text="American Speedster", font=("Arial", 14)).pack(pady=5)

        summary_frame = ctk.CTkFrame(profile_frame)
        summary_frame.pack(pady=15, fill="x", padx=10)

        ctk.CTkLabel(summary_frame, text="✅ Completed: 24").pack(anchor="w", padx=10, pady=2)
        ctk.CTkLabel(summary_frame, text="⏳ In Progress: 11").pack(anchor="w", padx=10, pady=2)

        status = ctk.CTkLabel(profile_frame, text="Status: Best Condition", text_color="green", font=("Arial", 14, "bold"))
        status.pack(pady=10)

        # Progress Ring (simulate with percentage text)
        progress = ctk.CTkLabel(profile_frame, text="42.6% Marathon Progress", font=("Arial", 16))
        progress.pack(pady=10)
