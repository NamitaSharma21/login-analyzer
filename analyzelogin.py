import tkinter as tk
from tkinter import scrolledtext

# ---------------- GLOBAL OUTPUT ----------------
output_text = ""

def custom_print(msg):
    global output_text
    output_text += msg + "\n"

# ---------------- LOGIN PAGE ANALYZER LOGIC ----------------
def analyze_login_page(html):
    global output_text
    output_text = ""
    html_lower = html.lower()

    # Intro / Hello lines
    custom_print("Hello everyone, this is the Login Page Analyzer Program.\n")
    custom_print("This program analyzes whether a login page is safe or not.\n")
    custom_print("Criteria for a safe login page:")
    custom_print("• Uses HTTPS protocol")
    custom_print("• Contains a password field")
    custom_print("• Does not mimic popular brands\n")
    custom_print("-" * 50)

    # Password field check
    if '<input type="password"' in html_lower:
        custom_print("✓ Password field found.")
    else:
        custom_print("✗ Password field not found.")

    # HTTPS check
    if 'https://' in html_lower:
        custom_print("✓ HTTPS protocol is used.")
    else:
        custom_print("✗ HTTPS protocol is not used.")

    # Brand mimicking check
    brand_list = [
        "google", "facebook", "instagram", "linkedin",
        "github", "microsoft", "apple", "amazon", "paypal"
    ]

    brand_found = False
    for brand in brand_list:
        if brand in html_lower:
            custom_print(f"✗ Brand mimicking detected: {brand}")
            brand_found = True
            break

    if not brand_found:
        custom_print("✓ No known brand mimicking detected.")

    # Final verdict
    custom_print("\n" + "-" * 50)
    if "✗" in output_text:
        custom_print("⚠️ FINAL RESULT: Login page looks SUSPICIOUS.")
    else:
        custom_print("✅ FINAL RESULT: Login page looks SAFE.")

# ---------------- GUI ----------------
window = tk.Tk()
window.title("Login Page Security Analyzer")
window.geometry("820x650")
window.config(bg="#0f172a")  # dark background

# Title
tk.Label(
    window,
    text="LOGIN PAGE SECURITY ANALYZER",
    font=("Segoe UI", 18, "bold"),
    bg="#0f172a",
    fg="#38bdf8"  # light cyan
).pack(pady=10)

# Subtitle
tk.Label(
    window,
    text="Paste the HTML source code of a login page and analyze its security",
    font=("Segoe UI", 11),
    bg="#0f172a",
    fg="#e0e7ff"
).pack()

# HTML Input Box
html_input = scrolledtext.ScrolledText(
    window,
    width=95,
    height=14,
    font=("Consolas", 10),
    bg="#1e293b",       # dark blue
    fg="#f8fafc",       # light text
    insertbackground="white"  # cursor color
)
html_input.pack(pady=12)

# Output Box
output_box = scrolledtext.ScrolledText(
    window,
    width=95,
    height=14,
    font=("Consolas", 10),
    bg="#1e293b",        # dark blue
    fg="#f8fafc",
    bd=0,
    relief="groove",
    highlightbackground="#2563eb",  # side blue border
    highlightthickness=3,
    state="disabled",
    insertbackground="white"
)
output_box.pack(pady=10, padx=20)

def analyze_gui():
    html = html_input.get("1.0", tk.END)
    analyze_login_page(html)

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, output_text)

    # Color coding for tags
    output_box.tag_configure("safe", foreground="#16a34a")      # green
    output_box.tag_configure("warning", foreground="#f43f5e")   # red
    output_box.tag_configure("info", foreground="#38bdf8")      # cyan / info
    output_box.tag_configure("header", foreground="#facc15")    # yellow for intro lines

    for i, line in enumerate(output_text.split("\n"), start=1):
        if "✓" in line or "SAFE" in line:
            output_box.tag_add("safe", f"{i}.0", f"{i}.end")
        elif "✗" in line or "SUSPICIOUS" in line or "⚠️" in line:
            output_box.tag_add("warning", f"{i}.0", f"{i}.end")
        elif "Hello" in line or "Criteria" in line or "-" in line:
            output_box.tag_add("header", f"{i}.0", f"{i}.end")
        else:
            output_box.tag_add("info", f"{i}.0", f"{i}.end")

    output_box.config(state="disabled")

# Analyze Button
tk.Button(
    window,
    text="Analyze Login Page",
    font=("Segoe UI", 12, "bold"),
    bg="#2563eb",  # bright blue
    fg="white",
    padx=20,
    pady=6,
    command=analyze_gui
).pack(pady=8)

window.mainloop()
