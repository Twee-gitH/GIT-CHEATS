import streamlit as st

# Title of the web page
st.set_page_config(page_title="OFFICIAL GIT COMMAND CHEAT SHEET")

st.title("📂 OFFICIAL GIT COMMAND CHEAT SHEET")

# The code block your viewers will see
cheat_sheet = """
# 1. SAVE & PUSH (Update Live App)
git add .
git commit -m "Update application"
git push origin main

# 2. SYNC & PULL (Get Web Changes)
git pull origin main

# 3. UNDO & RESET (Fix Mistakes)
git reset --hard HEAD
git checkout -- app.py

# 4. STATUS & HISTORY (Check Work)
git status
git log --oneline

# 5. BRANCHING (Safe Testing)
git checkout -b testing-mode
git checkout main

# 6. FILE MANAGEMENT
git rm filename.py
git mv old_name.py new_name.py
"""

st.code(cheat_sheet, language="bash")

st.info("Copy and paste these commands into your terminal.")
