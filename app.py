from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
import uuid
from config import DevelopmentConfig
from modules.resume_parser import extract_text
from modules.skill_extractor import extract_skills_as_string
from monitor import start_monitoring, calculate_interview_score


# --------------------------------------------------
# App Configuration
# --------------------------------------------------

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

mysql = MySQL(app)
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'


login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


# --------------------------------------------------
# User Model
# --------------------------------------------------

class User(UserMixin):
    def __init__(self, id, email,full_name):
        self.id = id
        self.full_name = full_name
        self.email = email


@login_manager.user_loader
def load_user(user_id):
    # cur = mysql.connection.cursor()
    conn = mysql.connect
    cur = conn.cursor()
    cur.execute("SELECT id, full_name, email FROM users WHERE id = %s", (user_id,))
    user = cur.fetchone()
    cur.close()

    if user:
        return User(user['id'], user['full_name'], user['email'])
    return None


# --------------------------------------------------
# Authentication Routes
# --------------------------------------------------

# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         Full = request.form['fname']
#         email = request.form['email']
#         password = request.form['password']
#         confirm = request.form['confirm_password']

#         if password != confirm:
#             flash("Passwords do not match", "danger")
#             return redirect(url_for('register'))

#         hashed_password = generate_password_hash(password)

#         # cur = mysql.connection.cursor()
#         conn = mysql.connect
#         cur = conn.cursor()
#         cur.execute("SELECT id FROM users WHERE email = %s", (email,))
#         if cur.fetchone():
#             flash("Email already registered", "warning")
#             cur.close()
#             return redirect(url_for('register'))

#         cur.execute("INSERT INTO users (email, password) VALUES (%s, %s)",
#                     (email, hashed_password))
#         conn.commit()
#         cur.close()

#         flash("Registration successful! Please login.", "success")
#         return redirect(url_for('login'))

#     return render_template("register.html")


# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        password = request.form.get('password')

        # Basic validation
        if not full_name or not email or not password:
            flash("All fields are required.")
            return redirect(url_for('register'))

        password_hash = generate_password_hash(password)

        try:
            conn = mysql.connect
            cur = conn.cursor()

            # Check if email already exists
            cur.execute("SELECT id FROM users WHERE email = %s", (email,))
            existing_user = cur.fetchone()

            if existing_user:
                flash("Email already registered. Please login.")
                cur.close()
                return redirect(url_for('login'))

            # Insert new user
            cur.execute("""
                INSERT INTO users (full_name, email, password)
                VALUES (%s, %s, %s)
            """, (full_name, email, password_hash))

            conn.commit()
            cur.close()

            flash("Registration successful. Please login.")
            return redirect(url_for('login'))

        except Exception as e:
            return f"Database Error: {str(e)}"

    return render_template('register.html')



# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form['email']
#         password = request.form['password']

#         # cur = mysql.connection.cursor()
#         conn = mysql.connect
#         cur = conn.cursor()
#         cur.execute("SELECT * FROM users WHERE email = %s", (email,))
#         user = cur.fetchone()
#         cur.close()

#         if user and check_password_hash(user['password'], password):
#             login_user(User(user['id'], user['email']))
#             return redirect(url_for('dashboard'))

#         flash("Invalid email or password", "danger")

#     return render_template("login.html")

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = mysql.connect
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cur.fetchone()
        cur.close()

        if user and check_password_hash(user['password'], password):
            login_user(User(user['id'], user['full_name'], user['email']))
            return redirect(url_for('dashboard'))

        flash("Invalid email or password")

    return render_template('login.html')



@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash("Logged out successfully", "info")
    return redirect(url_for('login'))


# --------------------------------------------------
# Dashboard
# --------------------------------------------------

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template("dashboard.html")


# --------------------------------------------------
# Resume Upload
# --------------------------------------------------

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


@app.route('/upload_resume', methods=['GET', 'POST'])
@login_required
def upload_resume():
    if request.method == 'POST':

        if 'resume' not in request.files:
            flash("No file selected", "danger")
            return redirect(request.url)

        file = request.files['resume']

        if file.filename == '':
            flash("No file selected", "danger")
            return redirect(request.url)

        if not allowed_file(file.filename):
            flash("Only PDF and DOCX files allowed", "danger")
            return redirect(request.url)

        filename = secure_filename(file.filename)
        unique_name = str(uuid.uuid4()) + "_" + filename

        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_name)
        file.save(file_path)

        resume_text = extract_text(file_path)
        skills = extract_skills_as_string(resume_text)

        conn = mysql.connect
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO resumes (user_id, file_path, extracted_skills)
            VALUES (%s, %s, %s)
        """, (current_user.id, file_path, skills))
        conn.commit()
        cur.close()

        flash("Resume uploaded and analyzed successfully!", "success")
        return render_template("upload_resume.html", skills=skills)

    return render_template("upload_resume.html")


# --------------------------------------------------
# Aptitude Test
# --------------------------------------------------

@app.route('/aptitude_test', methods=['GET', 'POST'])
@login_required
def aptitude_test():

    conn = mysql.connect
    cur = conn.cursor()

    if request.method == 'POST':

        cur.execute("SELECT * FROM aptitude_questions")
        questions = cur.fetchall()

        score = 0

        for q in questions:
            selected = request.form.get(str(q['id']))
            if selected == q['correct_option']:
                score += 1

        cur.execute("""
            INSERT INTO aptitude_results (user_id, score)
            VALUES (%s, %s)
        """, (current_user.id, score))

        conn.commit()
        cur.close()

        return render_template("aptitude_result.html", score=score)

    cur.execute("SELECT * FROM aptitude_questions ORDER BY RAND() LIMIT 5")
    questions = cur.fetchall()
    cur.close()

    return render_template("aptitude_test.html", questions=questions)


# --------------------------------------------------
# AI Interview Monitoring
# --------------------------------------------------

@app.route('/start_interview')
@login_required
def start_interview():

    metrics = start_monitoring()

    interview_score, eye, confidence, noise = calculate_interview_score(metrics)

    # cur = mysql.connection.cursor()
    conn = mysql.connect
    cur = conn.cursor()

    # Save interview metrics
    cur.execute("""
        INSERT INTO interview_analysis 
        (user_id, eye_contact_score, confidence_score, noise_level)
        VALUES (%s, %s, %s, %s)
    """, (current_user.id, eye, confidence, noise))

    # Get latest aptitude score
    cur.execute("""
        SELECT score FROM aptitude_results
        WHERE user_id = %s
        ORDER BY id DESC LIMIT 1
    """, (current_user.id,))

    aptitude_row = cur.fetchone()
    aptitude_score = aptitude_row['score'] if aptitude_row else 0

    # Final score calculation
    final_score = round((aptitude_score * 0.6) + (interview_score * 0.4), 2)

    cur.execute("""
        INSERT INTO final_scores
        (user_id, aptitude_score, interview_score, final_score)
        VALUES (%s, %s, %s, %s)
    """, (current_user.id, aptitude_score, interview_score, final_score))

    conn.commit()
    cur.close()

    return redirect(url_for('final_result'))


# --------------------------------------------------
# Final Result
# --------------------------------------------------

@app.route('/final_result')
@login_required
def final_result():

    conn = mysql.connect
    cur = conn.cursor()
    # cur.execute("""
    #     SELECT * FROM final_scores
    #     WHERE user_id = %s
    #     ORDER BY id DESC LIMIT 1
    # """, (current_user.id,))
    cur.execute("""
    SELECT 
        fs.*,
        ia.eye_contact_score,
        ia.confidence_score,
        ia.noise_level
    FROM final_scores fs
    JOIN interview_analysis ia 
        ON fs.user_id = ia.user_id
    WHERE fs.user_id = %s
    ORDER BY fs.id DESC, ia.id DESC LIMIT 1
    """,(current_user.id,))

    result = cur.fetchone()  
    cur.close()

    return render_template("final_result.html", result=result)



# --------------------------------------------------
# Home Page
# --------------------------------------------------

@app.route('/')
def home():
    return redirect(url_for('login'))


# --------------------------------------------------
# Run Application
# --------------------------------------------------

if __name__ == "__main__":
    #app.run(debug=True,port=5001)
    app.run(port=5001, debug=False, use_reloader=False)
