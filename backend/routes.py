from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

import os

from scanner import scan_file
from feature_extractor import extract_features
from ml_model import predict_malware
from report_generator import generate_report


UPLOAD_FOLDER = 'uploads'


def configure_routes(app):


    @app.route('/')

    def home():

        return render_template(
            'index.html'
        )


    @app.route('/upload')

    def upload_page():

        return render_template(
            'upload.html'
        )


    @app.route('/scan', methods=['POST'])

    def scan():

        file = request.files['file']


        if file:

            filepath = os.path.join(
                UPLOAD_FOLDER,
                file.filename
            )


            file.save(filepath)


            # Signature Scan

            signature_result = scan_file(
                filepath
            )
           # Extract Features

            features = extract_features(
                filepath
            )


            # ML Prediction

            prediction = predict_malware(
                features
            )

        


            # Generate Report

            report = generate_report(

                file.filename,

                signature_result,

                prediction

            )


            return render_template(

                'report.html',

                report=report

            )


        return redirect(
            url_for('upload_page')
        )