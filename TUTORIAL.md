# ShadowNode Tutorial

This tutorial explains how to download, run, and use ShadowNode AI Cyber Automation.

ShadowNode is a safe Python desktop application built for portfolio use. It focuses on AI-style troubleshooting, IT support workflows, cybersecurity awareness, logging, system snapshots, and report exports.

---

## 1. Requirements

Before running ShadowNode, make sure you have:

- Windows, macOS, or Linux
- Python 3.10 or newer installed
- Git installed, if you want to clone the repository
- Basic terminal or command prompt knowledge

ShadowNode currently uses Python standard library modules, so no extra packages are required.

---

## 2. Download the Project

You can download the project in two ways.

### Option A: Download from GitHub

1. Go to the ShadowNode GitHub repository.
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Extract the ZIP file.
5. Open the extracted folder.

### Option B: Clone with Git

Open Command Prompt or Terminal and run:

```bash
git clone https://github.com/YOURUSERNAME/ShadowNode-AI-Cyber-Automation.git
```

Then open the project folder:

```bash
cd ShadowNode-AI-Cyber-Automation
```

Replace `YOURUSERNAME` with your actual GitHub username.

---

## 3. Run ShadowNode

Inside the project folder, run:

```bash
python shadownode.py
```

If that does not work, try:

```bash
py shadownode.py
```

or:

```bash
python3 shadownode.py
```

The ShadowNode desktop app should open.

---

## 4. How to Use the App

After the app opens, you will see a clean desktop interface with a troubleshooting assistant and system snapshot panel.

### Step 1: Choose a Scenario

Use the dropdown menu to select a troubleshooting scenario.

Available scenarios include:

- Network Issue
- Slow Computer
- Account Login Issue
- Phishing Email Review
- Cloud Alert

### Step 2: Generate a Workflow

Click **Generate Workflow**.

ShadowNode will create a structured troubleshooting guide for the selected scenario.

The guide includes:

- Recommended support steps
- Documentation reminders
- Safe cybersecurity practices
- Escalation notes

### Step 3: Review System Snapshot

The System Snapshot area shows safe local system information such as:

- App version
- Current time
- Operating system
- Machine type
- Python version
- Log file name

This is designed for safe documentation practice and does not collect passwords or private information.

### Step 4: Export a Report

Click **Export Report** to save the generated workflow as a text report.

Reports are saved in the local `reports` folder.

This is useful for practicing IT support documentation and incident notes.

### Step 5: Check Logs

ShadowNode records basic app activity in the `logs` folder.

The log file helps show how the app tracks events such as:

- App startup
- Workflow generation
- Report export
- Snapshot refresh

---

## 5. Example Use Case

Example: A user reports that their internet is not working.

1. Open ShadowNode.
2. Select **Network Issue**.
3. Click **Generate Workflow**.
4. Follow the steps shown in the output box.
5. Export the report after reviewing the workflow.

This creates a simple IT-support-style troubleshooting document.

---

## 6. Project Structure

The project is organized like this:

```text
ShadowNode-AI-Cyber-Automation/
│
├── shadownode.py
├── README.md
├── TUTORIAL.md
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── docs/
│   ├── features.md
│   └── security_note.md
│
├── assets/
│   └── README.md
│
├── logs/
│   └── shadownode.log
│
└── reports/
    └── exported reports
```

The `logs` and `reports` folders may be created automatically when the app runs.

---

## 7. Troubleshooting

### Problem: Python is not recognized

Install Python from the official Python website and make sure **Add Python to PATH** is checked during installation.

Then restart Command Prompt and try again.

### Problem: The app does not open

Make sure you are inside the correct project folder and run:

```bash
python shadownode.py
```

### Problem: The report does not save

Make sure the project folder is not inside a restricted system folder. Try moving the project to your Desktop or Documents folder.

### Problem: The window opens but looks small

Resize the window. ShadowNode is built as a desktop UI and can be resized.

---

## 8. Safety and Ethics

ShadowNode is a safe educational and portfolio project.

It does not:

- Collect passwords
- Store credentials
- Harvest private data
- Exploit systems
- Scan unauthorized networks
- Bypass security tools
- Perform offensive cybersecurity actions

The purpose of ShadowNode is to demonstrate practical skills in Python, IT support, cybersecurity awareness, automation, logging, and documentation.

---

## 9. Future Improvements

Planned upgrades may include:

- AI assistant integration
- More troubleshooting scenarios
- Ticket-style report templates
- Cloud monitoring mockups
- Dark/light mode settings
- PDF report exports
- Dashboard charts
- Installer release

---

## 10. Portfolio Summary

ShadowNode demonstrates hands-on experience with:

- Python desktop application development
- IT support troubleshooting workflows
- Cybersecurity awareness
- Logging and reporting
- Workflow automation
- Technical documentation
- Safe AI-style support concepts

This project can be added to GitHub, LinkedIn, and a resume as a portfolio project for IT support, cloud, cybersecurity, and AI automation roles.
