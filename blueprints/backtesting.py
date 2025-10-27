from flask import Blueprint, request, jsonify, render_template, flash, redirect, url_for
from utils.session import check_session_validity
from werkzeug.utils import secure_filename
import os

backtesting_bp = Blueprint('backtesting_bp', __name__, url_prefix='/backtesting')

UPLOAD_FOLDER = 'uploads/backtesting'
ALLOWED_EXTENSIONS = {'csv'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@backtesting_bp.route('/upload', methods=['POST'])
@check_session_validity
def upload_file():
    if 'file' not in request.files:
        flash('No file part', 'error')
        return redirect(url_for('dashboard_bp.dashboard'))
    file = request.files['file']
    if file.filename == '':
        flash('No selected file', 'error')
        return redirect(url_for('dashboard_bp.dashboard'))
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        if not os.path.exists(UPLOAD_FOLDER):
            os.makedirs(UPLOAD_FOLDER)
        file.save(os.path.join(UPLOAD_FOLDER, filename))
        flash('File successfully uploaded', 'success')
        # Here you would typically trigger the backtesting process
        # For now, we just acknowledge the upload
        return redirect(url_for('dashboard_bp.dashboard'))
    else:
        flash('Invalid file type. Please upload a CSV file.', 'error')
        return redirect(url_for('dashboard_bp.dashboard'))
