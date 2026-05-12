import functools
import time

from cleaner import DataCleaner
from analyzer import DataAnalyzer
from reporter import DataReporter
 
def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"⏱️ {func.__name__}: {time.time()-start:.3f}s")
        return result
    return wrapper


class DataPipeline:
    #this method use 
    def __init__(self, filepath):
        self.filepath = filepath # store where data should came from 
        self.data = None
        self.results = {} # store the input of analysis and cleaning results

    @timer 
    def load(self):
        # Simulate loading CSV
        self.data = [
            {"age": 25, "salary": 50000, "score": 0.8},
            {"age": 30, "salary": 70000, "score": 0.9},
            {"age": 25, "salary": 50000, "score": 0.8},  # duplicate
            {"age": None, "salary": 60000, "score": 0.7},
        ]
        print(f"✅ Loaded {len(self.data)} rows")
        return self

    @timer
    def clean(self):
        cleaner = DataCleaner(self.data)
        cleaner.remove_duplicates().fill_missing()
        self.data = cleaner.data
        print(f"✅ Cleaned: {cleaner.get_report()}")
        return self

    @timer
    def analyze(self):
        analyzer = DataAnalyzer(self.data)
        self.results["age_stats"] = analyzer.compute_stats("age")
        self.results["salary_stats"] = analyzer.compute_stats("salary")
        corr = analyzer.correlation("age", "salary")
        self.results["correlation"] = corr
        return self

    def run(self):
        print("🚀 Starting Pipeline...\n")
        self.load().clean().analyze()
        print("\n📊 Results:")
        for key, value in self.results.items():
            print(f"  {key}: {value}")


# Run it!
pipeline = DataPipeline("dataset.csv")
pipeline.run()

