from datetime import datetime
import os


REPORT_FOLDER = 'reports'


def generate_report(

    filename,

    signature_result,

    prediction

):

    # Current time

    current_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


    # Report filename

    report_filename = (

        filename + "_report.txt"

    )


    # Full path

    report_path = os.path.join(

        REPORT_FOLDER,

        report_filename

    )


    # Report content

    report_content = f"""

========== MALWARE SCAN REPORT ==========

Scan Time:
{current_time}

-----------------------------------------

File Name:
{filename}

-----------------------------------------

Signature Detection:
{signature_result['result']}

-----------------------------------------

File Hash:
{signature_result['hash']}

-----------------------------------------

Machine Learning Prediction:
{prediction}

=========================================

"""


    # Save report

    with open(report_path, 'w') as file:

        file.write(report_content)


    # Return report data

    return {

        "filename": filename,

        "signature_scan": signature_result,

        "ml_prediction": prediction,

        "report_path": report_path

    }