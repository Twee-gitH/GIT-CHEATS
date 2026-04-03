import streamlit as st

# Title for the browser tab
st.set_page_config(page_title="OFFICIAL GIT COMMAND CHEAT SHEET", page_icon="🚀")

# Title on the page
st.title("📂 OFFICIAL GIT COMMAND CHEAT SHEET")

# The code block content
git_codes = """
# ==========================================
# 1. SAVE & PUSH (Update Live App)
# ==========================================
git add .
git commit -m "Update application"
git push origin main

# ==========================================
# 2. SYNC & PULL (Get Web Changes)
# ==========================================
git pull origin main

# ==========================================
# 3. UNDO & RESET (Fix Mistakes)
# ==========================================
# Reset everything to last save:
git reset --hard HEAD

# Undo a specific file:
git checkout -- app.py

# ==========================================
# 4. STATUS & HISTORY (Check Work)
# ==========================================
git status
git log --oneline

# ==========================================
# 5. BRANCHING (Safe Testing)
# ==========================================
# Create a test branch:
git checkout -b testing-mode

# Switch back to main app:
git checkout main

# ==========================================
# 6. FILE MANAGEMENT
# ==========================================
# Delete a file:
git rm filename.py

# Rename a file:
git mv old_name.py new_name.py
"""

# Display the codes in a copyable box
st.code(git_codes, language="bash")

st.success("Tip: Click the copy icon in the top right of the black box above!")
