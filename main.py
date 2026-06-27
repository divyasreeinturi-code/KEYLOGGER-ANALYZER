import customtkinter as ctk
import threading

from core.process_monitor import scan_processes
from core.file_monitor import scan_files
from core.network_monitor import scan_network
from security.alert_system import show_alert
from utils.logger import log_event


ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class KeyloggerAnalyzer(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Keylogger Analyzer")
        self.geometry("900x600")

        self.scanning = False

        ctk.CTkLabel(self, text="🛡 KEYLOGGER ANALYZER",
                     font=("Arial", 26, "bold")).pack(pady=20)

        self.status = ctk.CTkLabel(self, text="Status: Ready")
        self.status.pack(pady=10)

        self.output = ctk.CTkTextbox(self, width=850, height=400)
        self.output.pack()

        ctk.CTkButton(self, text="Start Scan",
                      command=self.start_scan).pack(pady=10)

    def start_scan(self):
        if not self.scanning:
            threading.Thread(target=self.run_scan, daemon=True).start()

    def run_scan(self):
        self.scanning = True
        self.after(0, lambda: self.status.configure(text="Scanning..."))

        processes = scan_processes()
        files = scan_files()
        network = scan_network()

        all_threats = processes + files + network

        log_event("THREATS", str(all_threats))

        output_text = ""
        threat_count = 0

        for t in all_threats:

            name = t.get("name") or t.get("file") or t.get("ip", "unknown")
            pid = t.get("pid", "-")
            risk = t.get("risk", 0)

            if risk > 50:
                threat_count += 1

            if risk > 70:
                show_alert(name, "HIGH")

            output_text += f"{name} | PID:{pid} | Risk:{risk}\n"

        def update():
            self.output.delete("1.0", "end")
            self.output.insert("1.0", output_text)
            self.status.configure(text=f"Scan Complete | Threats: {threat_count}")

        self.after(0, update)
        self.scanning = False


if __name__ == "__main__":
    app = KeyloggerAnalyzer()
    app.mainloop()