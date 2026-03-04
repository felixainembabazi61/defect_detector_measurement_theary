"""
Measurement Theory - Direct vs Indirect Metrics
Shows how raw measurements combine into meaningful metrics
"""

from typing import List, Dict, Any
from datetime import datetime, timedelta
import statistics

class MetricCollector:
    """
    Demonstrates the difference between direct and indirect metrics
    """
    
    def __init__(self):
        self.direct_metrics = []      # Raw measurements
        self.indirect_metrics = []     # Derived measurements
        self.project_data = {}
    
    def collect_direct_metrics(self, bug_id: str, **kwargs):
        """
        DIRECT METRICS: Measured directly from the artifact
        Examples: Lines of code, number of bugs, testing time
        """
        direct_measurement = {
            "bug_id": bug_id,
            "timestamp": datetime.now(),
            **kwargs
        }
        self.direct_metrics.append(direct_measurement)
        
        print(f"\n🔍 DIRECT METRICS Collected for Bug {bug_id}:")
        for key, value in kwargs.items():
            print(f"   • {key}: {value}")
    
    def calculate_indirect_metrics(self, time_period_days: int = 7):
        """
        INDIRECT METRICS: Derived from combining direct metrics
        Examples: Defect density, defect detection efficiency, MTBF
        """
        print("\n" + "="*50)
        print("INDIRECT METRICS CALCULATION")
        print("="*50)
        
        if not self.direct_metrics:
            print("No direct metrics available for calculation")
            return
        
        # 1. Defect Density (Indirect)
        total_bugs = len(self.direct_metrics)
        total_loc = sum(m.get("lines_of_code", 0) for m in self.direct_metrics)
        
        if total_loc > 0:
            defect_density = (total_bugs / total_loc) * 1000  # per KLOC
            print(f"\n📈 Defect Density (Indirect):")
            print(f"   Formula: (Total Bugs / Total LOC) × 1000")
            print(f"   = ({total_bugs} / {total_loc}) × 1000 = {defect_density:.2f} bugs/KLOC")
        
        # 2. Average Detection Time (Indirect)
        detection_times = [m.get("detection_time", 0) for m in self.direct_metrics]
        if detection_times:
            avg_detection = statistics.mean(detection_times)
            print(f"\n⏱️  Average Detection Time (Indirect):")
            print(f"   = {avg_detection:.2f} hours per bug")
        
        # 3. Defect Arrival Rate (Indirect)
        cutoff_date = datetime.now() - timedelta(days=time_period_days)
        recent_bugs = [m for m in self.direct_metrics 
                      if m["timestamp"] > cutoff_date]
        
        arrival_rate = len(recent_bugs) / time_period_days
        print(f"\n📊 Defect Arrival Rate (Indirect):")
        print(f"   = {arrival_rate:.2f} bugs per day (last {time_period_days} days)")
        
        # 4. Severity Distribution (Indirect)
        if any("severity" in m for m in self.direct_metrics):
            severity_count = {}
            for m in self.direct_metrics:
                sev = m.get("severity", "UNKNOWN")
                severity_count[sev] = severity_count.get(sev, 0) + 1
            
            print(f"\n🎯 Severity Distribution (Indirect):")
            for sev, count in severity_count.items():
                percentage = (count/total_bugs) * 100
                print(f"   • {sev}: {count} ({percentage:.1f}%)")
    
    def demonstrate_metric_relationships(self):
        """
        Shows how direct metrics combine to form indirect metrics
        """
        print("\n" + "="*60)
        print("DIRECT → INDIRECT METRIC RELATIONSHIPS")
        print("="*60)
        
        relationships = [
            {
                "direct": ["Number of Bugs", "Lines of Code"],
                "indirect": "Defect Density",
                "formula": "(Bugs / LOC) × 1000"
            },
            {
                "direct": ["Bugs Found in Testing", "Total Bugs"],
                "indirect": "Defect Detection Efficiency",
                "formula": "(Bugs Found / Total Bugs) × 100%"
            },
            {
                "direct": ["Total Downtime", "Number of Failures"],
                "indirect": "Mean Time Between Failures (MTBF)",
                "formula": "Total Uptime / Number of Failures"
            },
            {
                "direct": ["Critical Bugs", "Total Bugs"],
                "indirect": "Critical Defect Percentage",
                "formula": "(Critical Bugs / Total Bugs) × 100%"
            }
        ]
        
        for rel in relationships:
            print(f"\n📌 {rel['indirect']}:")
            print(f"   Direct metrics needed: {', '.join(rel['direct'])}")
            print(f"   Formula: {rel['formula']}")