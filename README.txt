VILLAGEVOICE AI - CLASSROOM WEBSITE PROTOTYPE

WHAT IS INCLUDED
- Home page
- Complaint submission form
- SQLite database storage
- Demo complaint priority suggestion (keyword rules; not a trained AI model)
- Complaint ID tracking
- Admin dashboard with status updates

RUN ON WINDOWS (COLLEGE COMPUTER)
1. Install Python 3 if it is not already installed.
2. Extract the VillageVoiceAI folder.
3. Open the folder in VS Code.
4. Open Terminal > New Terminal.
5. Run: py -m pip install -r requirements.txt
   If "py" does not work, try: python -m pip install -r requirements.txt
6. Run: py app.py
7. Open browser: http://127.0.0.1:5000

PAGES
Home:       http://127.0.0.1:5000/
Report:     http://127.0.0.1:5000/report
Track:      http://127.0.0.1:5000/track
Admin:      http://127.0.0.1:5000/admin

DEMO
- Submit a complaint and note the complaint ID.
- Open Track and enter that ID.
- Open Admin and change its status to In Progress or Resolved.
- Track again to see the updated status.

IMPORTANT LIMITATIONS
- This is a classroom prototype, not a production public-service system.
- Priority is a transparent keyword-based demo rule, not a trained AI model.
- Admin page has no authentication; do not deploy publicly.
- Do not enter sensitive personal information.
