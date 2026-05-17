

from flask import Flask, render_template, request, redirect, url_for
import os

app = Flask(__name__)

# Secret key (used later for sessions, login, etc.)
app.secret_key = "resume_ai_secret_key"

# Folder configurations
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure upload directories exist
os.makedirs(os.path.join(UPLOAD_FOLDER, 'resumes'), exist_ok=True)
os.makedirs(os.path.join(UPLOAD_FOLDER, 'photos'), exist_ok=True)
os.makedirs(os.path.join(UPLOAD_FOLDER, 'videos'), exist_ok=True)


# ---------------------- ROUTES ----------------------

@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    """Main dashboard after choosing an option"""
    return render_template('dashboard.html')


@app.route('/experience')
def experience():
    """Experience selection page"""
    return render_template('experience.html')


@app.route('/template-select')
def template_select():
    """Template selection page"""
    return render_template('template_select.html')


@app.route('/builder/heading')
def builder_heading():
    return render_template('builder/heading.html')


@app.route('/builder/education')
def builder_education():
    return render_template('builder/education.html')


@app.route('/builder/experience')
def builder_experience():
    return render_template('builder/experience.html')


@app.route('/builder/skills')
def builder_skills():
    return render_template('builder/skills.html')


@app.route('/builder/summary')
def builder_summary():
    return render_template('builder/summary.html')


@app.route('/builder/finalize')
def builder_finalize():
    return render_template('builder/finalize.html')


@app.route('/analyzer', methods=['GET', 'POST'])
def analyzer():
    """Resume analyzer page"""
    return render_template('analyzer.html')


@app.route('/video-upload', methods=['GET', 'POST'])
def video_upload():
    """Introduction video upload page"""
    return render_template('video_upload.html')


# ---------------------- MAIN ----------------------

if __name__ == '__main__':
    app.run(debug=True)
