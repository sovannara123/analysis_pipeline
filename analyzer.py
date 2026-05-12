class DataAnalyzer:
    def __init__(self, data):
        self.data = data
        self.stats = {}           # Dictionary - stores results

    def compute_stats(self, column):
        values = [row[column] for row in self.data]

        self.stats[column] = {
            "count": len(values),
            "mean": sum(values) / len(values),
            "min": min(values),
            "max": max(values),
            "range": max(values) - min(values)
        }
        return self.stats[column]

    def correlation(self, col1, col2):
        """Find relationship between features"""
        x = [row[col1] for row in self.data]
        y = [row[col2] for row in self.data]

        mean_x = sum(x) / len(x)
        mean_y = sum(y) / len(y)

        numerator = sum(
            (xi - mean_x) * (yi - mean_y)
            for xi, yi in zip(x, y)
        )
        denominator = (
            sum((xi - mean_x)**2 for xi in x) *
            sum((yi - mean_y)**2 for yi in y)
        ) ** 0.5

        return numerator / denominator if denominator else 0
