
from flask import Flask, render_template, request, redirect, url_for, flash
import os
from werkzeug.utils import secure_filename

from utils.data_processor import LinkedInDataProcessor
from utils.ollama_client import OllamaClient


app = Flask(__name__)
app.secret_key = 'supersecretkey'
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'csv'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
	os.makedirs(UPLOAD_FOLDER)
# Minimal home route
@app.route('/')
def index():
	return render_template('index.html')


# Minimal home route
@app.route('/')
def hello():
	return "Hello from minimal Flask!"

# Dashboard route
# Dashboard route
dashboard_metrics = None
dashboard_ai_insights = None
@app.route('/dashboard')
def dashboard():
	global dashboard_metrics, dashboard_ai_insights
	return render_template('dashboard.html', metrics=dashboard_metrics, ai_insights=dashboard_ai_insights)

# Helper to check allowed file type
def allowed_file(filename):
	return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

import pandas as pd
# Upload route
@app.route('/upload', methods=['POST'])
def upload():
	global dashboard_metrics, dashboard_ai_insights
	model = request.form.get('model', 'llama3.3:1b')
	files = request.files.getlist('posts') + request.files.getlist('shares')
	files = [f for f in files if f and f.filename]
	if not files:
		flash('Please upload at least one CSV file!')
		return redirect(url_for('index'))
	if len(files) == 1:
		file = files[0]
		if not allowed_file(file.filename):
			flash('Only CSV files are allowed!')
			return redirect(url_for('index'))
		file_path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(file.filename))
		file.save(file_path)
		# Auto-detect type
		try:
			df = pd.read_csv(file_path, nrows=1)
			cols = set(df.columns.str.lower())
			posts_cols = {'date', 'creation date', 'created at', 'timestamp', 'likes', 'comments'}
			shares_cols = {'share', 'reshare', 'reshared', 'original share'}
			if cols & posts_cols:
				posts_path = file_path
				shares_path = None
			elif cols & shares_cols:
				posts_path = None
				shares_path = file_path
			else:
				flash('Could not auto-detect if the file is Posts or Shares. Please upload both files if possible.')
				return redirect(url_for('index'))
		except Exception as e:
			flash(f'Error reading file: {str(e)}')
			return redirect(url_for('index'))
	elif len(files) == 2:
		# Try to assign by filename
		posts_path, shares_path = None, None
		for f in files:
			name = f.filename.lower()
			path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(f.filename))
			f.save(path)
			if 'post' in name:
				posts_path = path
			elif 'share' in name:
				shares_path = path
		if not posts_path or not shares_path:
			# Fallback: try auto-detect by columns
			for f in files:
				path = os.path.join(app.config['UPLOAD_FOLDER'], secure_filename(f.filename))
				try:
					df = pd.read_csv(path, nrows=1)
					cols = set(df.columns.str.lower())
					posts_cols = {'date', 'creation date', 'created at', 'timestamp', 'likes', 'comments'}
					shares_cols = {'share', 'reshare', 'reshared', 'original share'}
					if cols & posts_cols:
						posts_path = path
					elif cols & shares_cols:
						shares_path = path
				except Exception:
					continue
		if not posts_path or not shares_path:
			flash('Could not auto-detect both Posts and Shares files. Please check your uploads.')
			return redirect(url_for('index'))
	else:
		flash('Please upload at most two files (Posts and Shares).')
		return redirect(url_for('index'))

	processor = LinkedInDataProcessor()
	try:
		processor.load_data(posts_path, shares_path)
		dashboard_metrics = processor.calculate_engagement_metrics()
		prompt = processor.prepare_ollama_prompt(dashboard_metrics)
		ollama = OllamaClient()
		ai_result = ollama.analyze_data(prompt, model=model)
		dashboard_ai_insights = ai_result
		flash('Files uploaded and processed successfully!')
		return redirect(url_for('dashboard'))
	except Exception as e:
		flash(f'Error processing file(s): {str(e)}')
		return redirect(url_for('index'))

if __name__ == '__main__':
	print("Starting minimal Flask app on port 5050...")
	app.run(host='127.0.0.1', port=5050, debug=True)
 
