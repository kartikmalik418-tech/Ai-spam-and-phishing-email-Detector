
import os
import sys
import io
import json
import re
import threading
import webbrowser

from http.server import HTTPServer, BaseHTTPRequestHandler
from contextlib import redirect_stdout

# =====================================================
# MAILSENTRY-AI CONFIGURATION
# =====================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODULES_DIR = os.path.join(BASE_DIR, "modules")

os.chdir(BASE_DIR)
sys.path.insert(0, MODULES_DIR)

HOST = "127.0.0.1"
PORT = 8000

print("Loading MailSentry-AI...")


# =====================================================
# HTML + CSS + JAVASCRIPT FRONTEND
# =====================================================

HTML = r"""
<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>MailSentry-AI | Email Security</title>

<style>

/* =====================================
   GLOBAL
===================================== */

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: Arial, sans-serif;
    background: #101820;
    color: white;
    min-height: 100vh;
}

.container {
    max-width: 1100px;
    margin: auto;
    padding: 35px 25px;
}

/* =====================================
   HEADER
===================================== */

header {
    text-align: center;
    margin-bottom: 35px;
}

header h1 {
    color: #00d6a3;
    font-size: 38px;
    letter-spacing: 1px;
    margin-bottom: 10px;
}

header p {
    color: #aab8c5;
    font-size: 15px;
}

.header-status {
    display: inline-block;
    margin-top: 15px;
    padding: 7px 14px;
    border-radius: 30px;
    background: #123c35;
    color: #00d6a3;
    font-size: 12px;
}

/* =====================================
   PANELS
===================================== */

.panel {
    background: #1d2b38;
    padding: 25px;
    border-radius: 14px;
    border: 1px solid #344657;
    margin-bottom: 24px;
}

.panel h2 {
    font-size: 19px;
    margin-bottom: 22px;
}

/* =====================================
   INPUTS
===================================== */

label {
    display: block;
    margin-bottom: 10px;
    font-weight: bold;
    color: #e7edf2;
}

input,
textarea {
    width: 100%;
    padding: 15px;
    border: 1px solid #405568;
    border-radius: 8px;
    background: #f7fafc;
    color: #17212b;
    font-size: 15px;
    outline: none;
    margin-bottom: 22px;
}

input:focus,
textarea:focus {
    border-color: #00a884;
    box-shadow: 0 0 0 2px #00a88433;
}

textarea {
    min-height: 210px;
    resize: vertical;
    font-family: Arial, sans-serif;
}

/* =====================================
   BUTTON
===================================== */



button {
    width: 100%;
    padding: 17px;
    background: linear-gradient(135deg, #398CFF, #2860D8);
    color: #FFFFFF;
    border: 1px solid #579EFF;
    border-radius: 10px;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 1.2px;
    cursor: pointer;
    box-shadow: 0 5px 18px rgba(57, 140, 255, 0.20);
    transition: all 0.25s ease;
}

button:hover {
    background: linear-gradient(135deg, #5AA2FF, #3478EC);
    box-shadow: 0 7px 25px rgba(57, 140, 255, 0.35);
    transform: translateY(-2px);
}

button:active {
    transform: scale(0.98);
}

button:disabled {
    opacity: 0.6;
    cursor: wait;
    transform: none;
}


/* =====================================
   STATUS
===================================== */

.status {
    text-align: center;
    color: #00d6a3;
    margin-top: 18px;
    font-size: 14px;
}

/* =====================================
   DASHBOARD
===================================== */

.dashboard {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
    margin-bottom: 25px;
}

.metric-card {
    background: #111d27;
    border: 1px solid #344657;
    border-radius: 12px;
    padding: 22px;
    min-height: 135px;
}

.metric-title {
    color: #aab8c5;
    font-size: 12px;
    font-weight: bold;
    letter-spacing: 1px;
    margin-bottom: 15px;
}

.metric-value {
    font-size: 25px;
    font-weight: bold;
    color: #00d6a3;
    overflow-wrap: anywhere;
}

.metric-description {
    color: #8799a9;
    font-size: 12px;
    margin-top: 10px;
}

/* =====================================
   RISK METER
===================================== */

.risk-track {
    width: 100%;
    height: 13px;
    background: #344657;
    border-radius: 20px;
    overflow: hidden;
    margin-top: 16px;
}

.risk-fill {
    height: 100%;
    width: 0%;
    background: #00d6a3;
    border-radius: 20px;
    transition: width 0.6s ease;
}

.risk-level {
    margin-top: 13px;
    font-size: 14px;
    font-weight: bold;
    color: #00d6a3;
}

/* =====================================
   REPORT
===================================== */

.report {
    background: #111d27;
    border: 1px solid #344657;
    border-radius: 10px;
    padding: 22px;
    min-height: 180px;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
    color: #00e6a8;
    font-family: monospace;
    font-size: 13px;
    line-height: 1.8;
    overflow-x: auto;
}

.report-heading {
    color: #ffffff;
    font-size: 18px;
    margin-bottom: 18px;
}

/* =====================================
   FOOTER
===================================== */

footer {
    text-align: center;
    color: #718394;
    font-size: 12px;
    padding: 20px;
}

/* =====================================
   RESPONSIVE
===================================== */

[hidden] {
    display: none !important;
}

@media(max-width: 650px) {

    .dashboard {
        grid-template-columns: 1fr;
    }

    header h1 {
        font-size: 29px;
    }

    .container {
        padding: 20px 14px;
    }

    .panel {
        padding: 18px;
    }

}

</style>

</head>

<body>

<div class="container">

    <!-- HEADER -->

    <header>

        <h1>MAILSENTRY-AI</h1>

        <p>
            AI-Powered Spam & Phishing Email Detector
        </p>

        <div class="header-status">
            ● LOCAL SECURITY ENGINE
        </div>

    </header>


    <!-- EMAIL INPUT -->

    <section class="panel">

        <h2>EMAIL SECURITY SCANNER</h2>

        <label for="sender">
            Sender Email Address
        </label>

        <input
            type="email"
            id="sender"
            placeholder="example@gmail.com"
        >

        <label for="email">
            Email Content
        </label>

        <textarea
            id="email"
            placeholder="Paste the complete email content here..."
        ></textarea>

        <button id="analyzeBtn" onclick="analyzeEmail()">
            SCAN EMAIL
        </button>

        <div class="status" id="status">
            Ready to scan emails.
        </div>

    </section>


    <!-- SECURITY DASHBOARD -->

    <section class="panel">

        <h2>SECURITY DASHBOARD</h2>

        <div class="dashboard" id="dashboard" hidden>

            <!-- AI CLASSIFICATION -->

            <div class="metric-card">

                <div class="metric-title">
                    AI CLASSIFICATION
                </div>

                <div
                    class="metric-value"
                    id="classification"
                >
                    WAITING
                </div>

                <div class="metric-description">
                    Machine learning prediction
                </div>

            </div>


            <!-- RISK SCORE -->

            <div class="metric-card">

                <div class="metric-title">
                    EMAIL RISK SCORE
                </div>

                <div
                    class="metric-value"
                    id="riskValue"
                >
                    --/100
                </div>

                <div class="risk-track">

                    <div
                        class="risk-fill"
                        id="riskFill"
                    ></div>

                </div>

                <div
                    class="risk-level"
                    id="riskLevel"
                >
                    WAITING
                </div>

            </div>


            <!-- URL COUNT -->

            <div class="metric-card">

                <div class="metric-title">
                    URLS DETECTED
                </div>

                <div
                    class="metric-value"
                    id="urlCount"
                >
                    --
                </div>

                <div class="metric-description">
                    URLs found in email content
                </div>

            </div>


            <!-- URL WARNINGS -->

            <div class="metric-card">

                <div class="metric-title">
                    URL SECURITY WARNINGS
                </div>

                <div
                    class="metric-value"
                    id="urlWarnings"
                >
                    --
                </div>

                <div class="metric-description">
                    URLs flagged by the security engine
                </div>

            </div>

        </div>

        <div id="dashboardPlaceholder" class="metric-description">
            Your security metrics will appear after email analysis.
        </div>

    </section>


    <!-- SECURITY REPORT -->

    <section class="panel">

        <div class="report-heading">
            SECURITY ANALYSIS REPORT
        </div>

        <div class="report" id="report">Your security report will appear here...</div>

    </section>


    <!-- FOOTER -->

    <footer>
        MailSentry-AI | AI-Powered Email Protection
        <br><br>
        Local Analysis Environment
    </footer>

</div>


<!-- =====================================
     JAVASCRIPT
===================================== -->

<script>

async function analyzeEmail() {

    const sender = document.getElementById("sender").value.trim();

    const email = document.getElementById("email").value.trim();

    const button = document.getElementById("analyzeBtn");

    const status = document.getElementById("status");

    const report = document.getElementById("report");

    const dashboard = document.getElementById("dashboard");

    const placeholder = document.getElementById("dashboardPlaceholder");


    // VALIDATION

    if (!sender || !email) {

        alert("Please enter sender address and email content.");

        return;

    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(sender)) {

        alert("Please enter a valid sender email address.");

        return;

    }


    // LOADING STATE

    button.disabled = true;

    button.textContent = "ANALYZING EMAIL...";

    status.textContent = "Scanning email security...";

    report.textContent = "AI analysis in progress. Please wait...";

    dashboard.hidden = true;

    placeholder.hidden = false;


    try {

        // SEND EMAIL TO PYTHON SERVER

        const response = await fetch("/analyze", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                sender: sender,

                email: email

            })

        });


        const data = await response.json();


        if (!response.ok) {

            throw new Error(data.error || "Analysis failed.");

        }


        // DISPLAY FULL REPORT

        report.textContent = data.report;


        // EXTRACT AI CLASSIFICATION

        const labelMatch = data.report.match(
            /Predicted Label:\s*([01])/i
        );


        // EXTRACT RISK SCORE

        const scoreMatch = data.report.match(
            /Risk Score:\s*(\d+)\s*\/\s*100/i
        );


        // EXTRACT RISK LEVEL

        const levelMatch = data.report.match(
            /Risk Level:\s*([^\r\n]+)/i
        );


        // EXTRACT URL COUNT

        const urlMatch = data.report.match(
            /URLs Found:\s*(\d+)/i
        );


        // EXTRACT URL WARNINGS

        const warningMatch = data.report.match(
            /URLs With Warnings:\s*(\d+)/i
        );


        // CHECK REQUIRED METRICS

        if (!labelMatch || !scoreMatch || !levelMatch) {

            throw new Error(
                "Report generated, but required dashboard metrics could not be extracted. Check the report format."
            );

        }


        const label = Number(labelMatch[1]);

        const score = Math.min(
            100,
            Math.max(0, Number(scoreMatch[1]))
        );

        const level = levelMatch[1].trim().toUpperCase();


        // CLASSIFICATION CARD

        const classification =
            document.getElementById("classification");

        classification.textContent =
            label === 1 ? "SUSPICIOUS" : "NORMAL";

        classification.style.color =
            label === 1 ? "#ff6262" : "#00d6a3";


        // RISK SCORE CARD

        document.getElementById("riskValue").textContent =
            score + "/100";


        document.getElementById("riskLevel").textContent =
            level;


        // RISK METER

        const fill = document.getElementById("riskFill");

        fill.style.width = score + "%";


        if (level.includes("HIGH")) {

            fill.style.background = "#ff4d4d";

            document.getElementById("riskLevel").style.color =
                "#ff6262";

        } else if (level.includes("MEDIUM")) {

            fill.style.background = "#ffb020";

            document.getElementById("riskLevel").style.color =
                "#ffb020";

        } else if (level.includes("LOW")) {

            fill.style.background = "#00d6a3";

            document.getElementById("riskLevel").style.color =
                "#00d6a3";

        } else {

            fill.style.background = "#8b9aaa";

        }


        // URL METRICS

        document.getElementById("urlCount").textContent =
            urlMatch ? urlMatch[1] : "N/A";

        document.getElementById("urlWarnings").textContent =
            warningMatch ? warningMatch[1] : "N/A";


        // SHOW DASHBOARD

        dashboard.hidden = false;

        placeholder.hidden = true;


        status.textContent =
            "Analysis completed successfully.";


    } catch (error) {

        report.textContent =
            "ERROR: " + error.message;

        status.textContent =
            "Analysis failed.";

    } finally {

        button.disabled = false;

        button.textContent = "ANALYZE EMAIL";

    }

}

</script>

</body>
</html>
"""


# =====================================================
# PYTHON HTTP SERVER
# =====================================================

class MailSentryHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):

        response = json.dumps(data).encode("utf-8")

        self.send_response(status)

        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(response))
        )

        self.send_header(
            "Cache-Control",
            "no-store"
        )

        self.end_headers()

        self.wfile.write(response)


    # ================================================
    # HOME PAGE
    # ================================================

    def do_GET(self):

        if self.path != "/":

            self.send_error(404)

            return

        response = HTML.encode("utf-8")

        self.send_response(200)

        self.send_header(
            "Content-Type",
            "text/html; charset=utf-8"
        )

        self.send_header(
            "Content-Length",
            str(len(response))
        )

        self.send_header(
            "Cache-Control",
            "no-store"
        )

        self.end_headers()

        self.wfile.write(response)


    # ================================================
    # AI EMAIL ANALYSIS
    # ================================================

    def do_POST(self):

        if self.path != "/analyze":

            self.send_json(
                {"error": "Endpoint not found."},
                404
            )

            return

        try:

            # READ REQUEST

            length = int(
                self.headers.get("Content-Length", 0)
            )

            if length <= 0 or length > 1_000_000:

                self.send_json(
                    {"error": "Invalid request size."},
                    400
                )

                return


            raw_data = self.rfile.read(length)

            payload = json.loads(
                raw_data.decode("utf-8")
            )


            sender = str(
                payload.get("sender", "")
            ).strip()

            email = str(
                payload.get("email", "")
            ).strip()


            # VALIDATION

            if not sender or not email:

                self.send_json(
                    {"error": "Sender and email content are required."},
                    400
                )

                return


            if len(sender) > 320:

                self.send_json(
                    {"error": "Sender address is too long."},
                    400
                )

                return


            # LOAD EXISTING SECURITY ENGINE

            from security_engine import analyze_email


            # CAPTURE SECURITY REPORT

            output = io.StringIO()

            with redirect_stdout(output):

                result = analyze_email(email, sender)


            report = output.getvalue()


            # USE RETURN VALUE ONLY IF NO REPORT WAS PRINTED

            if not report.strip() and result is not None:

                report = str(result)


            if not report.strip():

                report = (
                    "Analysis completed, but the security engine "
                    "did not return a report."
                )


            # SEND REPORT TO FRONTEND

            self.send_json({

                "success": True,

                "report": report

            })


            print(
                f"[SUCCESS] Analyzed email from: {sender}",
                flush=True
            )


        except Exception as error:

            print(
                "[ANALYSIS ERROR]",
                repr(error),
                flush=True
            )

            self.send_json({

                "success": False,

                "error": str(error)

            }, 500)


    # ================================================
    # SERVER LOGGING
    # ================================================

    def log_message(self, format, *args):

        print(
            "[SERVER]",
            format % args,
            flush=True
        )


# =====================================================
# START MAILSENTRY-AI
# =====================================================

if __name__ == "__main__":

    print("\n" + "=" * 55)

    print("          MAILSENTRY-AI WEB SECURITY")

    print("=" * 55)


    try:

        server = HTTPServer(
            (HOST, PORT),
            MailSentryHandler
        )

    except OSError as error:

        print("\nSERVER START ERROR:", error)

        print(
            "Port 8000 may already be in use. "
            "Stop the previous server and try again."
        )

        sys.exit(1)


    print("\nSERVER STATUS: RUNNING")

    print(
        f"LOCAL ADDRESS: http://{HOST}:{PORT}"
    )

    print("\nPress CTRL+C to stop the server.")

    print("=" * 55)


    threading.Timer(

        1.0,

        lambda: webbrowser.open(
            f"http://{HOST}:{PORT}"
        )

    ).start()


    try:

        server.serve_forever()


    except KeyboardInterrupt:

        print("\nStopping MailSentry-AI...")


    finally:

        server.server_close()

        print("Server stopped successfully.")
