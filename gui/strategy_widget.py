from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QLabel, QTextEdit, 
    QPushButton, QComboBox, QProgressBar, QTableWidget, QTableWidgetItem
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QColor


class StrategyWidget(QWidget):
    def __init__(self, year, component):
        super().__init__()
        self.year = year
        self.component = component
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Header with year and component
        header_layout = QHBoxLayout()
        
        title = QLabel(f"{self.year} Strategy - {self.component.replace('_', ' ')}")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setStyleSheet("color: #01411C;")
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Pakistani flag indicator
        flag_label = QLabel("🇵🇰")
        flag_label.setStyleSheet("font-size: 24px;")
        header_layout.addWidget(flag_label)
        
        layout.addLayout(header_layout)
        
        # Add content based on component type
        if self.component == "Overview":
            self.create_overview_content(layout)
        elif self.component == "Market_Analysis":
            self.create_market_analysis_content(layout)
        elif self.component == "Export_Goals":
            self.create_export_goals_content(layout)
        elif self.component == "Multiplier_Development":
            self.create_multiplier_content(layout)
        elif self.component == "KPI_Tracking":
            self.create_kpi_content(layout)
        else:
            self.create_generic_content(layout)
            
        self.setLayout(layout)
        
    def create_overview_content(self, layout):
        # Overview content
        overview_text = QTextEdit()
        overview_text.setReadOnly(True)
        overview_text.setStyleSheet("""
            QTextEdit {
                border: 1px solid #01411C;
                border-radius: 5px;
                padding: 10px;
                background-color: #f8fff8;
            }
        """)
        
        content = f"""
        <h2>{self.year} Strategic Overview</h2>
        <p>This year's strategy focuses on expanding Pakistan's export capabilities and reaching the ambitious target 
        of 2.3 Billion USD in exports. The approach combines market diversification, product innovation, 
        and strategic partnerships to achieve sustainable growth.</p>
        
        <h3>Key Objectives:</h3>
        <ul>
            <li>Increase export volume by 15% compared to the previous year</li>
            <li>Expand to 5 new international markets</li>
            <li>Develop 3 new export product categories</li>
            <li>Establish strategic partnerships with international distributors</li>
            <li>Improve product quality certifications</li>
        </ul>
        
        <h3>Priorities:</h3>
        <ol>
            <li>Textile and apparel sector development</li>
            <li>Engineering goods export enhancement</li>
            <li>Agricultural products value addition</li>
            <li>IT and software services promotion</li>
            <li>Handicrafts and leather goods positioning</li>
        </ol>
        """
        
        overview_text.setHtml(content)
        layout.addWidget(overview_text)
        
        # Progress tracker
        progress_layout = QHBoxLayout()
        progress_layout.addWidget(QLabel("Overall Progress:"))
        progress_bar = QProgressBar()
        progress_bar.setValue(45)  # Sample progress
        progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #01411C;
                border-radius: 5px;
                text-align: center;
            }
            QProgressBar::chunk {
                background-color: #32CD32;
            }
        """)
        progress_layout.addWidget(progress_bar)
        layout.addLayout(progress_layout)
        
    def create_market_analysis_content(self, layout):
        # Market analysis content
        analysis_text = QTextEdit()
        analysis_text.setReadOnly(True)
        analysis_text.setStyleSheet("""
            QTextEdit {
                border: 1px solid #01411C;
                border-radius: 5px;
                padding: 10px;
                background-color: #f8fff8;
            }
        """)
        
        content = f"""
        <h2>{self.year} Market Analysis</h2>
        <p>Detailed analysis of target markets for export expansion during {self.year}.</p>
        
        <h3>Primary Markets:</h3>
        <ul>
            <li><b>United States:</b> Focus on textiles, sports goods, and surgical instruments</li>
            <li><b>European Union:</b> Emphasis on leather goods, cotton yarn, and rice</li>
            <li><b>China:</b> Engineering goods and mineral products</li>
            <li><b>United Arab Emirates:</b> Re-export hub for Middle East and African markets</li>
        </ul>
        
        <h3>Emerging Markets:</h3>
        <ul>
            <li><b>Africa:</b> Agricultural machinery and pharmaceutical products</li>
            <li><b>South America:</b> Textiles and processed foods</li>
            <li><b>Central Asia:</b> Construction materials and engineering goods</li>
        </ul>
        
        <h3>Market Opportunities:</h3>
        <p>Identification of new trade agreements and preferential market access schemes that 
        Pakistan can leverage to increase exports in {self.year}.</p>
        """
        
        analysis_text.setHtml(content)
        layout.addWidget(analysis_text)
        
    def create_export_goals_content(self, layout):
        # Export goals content
        goals_text = QTextEdit()
        goals_text.setReadOnly(True)
        goals_text.setStyleSheet("""
            QTextEdit {
                border: 1px solid #01411C;
                border-radius: 5px;
                padding: 10px;
                background-color: #f8fff8;
            }
        """)
        
        content = f"""
        <h2>{self.year} Export Goals</h2>
        <p>Specific measurable targets for export enhancement in {self.year}.</p>
        
        <h3>Financial Targets:</h3>
        <ul>
            <li>Total Export Target: $2.3 Billion USD</li>
            <li>Growth Rate: 15% over previous year</li>
            <li>New Market Revenue: 10% of total exports</li>
        </ul>
        
        <h3>Sector-Specific Goals:</h3>
        <table border="1" cellpadding="5" cellspacing="0" style="border-collapse: collapse;">
            <tr>
                <th>Sector</th>
                <th>Target (Million USD)</th>
                <th>Growth (%)</th>
            </tr>
            <tr>
                <td>Textiles</td>
                <td>800</td>
                <td>+12%</td>
            </tr>
            <tr>
                <td>Leather & Goods</td>
                <td>300</td>
                <td>+18%</td>
            </tr>
            <tr>
                <td>Engineering Goods</td>
                <td>450</td>
                <td>+20%</td>
            </tr>
            <tr>
                <td>Agricultural Products</td>
                <td>350</td>
                <td>+10%</td>
            </tr>
            <tr>
                <td>Chemicals & Pharmaceuticals</td>
                <td>200</td>
                <td>+25%</td>
            </tr>
            <tr>
                <td>Others</td>
                <td>200</td>
                <td>+15%</td>
            </tr>
        </table>
        """
        
        goals_text.setHtml(content)
        layout.addWidget(goals_text)
        
    def create_multiplier_content(self, layout):
        # Multiplier development content
        multiplier_text = QTextEdit()
        multiplier_text.setReadOnly(True)
        multiplier_text.setStyleSheet("""
            QTextEdit {
                border: 1px solid #01411C;
                border-radius: 5px;
                padding: 10px;
                background-color: #f8fff8;
            }
        """)
        
        content = f"""
        <h2>{self.year} Multiplier Development Strategy</h2>
        <p>Strategies to develop multiplication factors for export growth in {self.year}.</p>
        
        <h3>Technology Multipliers:</h3>
        <ul>
            <li><b>E-commerce Platforms:</b> Developing digital marketplaces to connect exporters with international buyers</li>
            <li><b>Automation in Manufacturing:</b> Implementing Industry 4.0 technologies to improve productivity</li>
            <li><b>Blockchain for Trade Documentation:</b> Streamlining customs procedures and reducing transaction times</li>
        </ul>
        
        <h3>Partnership Multipliers:</h3>
        <ul>
            <li><b>Trade Promotion Organizations:</b> Collaborating with international trade bodies for market access</li>
            <li><b>Export Promotion Bureaus:</b> Strengthening regional export promotion initiatives</li>
            <li><b>Industry Associations:</b> Leveraging collective bargaining power for better deals</li>
        </ul>
        
        <h3>Capacity Building Multipliers:</h3>
        <ul>
            <li><b>Exporter Training Programs:</b> Developing skills in international trade regulations and practices</li>
            <li><b>Quality Certification Support:</b> Assisting SMEs in obtaining international quality standards</li>
            <li><b>Financial Assistance Schemes:</b> Providing low-interest loans for export-oriented businesses</li>
        </ul>
        
        <h3>Expected Impact:</h3>
        <p>These multipliers are projected to increase overall export efficiency by 25% and reduce costs by 15%.</p>
        """
        
        multiplier_text.setHtml(content)
        layout.addWidget(multiplier_text)
        
    def create_kpi_content(self, layout):
        # KPI tracking content
        kpi_text = QTextEdit()
        kpi_text.setReadOnly(True)
        kpi_text.setStyleSheet("""
            QTextEdit {
                border: 1px solid #01411C;
                border-radius: 5px;
                padding: 10px;
                background-color: #f8fff8;
            }
        """)
        
        content = f"""
        <h2>{self.year} KPI Tracking Dashboard</h2>
        <p>Key Performance Indicators for monitoring export performance in {self.year}.</p>
        
        <h3>Financial KPIs:</h3>
        <table border="1" cellpadding="5" cellspacing="0" style="border-collapse: collapse; width: 100%;">
            <tr>
                <th>KPI</th>
                <th>Target</th>
                <th>Current</th>
                <th>Status</th>
            </tr>
            <tr>
                <td>Total Exports</td>
                <td>$2.3B</td>
                <td>$1.2B</td>
                <td style="color: orange;">🟡 52% Achieved</td>
            </tr>
            <tr>
                <td>Export Growth Rate</td>
                <td>15%</td>
                <td>12%</td>
                <td style="color: orange;">🟡 On Track</td>
            </tr>
            <tr>
                <td>New Market Penetration</td>
                <td>5 Markets</td>
                <td>3 Markets</td>
                <td style="color: orange;">🟡 In Progress</td>
            </tr>
        </table>
        
        <h3>Operational KPIs:</h3>
        <table border="1" cellpadding="5" cellspacing="0" style="border-collapse: collapse; width: 100%; margin-top: 10px;">
            <tr>
                <th>KPI</th>
                <th>Target</th>
                <th>Current</th>
                <th>Status</th>
            </tr>
            <tr>
                <td>Exporter Registrations</td>
                <td>1,000</td>
                <td>650</td>
                <td style="color: green;">🟢 Good Progress</td>
            </tr>
            <tr>
                <td>Trade Delegation Visits</td>
                <td>20</td>
                <td>12</td>
                <td style="color: orange;">🟡 On Track</td>
            </tr>
            <tr>
                <td>Export Facilitation Centers</td>
                <td>15</td>
                <td>9</td>
                <td style="color: red;">🔴 Behind Schedule</td>
            </tr>
        </table>
        """
        
        kpi_text.setHtml(content)
        layout.addWidget(kpi_text)
        
    def create_generic_content(self, layout):
        # Generic content for other components
        generic_text = QTextEdit()
        generic_text.setReadOnly(True)
        generic_text.setStyleSheet("""
            QTextEdit {
                border: 1px solid #01411C;
                border-radius: 5px;
                padding: 10px;
                background-color: #f8fff8;
            }
        """)
        
        content = f"""
        <h2>{self.year} {self.component.replace('_', ' ')}</h2>
        <p>Detailed information about the {self.component.lower().replace('_', ' ')} for {self.year}.</p>
        
        <p>This section contains specific strategies, goals, and implementation plans for this component.</p>
        
        <h3>Key Elements:</h3>
        <ul>
            <li>Strategic objectives for this area</li>
            <li>Implementation timeline</li>
            <li>Resource allocation</li>
            <li>Performance metrics</li>
            <li>Risk assessment and mitigation</li>
        </ul>
        """
        
        generic_text.setHtml(content)
        layout.addWidget(generic_text)