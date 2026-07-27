from fpdf import FPDF
import datetime

class MaintenanceReportPDF(FPDF):
    def header(self):
        # Company / System Header
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(30, 41, 59) # Slate Dark
        self.cell(0, 10, "INDUSTRIAL PREDICTIVE MAINTENANCE WORK ORDER", border=False, ln=True, align="C")
        self.set_font("Helvetica", "", 10)
        self.set_text_color(100, 116, 139)
        self.cell(0, 5, "Automated Diagnostic & Asset Management System", border=False, ln=True, align="C")
        self.ln(5)
        self.line(10, 28, 200, 28)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(148, 163, 184)
        self.cell(0, 10, f"Generated automatically via Enterprise ML Pipeline | Page {self.page_no()}", align="C")


def _add_recommendation(pdf: FPDF, text: str) -> None:
    """Write a wrapped bullet line using the full printable page width."""
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(pdf.epw, 5, text)


def generate_pdf_report(machine_id, fail_prob, health_index, diagnosis, rul_info, sensor_values):
    pdf = MaintenanceReportPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    
    # Metadata Block
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(51, 65, 85)
    
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    pdf.cell(95, 7, f"Machine Asset ID: {machine_id}", border=0)
    pdf.cell(95, 7, f"Report Date: {current_time}", border=0, ln=True)
    pdf.ln(3)

    # Risk Summary Header Block
    pdf.set_font("Helvetica", "B", 12)
    if fail_prob >= 0.65:
        pdf.set_fill_color(254, 226, 226) # Soft Red
        pdf.set_text_color(185, 28, 28)
        status_text = "CRITICAL ACTION REQUIRED"
    elif fail_prob >= 0.35:
        pdf.set_fill_color(254, 243, 199) # Soft Yellow
        pdf.set_text_color(180, 83, 9)
        status_text = "PREVENTIVE MAINTENANCE ADVISED"
    else:
        pdf.set_fill_color(220, 252, 231) # Soft Green
        pdf.set_text_color(21, 128, 61)
        status_text = "HEALTHY / NORMAL OPERATION"

    pdf.cell(0, 10, f" STATUS: {status_text}", border=1, ln=True, fill=True)
    pdf.ln(5)

    # Key Metrics Table
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(30, 41, 59)
    pdf.cell(0, 7, "1. Executive Summary & Diagnostic Metrics", ln=True)
    pdf.set_font("Helvetica", "", 10)
    
    pdf.cell(95, 6, f"- Failure Risk Score: {fail_prob * 100:.1f}%", ln=False)
    pdf.cell(95, 6, f"- Machine Health Index: {health_index:.1f} / 100", ln=True)
    pdf.cell(95, 6, f"- Primary Diagnosis: {diagnosis}", ln=False)
    pdf.cell(95, 6, f"- Remaining Useful Life: {rul_info['rul_minutes']} min (~{rul_info['estimated_hours']} hrs)", ln=True)
    pdf.ln(5)

    # Live Sensor Readings Table
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "2. Operational Telemetry (At Time of Audit)", ln=True)
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_fill_color(241, 245, 249)
    
    pdf.cell(95, 6, " Sensor Parameter", border=1, fill=True)
    pdf.cell(95, 6, " Recorded Telemetry Value", border=1, ln=True, fill=True)
    
    pdf.set_font("Helvetica", "", 9)
    for param, val in sensor_values.items():
        pdf.cell(95, 6, f" {param}", border=1)
        pdf.cell(95, 6, f" {val}", border=1, ln=True)
        
    pdf.ln(5)

    # Actionable Technician Recommendations
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "3. Prescriptive Technician Action Plan", ln=True)
    pdf.set_font("Helvetica", "", 9)
    
    recommendations = []
    if "Tool Wear" in diagnosis or rul_info["rul_minutes"] < 60:
        recommendations.append(
            "- Inspect spindle cutter for tip wear or fracturing. Schedule tool swap immediately."
        )
    if "Heat Dissipation" in diagnosis:
        recommendations.append(
            "- Inspect coolant pressure and nozzle clear paths. Verify ambient operating environment."
        )
    if "Power Failure" in diagnosis:
        recommendations.append(
            "- Check drive motor torque limiters and electrical current stability. Inspect gearbox load."
        )
    if "Overstrain" in diagnosis:
        recommendations.append(
            "- Reduce feed rate or rotational speed to ease mechanical torque strain on assembly."
        )
    if fail_prob < 0.35:
        recommendations.append(
            "- No immediate mechanical intervention required. Continue routine telemetry logging."
        )
    if not recommendations:
        recommendations.append(
            "- Monitor machine telemetry and schedule inspection if risk indicators continue to rise."
        )

    for recommendation in recommendations:
        _add_recommendation(pdf, recommendation)

    pdf.ln(10)
    # Signature line
    pdf.cell(95, 6, "Technician Sign-off: _______________________", ln=False)
    pdf.cell(95, 6, "Date: ___________________", ln=True)

    return bytes(pdf.output())