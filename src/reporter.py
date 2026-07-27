import pandas as pd

class Reporter:
    @staticmethod
    def export_csv(results, output_path="poam_report.csv"):
        df = pd.DataFrame(results)
        df.to_csv(output_path, index=False)
        print(f"[+] eMASS POA&M Artifact successfully created: {output_path}")