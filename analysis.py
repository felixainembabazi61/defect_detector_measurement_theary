"""
Measurement Theory - Statistical Analysis
Demonstrates valid statistical operations for different scale types
"""

from typing import List, Dict, Any
from collections import Counter
import statistics
import math

class MeasurementAnalyzer:
    """
    Analyzes measurements and suggests appropriate statistics
    """
    
    @staticmethod
    def analyze_nominal_data(data: List[Any], labels: Dict = None):
        """
        For NOMINAL data: Only mode and frequency analysis
        """
        print("\n📊 NOMINAL DATA ANALYSIS:")
        print("-" * 30)
        
        counter = Counter(data)
        total = len(data)
        
        print(f"Total observations: {total}")
        print("\nFrequency Distribution:")
        
        for item, count in counter.most_common():
            percentage = (count/total) * 100
            if labels:
                item = labels.get(item, item)
            print(f"  • {item}: {count} ({percentage:.1f}%)")
        
        mode = counter.most_common(1)[0]
        if labels:
            mode_label = labels.get(mode[0], mode[0])
        else:
            mode_label = mode[0]
        print(f"\n📌 Mode (most frequent): {mode_label}")
        print("❌ Cannot calculate: mean, median, standard deviation")
    
    @staticmethod
    def analyze_ordinal_data(data: List[int], labels: Dict[int, str] = None):
        """
        For ORDINAL data: Median, percentiles, rank order
        """
        print("\n📊 ORDINAL DATA ANALYSIS:")
        print("-" * 30)
        
        sorted_data = sorted(data)
        n = len(sorted_data)
        
        # Median (50th percentile)
        median = statistics.median(sorted_data)
        
        # Quartiles
        q1_index = int(n * 0.25)
        q3_index = int(n * 0.75)
        q1 = sorted_data[q1_index]
        q3 = sorted_data[q3_index]
        
        print(f"Data (sorted): {sorted_data}")
        print(f"\n📌 Median (50th percentile): {median}")
        if labels:
            print(f"   → {labels.get(median, 'Unknown')}")
        
        print(f"📌 First Quartile (25th): {q1}")
        if labels:
            print(f"   → {labels.get(q1, 'Unknown')}")
        
        print(f"📌 Third Quartile (75th): {q3}")
        if labels:
            print(f"   → {labels.get(q3, 'Unknown')}")
        
        print("\n❌ Cannot calculate: mean (intervals unequal)")
    
    @staticmethod
    def analyze_ratio_data(data: List[float]):
        """
        For RATIO data: All statistical operations valid
        """
        print("\n📊 RATIO DATA ANALYSIS:")
        print("-" * 30)
        
        print(f"Data: {data}")
        print(f"\n📌 Mean: {statistics.mean(data):.2f}")
        print(f"📌 Median: {statistics.median(data):.2f}")
        print(f"📌 Standard Deviation: {statistics.stdev(data):.2f}")
        print(f"📌 Variance: {statistics.variance(data):.2f}")
        print(f"📌 Min: {min(data):.2f}")
        print(f"📌 Max: {max(data):.2f}")
        print(f"📌 Range: {max(data) - min(data):.2f}")
        print(f"📌 Sum: {sum(data):.2f}")
        
        # Demonstrate ratio property
        if len(data) >= 2 and data[1] != 0:
            ratio = data[0] / data[1]
            print(f"\n📌 Ratio example: {data[0]:.2f} / {data[1]:.2f} = {ratio:.2f}")
            print(f"   → Can say '{data[0]:.2f} is {ratio:.2f} times {data[1]:.2f}'")