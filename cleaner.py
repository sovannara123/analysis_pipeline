class DataCleaner:
    def __init__(self, data):
        self.data = data
        self.cleaning_log = []    # List - tracks changes

    def remove_duplicates(self): 
        before = len(self.data)
        seen = set()              # Set - fast lookup
        cleaned = []

        for row in self.data:
            key = tuple(row.values())
            if key not in seen:
                seen.add(key)
                cleaned.append(row)

        self.data = cleaned
        removed = before - len(cleaned)
        self.cleaning_log.append(
            f"Removed {removed} duplicates"
        )
        return self

    def fill_missing(self, strategy="mean"):
        for col in self.data[0].keys():
            values = [
                row[col] for row in self.data
                if row[col] is not None
            ]

            if strategy == "mean":
                fill_value = sum(values) / len(values)
            elif strategy == "median":
                sorted_vals = sorted(values)
                fill_value = sorted_vals[len(sorted_vals)//2]

            for row in self.data:
                if row[col] is None:
                    row[col] = fill_value

        self.cleaning_log.append(
            f"Filled missing with {strategy}"
        )
        return self

    def get_report(self):
        return self.cleaning_log


