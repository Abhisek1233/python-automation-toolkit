import pandas as pd
import json


class JSONConverter:
    def csv_to_json(self, csv_file, json_file):
        try:
            df = pd.read_csv(csv_file)

            json_data = df.to_dict(orient="records")

            with open(json_file, "w") as file:
                json.dump(json_data, file, indent=4)

            print("CSV converted to JSON successfully!")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    converter = JSONConverter()
    converter.csv_to_json(
        "output/cleaned_data.csv",
        "output/data.json"
    )