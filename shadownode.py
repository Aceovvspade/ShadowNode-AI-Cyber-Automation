\
"""
ShadowNode AI Cyber Automation

A safe Python desktop portfolio project focused on:
- IT support troubleshooting
- AI-style workflow assistance
- Cybersecurity awareness
- Logging and reporting
- Automation concepts

This project does not perform offensive security actions.
"""

from __future__ import annotations

import datetime as _dt
import logging
import os
import platform
import sys
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk


APP_NAME = "ShadowNode AI Cyber Automation"
APP_VERSION = "1.0.0"

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
REPORT_DIR = BASE_DIR / "reports"
LOG_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "shadownode.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


TROUBLESHOOTING_WORKFLOWS = {
    "Network Issue": [
        "Confirm the user is connected to Wi-Fi or Ethernet.",
        "Check whether the issue affects one device or multiple devices.",
        "Restart the browser or application experiencing the issue.",
        "Run basic connectivity checks such as opening a trusted website.",
        "Verify IP address, DNS settings, and gateway if applicable.",
        "Restart the router/modem if multiple users are affected.",
        "Document error messages, time of issue, and affected services.",
        "Escalate if the issue appears to be ISP, firewall, or infrastructure related.",
    ],
    "Slow Computer": [
        "Ask when the slowdown started and whether anything changed recently.",
        "Check running applications and close unnecessary programs.",
        "Review startup programs and background tasks.",
        "Check available disk space and memory usage.",
        "Restart the computer if it has not been rebooted recently.",
        "Verify operating system and driver updates.",
        "Run an approved antivirus or endpoint security scan.",
        "Document findings and recommend escalation if hardware failure is suspected.",
    ],
    "Account Login Issue": [
        "Confirm the user is entering the correct username or email.",
        "Check for caps lock, keyboard language issues, or expired passwords.",
        "Verify whether MFA or account recovery is available.",
        "Check if the account is locked, disabled, or expired.",
        "Use official password reset procedures only.",
        "Never ask for or store the user's password.",
        "Document the issue and the recovery steps attempted.",
        "Escalate to identity or admin support if access cannot be restored.",
    ],
    "Phishing Email Review": [
        "Check the sender address carefully for misspellings or spoofing.",
        "Look for urgent language, threats, or unusual requests.",
        "Do not click links or download attachments from suspicious messages.",
        "Hover over links to inspect the actual destination when safe to do so.",
        "Verify requests through a trusted separate communication channel.",
        "Report the message using the organization's phishing report process.",
        "Preserve the email for security review if required.",
        "Educate the user on warning signs and safe email habits.",
    ],
    "Cloud Alert": [
        "Identify the affected cloud service, resource, and region.",
        "Check the timestamp, severity, and alert description.",
        "Review recent changes, deployments, or access events.",
        "Confirm whether the alert is active, resolved, or repeated.",
        "Check documentation and runbooks for the alert type.",
        "Gather logs and screenshots for escalation.",
        "Avoid making major changes without authorization.",
        "Document the incident and recommended next steps.",
    ],
}


class ShadowNodeApp(tk.Tk):
    """Main ShadowNode desktop app."""

    def __init__(self) -> None:
        super().__init__()
        self.title(APP_NAME)
        self.geometry("1050x680")
        self.minsize(900, 600)
        self.configure(bg="#0b1220")

        self.selected_workflow = tk.StringVar(value="Network Issue")
        self.status_text = tk.StringVar(value="Ready")

        self._configure_styles()
        self._build_ui()
        logging.info("ShadowNode started")

    def _configure_styles(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")

        style.configure(
            "TFrame",
            background="#0b1220",
        )
        style.configure(
            "Card.TFrame",
            background="#111827",
            relief="flat",
        )
        style.configure(
            "TLabel",
            background="#0b1220",
            foreground="#e5e7eb",
            font=("Segoe UI", 10),
        )
        style.configure(
            "Title.TLabel",
            background="#0b1220",
            foreground="#ffffff",
            font=("Segoe UI", 20, "bold"),
        )
        style.configure(
            "Subtitle.TLabel",
            background="#0b1220",
            foreground="#93c5fd",
            font=("Segoe UI", 11),
        )
        style.configure(
            "CardTitle.TLabel",
            background="#111827",
            foreground="#ffffff",
            font=("Segoe UI", 13, "bold"),
        )
        style.configure(
            "CardText.TLabel",
            background="#111827",
            foreground="#d1d5db",
            font=("Segoe UI", 10),
        )
        style.configure(
            "TButton",
            font=("Segoe UI", 10, "bold"),
            padding=8,
            background="#2563eb",
            foreground="#ffffff",
        )
        style.map(
            "TButton",
            background=[("active", "#1d4ed8")],
            foreground=[("active", "#ffffff")],
        )
        style.configure(
            "TCombobox",
            fieldbackground="#111827",
            background="#111827",
            foreground="#ffffff",
        )

    def _build_ui(self) -> None:
        header = ttk.Frame(self)
        header.pack(fill="x", padx=24, pady=(22, 10))

        ttk.Label(header, text=APP_NAME, style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="AI Automation • Cybersecurity Awareness • IT Support Troubleshooting • Python Portfolio Project",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(4, 0))

        main = ttk.Frame(self)
        main.pack(fill="both", expand=True, padx=24, pady=14)

        left = ttk.Frame(main, style="Card.TFrame")
        left.pack(side="left", fill="both", expand=True, padx=(0, 12))

        right = ttk.Frame(main, style="Card.TFrame", width=340)
        right.pack(side="right", fill="y", padx=(12, 0))
        right.pack_propagate(False)

        self._build_assistant_card(left)
        self._build_output_card(left)
        self._build_system_card(right)
        self._build_actions_card(right)

        status = ttk.Label(
            self,
            textvariable=self.status_text,
            background="#030712",
            foreground="#93c5fd",
            anchor="w",
            padding=10,
        )
        status.pack(fill="x", side="bottom")

    def _build_assistant_card(self, parent: ttk.Frame) -> None:
        card = ttk.Frame(parent, style="Card.TFrame")
        card.pack(fill="x", padx=18, pady=18)

        ttk.Label(card, text="AI-Style Troubleshooting Assistant", style="CardTitle.TLabel").pack(
            anchor="w", pady=(0, 8)
        )

        ttk.Label(
            card,
            text="Select a scenario and generate a structured support workflow.",
            style="CardText.TLabel",
        ).pack(anchor="w", pady=(0, 10))

        row = ttk.Frame(card, style="Card.TFrame")
        row.pack(fill="x")

        combo = ttk.Combobox(
            row,
            textvariable=self.selected_workflow,
            values=list(TROUBLESHOOTING_WORKFLOWS.keys()),
            state="readonly",
            width=28,
        )
        combo.pack(side="left", padx=(0, 10))

        ttk.Button(row, text="Generate Workflow", command=self.generate_workflow).pack(
            side="left", padx=(0, 10)
        )
        ttk.Button(row, text="Clear", command=self.clear_output).pack(side="left")

    def _build_output_card(self, parent: ttk.Frame) -> None:
        card = ttk.Frame(parent, style="Card.TFrame")
        card.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        ttk.Label(card, text="Output", style="CardTitle.TLabel").pack(anchor="w", pady=(0, 8))

        self.output = tk.Text(
            card,
            height=18,
            wrap="word",
            bg="#030712",
            fg="#e5e7eb",
            insertbackground="#ffffff",
            relief="flat",
            font=("Consolas", 10),
            padx=12,
            pady=12,
        )
        self.output.pack(fill="both", expand=True)

        self.output.insert(
            "1.0",
            "Welcome to ShadowNode. Choose a scenario and click Generate Workflow.\n\n"
            "This app is a safe portfolio project for IT support, cybersecurity awareness, and AI automation concepts.",
        )

    def _build_system_card(self, parent: ttk.Frame) -> None:
        card = ttk.Frame(parent, style="Card.TFrame")
        card.pack(fill="x", padx=18, pady=18)

        ttk.Label(card, text="System Snapshot", style="CardTitle.TLabel").pack(anchor="w", pady=(0, 8))

        info = self._system_snapshot()
        self.system_label = ttk.Label(card, text=info, style="CardText.TLabel", justify="left")
        self.system_label.pack(anchor="w")

    def _build_actions_card(self, parent: ttk.Frame) -> None:
        card = ttk.Frame(parent, style="Card.TFrame")
        card.pack(fill="x", padx=18, pady=(0, 18))

        ttk.Label(card, text="Actions", style="CardTitle.TLabel").pack(anchor="w", pady=(0, 8))

        ttk.Button(card, text="Refresh System Snapshot", command=self.refresh_snapshot).pack(
            fill="x", pady=5
        )
        ttk.Button(card, text="Export Report", command=self.export_report).pack(fill="x", pady=5)
        ttk.Button(card, text="Open Log File Path", command=self.show_log_path).pack(fill="x", pady=5)
        ttk.Button(card, text="About ShadowNode", command=self.show_about).pack(fill="x", pady=5)

    def _system_snapshot(self) -> str:
        now = _dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return (
            f"App Version: {APP_VERSION}\n"
            f"Time: {now}\n"
            f"OS: {platform.system()} {platform.release()}\n"
            f"Machine: {platform.machine()}\n"
            f"Python: {sys.version.split()[0]}\n"
            f"User Folder: {Path.home().name}\n"
            f"Log File: {LOG_FILE.name}"
        )

    def generate_workflow(self) -> None:
        scenario = self.selected_workflow.get()
        steps = TROUBLESHOOTING_WORKFLOWS.get(scenario, [])

        timestamp = _dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        text = [
            f"ShadowNode Workflow Generated: {timestamp}",
            f"Scenario: {scenario}",
            "",
            "Recommended Steps:",
        ]
        for index, step in enumerate(steps, start=1):
            text.append(f"{index}. {step}")

        text.extend(
            [
                "",
                "Documentation Notes:",
                "- Record the user impact.",
                "- Record the troubleshooting steps completed.",
                "- Record any escalation path used.",
                "- Never collect passwords, private keys, or sensitive credentials.",
            ]
        )

        self.output.delete("1.0", "end")
        self.output.insert("1.0", "\n".join(text))
        self.status_text.set(f"Generated workflow for: {scenario}")
        logging.info("Generated workflow for scenario: %s", scenario)

    def clear_output(self) -> None:
        self.output.delete("1.0", "end")
        self.status_text.set("Output cleared")
        logging.info("Output cleared")

    def refresh_snapshot(self) -> None:
        self.system_label.configure(text=self._system_snapshot())
        self.status_text.set("System snapshot refreshed")
        logging.info("System snapshot refreshed")

    def export_report(self) -> None:
        content = self.output.get("1.0", "end").strip()
        if not content:
            messagebox.showwarning("Export Report", "There is no content to export.")
            return

        filename = f"shadownode_report_{_dt.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        path = REPORT_DIR / filename
        path.write_text(content, encoding="utf-8")

        self.status_text.set(f"Report exported: {filename}")
        logging.info("Report exported: %s", path)
        messagebox.showinfo("Export Complete", f"Report saved to:\n{path}")

    def show_log_path(self) -> None:
        messagebox.showinfo("Log File", f"ShadowNode log file:\n{LOG_FILE}")
        logging.info("Displayed log file path")

    def show_about(self) -> None:
        messagebox.showinfo(
            "About ShadowNode",
            f"{APP_NAME}\nVersion {APP_VERSION}\n\n"
            "A safe Python portfolio project for AI automation, IT support, "
            "cybersecurity awareness, logging, and troubleshooting workflows.",
        )


def main() -> None:
    app = ShadowNodeApp()
    app.mainloop()


if __name__ == "__main__":
    main()
