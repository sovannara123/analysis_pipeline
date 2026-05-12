class DataReporter:
    def __init__(self, results):
        self.results = results

    def generate_report(self):
        report_lines = []
        report_lines.append("📊 DATA ANALYSIS REPORT\n")

        for key, value in self.results.items():
            report_lines.append(f"{key}:")
            if isinstance(value, dict):
                for k, v in value.items():
                    report_lines.append(f"  {k}: {v}")
            else:
                report_lines.append(f"  {value}")
            report_lines.append("")

        return "\n".join(report_lines)

    def print_report(self):
        print(self.generate_report())

     