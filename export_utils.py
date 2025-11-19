"""
Export utilities for generating reports
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import csv
from datetime import datetime
import config
import logging

logger = logging.getLogger(__name__)


class ExportManager:
    """Manager for exporting detection results"""

    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()

    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor(config.THEME_COLOR),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))

        self.styles.add(ParagraphStyle(
            name='CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor(config.THEME_COLOR),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))

        self.styles.add(ParagraphStyle(
            name='CustomBody',
            parent=self.styles['BodyText'],
            fontSize=12,
            spaceAfter=12,
            alignment=TA_LEFT
        ))

    def export_single_detection_pdf(self, filename, image_path, result):
        """Export a single detection result to PDF"""
        try:
            doc = SimpleDocTemplate(filename, pagesize=letter)
            story = []

            # Title
            title = Paragraph(f"{config.APP_NAME}<br/>Detection Report", self.styles['CustomTitle'])
            story.append(title)
            story.append(Spacer(1, 0.2 * inch))

            # Report info
            report_info = f"""
            <b>Report Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>
            <b>Image File:</b> {image_path.split('/')[-1]}
            """
            story.append(Paragraph(report_info, self.styles['CustomBody']))
            story.append(Spacer(1, 0.3 * inch))

            # Add image
            try:
                img = Image(image_path, width=4*inch, height=3*inch)
                img.hAlign = 'CENTER'
                story.append(img)
                story.append(Spacer(1, 0.3 * inch))
            except Exception as e:
                logger.warning(f"Could not add image to PDF: {e}")

            # Detection Results
            story.append(Paragraph("Detection Results", self.styles['CustomHeading']))

            disease_name = result.get('disease', 'Unknown').replace('___', ' - ').replace('_', ' ')
            confidence = result.get('confidence', 0) * 100
            crop_type = result.get('crop_type', 'Unknown')
            severity = result.get('severity', 'Unknown')

            results_data = [
                ['Disease Detected:', disease_name],
                ['Confidence Level:', f'{confidence:.2f}%'],
                ['Crop Type:', crop_type],
                ['Severity:', severity]
            ]

            results_table = Table(results_data, colWidths=[2*inch, 4*inch])
            results_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E8F5E9')),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, -1), 12),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
                ('TOPPADDING', (0, 0), (-1, -1), 12),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey)
            ]))

            story.append(results_table)
            story.append(Spacer(1, 0.3 * inch))

            # Description
            if 'description' in result:
                story.append(Paragraph("Description", self.styles['CustomHeading']))
                story.append(Paragraph(result['description'], self.styles['CustomBody']))
                story.append(Spacer(1, 0.2 * inch))

            # Treatment
            if 'treatment' in result:
                story.append(Paragraph("Recommended Treatment", self.styles['CustomHeading']))
                story.append(Paragraph(result['treatment'], self.styles['CustomBody']))
                story.append(Spacer(1, 0.3 * inch))

            # Top Predictions
            if 'top5' in result:
                story.append(Paragraph("Top 5 Predictions", self.styles['CustomHeading']))

                pred_data = [['Rank', 'Disease', 'Confidence']]
                for i, pred in enumerate(result['top5'][:5], 1):
                    disease = pred['disease'].replace('___', ' - ').replace('_', ' ')
                    conf = f"{pred['confidence'] * 100:.2f}%"
                    pred_data.append([str(i), disease, conf])

                pred_table = Table(pred_data, colWidths=[0.7*inch, 4*inch, 1.3*inch])
                pred_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(config.THEME_COLOR)),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
                    ('TOPPADDING', (0, 0), (-1, -1), 10),
                    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F5F5F5')])
                ]))

                story.append(pred_table)

            # Footer
            story.append(Spacer(1, 0.5 * inch))
            footer_text = f"""
            <i>This report was automatically generated by {config.APP_NAME} v{config.APP_VERSION}</i><br/>
            <i>© 2024 {config.APP_AUTHOR}. All rights reserved.</i>
            """
            footer = Paragraph(footer_text, self.styles['CustomBody'])
            footer.hAlign = 'CENTER'
            story.append(footer)

            # Build PDF
            doc.build(story)
            logger.info(f"PDF report generated: {filename}")

        except Exception as e:
            logger.error(f"Error generating PDF: {e}")
            raise

    def export_history_csv(self, filename, detections):
        """Export detection history to CSV"""
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'ID',
                    'Date & Time',
                    'Image Name',
                    'Disease Detected',
                    'Confidence (%)',
                    'Crop Type',
                    'Severity',
                    'Notes'
                ]

                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()

                for detection in detections:
                    writer.writerow({
                        'ID': detection.id,
                        'Date & Time': detection.timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                        'Image Name': detection.image_name,
                        'Disease Detected': detection.detected_disease.replace('___', ' - ').replace('_', ' '),
                        'Confidence (%)': f"{detection.confidence * 100:.2f}",
                        'Crop Type': detection.crop_type,
                        'Severity': detection.severity,
                        'Notes': detection.notes or ''
                    })

            logger.info(f"CSV export generated: {filename}")

        except Exception as e:
            logger.error(f"Error generating CSV: {e}")
            raise

    def export_statistics_pdf(self, filename, statistics):
        """Export detection statistics to PDF"""
        try:
            doc = SimpleDocTemplate(filename, pagesize=letter)
            story = []

            # Title
            title = Paragraph(f"{config.APP_NAME}<br/>Statistics Report", self.styles['CustomTitle'])
            story.append(title)
            story.append(Spacer(1, 0.2 * inch))

            # Report info
            report_info = f"""
            <b>Report Generated:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>
            <b>Total Detections:</b> {statistics.get('total', 0)}
            """
            story.append(Paragraph(report_info, self.styles['CustomBody']))
            story.append(Spacer(1, 0.3 * inch))

            # Disease distribution
            if 'disease_distribution' in statistics:
                story.append(Paragraph("Disease Distribution", self.styles['CustomHeading']))

                disease_data = [['Disease', 'Count']]
                for disease, count in statistics['disease_distribution'].items():
                    disease_name = disease.replace('___', ' - ').replace('_', ' ')
                    disease_data.append([disease_name, str(count)])

                disease_table = Table(disease_data, colWidths=[4.5*inch, 1.5*inch])
                disease_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor(config.THEME_COLOR)),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 11),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
                    ('TOPPADDING', (0, 0), (-1, -1), 10),
                    ('GRID', (0, 0), (-1, -1), 1, colors.grey),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F5F5F5')])
                ]))

                story.append(disease_table)

            doc.build(story)
            logger.info(f"Statistics PDF generated: {filename}")

        except Exception as e:
            logger.error(f"Error generating statistics PDF: {e}")
            raise
