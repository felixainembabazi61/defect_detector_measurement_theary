"""
Measurement Theory - Scale Types Implementation
This module demonstrates the four scales of measurement in software engineering.
"""

from enum import Enum
from datetime import datetime
from typing import Dict, List, Any
import statistics

class MeasurementScale:
    """Base class demonstrating different measurement scales"""
    
    class ScaleType(Enum):
        NOMINAL = "Nominal"      # Categories, no order (e.g., bug type)
        ORDINAL = "Ordinal"      # Ordered categories (e.g., severity)
        INTERVAL = "Interval"    # Equal intervals, no true zero (e.g., date)
        RATIO = "Ratio"          # Has true zero (e.g., lines of code)

class DefectMeasurement(MeasurementScale):
    """
    Concrete implementation of defect measurements using different scales
    """
    
    def __init__(self):
        # NOMINAL SCALE: Bug categories (names only, no order)
        self.bug_categories = {
            1: "Syntax Error",
            2: "Logic Error", 
            3: "Runtime Error",
            4: "Performance Issue",
            5: "Security Vulnerability"
        }
        
        # ORDINAL SCALE: Severity levels (ordered but intervals not equal)
        self.severity_levels = {
            "LOW": 1,
            "MEDIUM": 2, 
            "HIGH": 3,
            "CRITICAL": 4
        }
        
        # Measurements storage
        self.measurements: List[Dict[str, Any]] = []
    
    def record_nominal_measurement(self, bug_id: str, category_code: int) -> Dict:
        """
        NOMINAL SCALE: Bug category - categories are mutually exclusive
        Statistical operations possible: Mode, frequency count
        """
        if category_code not in self.bug_categories:
            raise ValueError(f"Invalid category code: {category_code}")
        
        measurement = {
            "type": "nominal",
            "bug_id": bug_id,
            "value": category_code,
            "category": self.bug_categories[category_code],
            "timestamp": datetime.now()
        }
        
        self.measurements.append(measurement)
        print(f"\n[NOMINAL] Recorded bug {bug_id} as: {self.bug_categories[category_code]}")
        print(f"  → Cannot calculate mean, but can count frequency")
        return measurement
    
    def record_ordinal_measurement(self, bug_id: str, severity: str) -> Dict:
        """
        ORDINAL SCALE: Bug severity - ordered but gaps unknown
        Statistical operations possible: Median, percentile, rank order
        """
        if severity not in self.severity_levels:
            raise ValueError(f"Invalid severity: {severity}")
        
        measurement = {
            "type": "ordinal",
            "bug_id": bug_id,
            "value": self.severity_levels[severity],
            "severity": severity,
            "timestamp": datetime.now()
        }
        
        self.measurements.append(measurement)
        print(f"\n[ORDINAL] Recorded bug {bug_id} severity: {severity}")
        print(f"  → Can rank: {severity} > others, but can't say how much greater")
        return measurement
    
    def record_interval_measurement(self, bug_id: str, detection_time: datetime) -> Dict:
        """
        INTERVAL SCALE: Detection timestamp - equal intervals, arbitrary zero
        Statistical operations possible: Mean, standard deviation
        """
        measurement = {
            "type": "interval",
            "bug_id": bug_id,
            "value": detection_time,
            "timestamp": datetime.now()
        }
        
        self.measurements.append(measurement)
        print(f"\n[INTERVAL] Recorded bug {bug_id} detection time: {detection_time}")
        return measurement
    
    def record_ratio_measurement(self, bug_id: str, lines_of_code: int) -> Dict:
        """
        RATIO SCALE: Lines of code affected - has true zero
        Statistical operations possible: All arithmetic operations
        """
        measurement = {
            "type": "ratio",
            "bug_id": bug_id,
            "value": lines_of_code,
            "timestamp": datetime.now()
        }
        
        self.measurements.append(measurement)
        print(f"\n[RATIO] Recorded bug {bug_id} affects {lines_of_code} LOC")
        print(f"  → Can say: twice as many LOC as another bug")
        return measurement
    
    def analyze_scale_statistics(self):
        """
        Demonstrate what statistics are valid for each scale type
        """
        print("\n" + "="*60)
        print("MEASUREMENT SCALE ANALYSIS")
        print("="*60)
        
        # Separate measurements by type
        nominal = [m for m in self.measurements if m.get("type") == "nominal"]
        ordinal = [m for m in self.measurements if m.get("type") == "ordinal"]
        interval = [m for m in self.measurements if m.get("type") == "interval"]
        ratio = [m for m in self.measurements if m.get("type") == "ratio"]
        
        # NOMINAL - Only mode and frequency
        if nominal:
            categories = [m["category"] for m in nominal]
            from collections import Counter
            freq = Counter(categories)
            print(f"\n📊 NOMINAL SCALE (Bug Categories):")
            print(f"   Frequency distribution: {dict(freq)}")
            print(f"   Mode (most common): {freq.most_common(1)[0][0]}")
            print(f"   ❌ Cannot calculate: mean, median")
        
        # ORDINAL - Median and percentiles valid
        if ordinal:
            values = sorted([m["value"] for m in ordinal])
            median = statistics.median(values)
            print(f"\n📊 ORDINAL SCALE (Severity Levels):")
            print(f"   Values (ordered): {values}")
            print(f"   Median severity level: {median}")
            print(f"   ❌ Cannot calculate: mean, standard deviation")
        
        # INTERVAL - Mean and standard deviation valid
        if interval:
            # Convert to numeric for demonstration (hours since epoch)
            numeric_values = [m["value"].timestamp() for m in interval]
            mean = statistics.mean(numeric_values)
            stdev = statistics.stdev(numeric_values) if len(numeric_values) > 1 else 0
            print(f"\n📊 INTERVAL SCALE (Detection Times):")
            print(f"   Mean detection time: {datetime.fromtimestamp(mean)}")
            print(f"   Standard deviation: {stdev/3600:.2f} hours")
            print(f"   ❌ Cannot say: 'twice as late' (no true zero)")
        
        # RATIO - All operations valid
        if ratio:
            loc_values = [m["value"] for m in ratio]
            mean_loc = statistics.mean(loc_values)
            total_loc = sum(loc_values)
            print(f"\n📊 RATIO SCALE (Lines of Code):")
            print(f"   Mean LOC affected: {mean_loc:.2f}")
            print(f"   Total LOC affected: {total_loc}")
            print(f"   Ratio comparison: Bug A has {loc_values[0]/loc_values[1]:.2f}x more LOC than Bug B")