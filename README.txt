FOOD RESCUE WEBSITE (Python + Flask)

1. Install Python 3.
2. Open this folder in VS Code.
3. Open Terminal > New Terminal.
4. Install Flask:
       python -m pip install -r requirements.txt
5. Run the website:
       python app.py
6. Open this address in your browser:
       http://127.0.0.1:5000/

FEATURES
- Home page
- Donor and receiver registration/login
- Password hashing
- Donor can add and delete food listings
- Receiver can search by food/category and location
- Receiver can claim available quantities
- Claim history
- Admin dashboard with summary and tables
- JSON files are created automatically in the data folder

DEMO ADMIN LOGIN
Username: admin
Password: admin123

IMPORTANT
- Change the demo admin password before sharing the project.
- This is a student/demo project using JSON files, not a production deployment.
- Keep app.py, templates/, static/, requirements.txt and data/ in the same project folder.
- The website needs app.py running in the terminal. Do not run it in a Jupyter notebook.
- Press Ctrl+C in the terminal to stop the local server.
