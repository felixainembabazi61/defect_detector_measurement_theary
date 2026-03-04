"""
DefectDetector - Main Application
Demonstrates Measurement Theory concepts in software engineering
"""

from scales import DefectMeasurement
from collector import MetricCollector
from analysis import MeasurementAnalyzer
from datetime import datetime, timedelta
import random

def run_measurement_demo():
    """
    Runs a complete demonstration of measurement theory
    """
    print("="*70)
    print("DEFECT DETECTOR - MEASUREMENT THEORY DEMONSTRATION")
    print("="*70)
    print("\nThis demo shows how different measurement scales apply to defect tracking")
    
    # Initialize components
    defect_measure = DefectMeasurement()
    collector = MetricCollector()
    
    # PART 1: Recording different scale types
    print("\n\n📝 PART 1: RECORDING MEASUREMENTS (Different Scale Types)")
    print("-" * 50)
    
    # Nominal measurements (bug types)
    defect_measure.record_nominal_measurement("BUG-001", 1)  # Syntax Error
    defect_measure.record_nominal_measurement("BUG-002", 2)  # Logic Error
    defect_measure.record_nominal_measurement("BUG-003", 1)  # Syntax Error
    defect_measure.record_nominal_measurement("BUG-004", 3)  # Runtime Error
    defect_measure.record_nominal_measurement("BUG-005", 1)  # Syntax Error
    
    # Ordinal measurements (severity)
    defect_measure.record_ordinal_measurement("BUG-001", "CRITICAL")
    defect_measure.record_ordinal_measurement("BUG-002", "HIGH")
    defect_measure.record_ordinal_measurement("BUG-003", "MEDIUM")
    defect_measure.record_ordinal_measurement("BUG-004", "HIGH")
    defect_measure.record_ordinal_measurement("BUG-005", "LOW")
    
    # Ratio measurements (LOC affected)
    defect_measure.record_ratio_measurement("BUG-001", 150)
    defect_measure.record_ratio_measurement("BUG-002", 75)
    defect_measure.record_ratio_measurement("BUG-003", 25)
    defect_measure.record_ratio_measurement("BUG-004", 200)
    defect_measure.record_ratio_measurement("BUG-005", 10)
    
    # PART 2: Direct Metrics Collection
    print("\n\n📝 PART 2: DIRECT METRICS COLLECTION")
    print("-" * 50)
    
    collector.collect_direct_metrics(
        "BUG-001",
        lines_of_code=150,
        detection_time=2.5,
        severity="CRITICAL",
        phase="testing"
    )
    
    collector.collect_direct_metrics(
        "BUG-002",
        lines_of_code=75,
        detection_time=1.0,
        severity="HIGH",
        phase="code_review"
    )
    
    collector.collect_direct_metrics(
        "BUG-003",
        lines_of_code=25,
        detection_time=0.5,
        severity="MEDIUM",
        phase="testing"
    )
    
    # PART 3: Statistical Analysis by Scale Type
    print("\n\n📝 PART 3: STATISTICAL ANALYSIS BY SCALE")
    print("-" * 50)
    
    # Extract data for analysis
    nominal_data = [m["category"] for m in defect_measure.measurements if m.get("type") == "nominal"]
    ordinal_data = [m["value"] for m in defect_measure.measurements if m.get("type") == "ordinal"]
    ratio_data = [m["value"] for m in defect_measure.measurements if m.get("type") == "ratio"]
    
    analyzer = MeasurementAnalyzer()
    
    # Analyze nominal data
    analyzer.analyze_nominal_data(nominal_data)
    
    # Analyze ordinal data
    severity_labels = {1: "LOW", 2: "MEDIUM", 3: "HIGH", 4: "CRITICAL"}
    analyzer.analyze_ordinal_data(ordinal_data, severity_labels)
    
    # Analyze ratio data
    analyzer.analyze_ratio_data(ratio_data)
    
    # PART 4: Indirect Metrics Calculation
    print("\n\n📝 PART 4: INDIRECT METRICS CALCULATION")
    print("-" * 50)
    collector.calculate_indirect_metrics()
    
    # PART 5: Measurement Theory Summary
    print("\n\n📝 PART 5: MEASUREMENT THEORY SUMMARY")
    print("-" * 50)
    print("""
    MEASUREMENT SCALES IN SOFTWARE ENGINEERING:
    
    1. NOMINAL SCALE (Categories)
       • Bug Types, Module Names, Developer IDs
       • Operations: =, ≠
       • Statistics: Mode, Frequency
    
    2. ORDINAL SCALE (Order)
       • Bug Severity (LOW < MEDIUM < HIGH)
       • Priority Levels, Test Results (Pass/Fail)
       • Operations: =, ≠, <, >
       • Statistics: Median, Percentiles
    
    3. INTERVAL SCALE (Equal intervals)
       • Temperature, Calendar Dates
       • Operations: +, -
       • Statistics: Mean, Standard Deviation
    
    4. RATIO SCALE (True zero)
       • Lines of Code, Time Spent, Bug Count
       • Operations: +, -, ×, ÷
       • Statistics: All mathematical operations
    
    DIRECT vs INDIRECT METRICS:
    
    • Direct: Measured directly (LOC, Bugs found)
    • Indirect: Derived from direct metrics (Defect Density)
    """)

if __name__ == "__main__":
    run_measurement_demo()