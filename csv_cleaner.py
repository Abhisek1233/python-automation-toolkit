import pandas as pd


class CSVProcessor:
    def __init__(self, file_path):
        self.file_path = file_path

    def clean_data(self):
        try:
            df = pd.read_csv(self.file_path)

            print("\nOriginal Data:")
            print(df)

            # Remove duplicate rows
            df = df.drop_duplicates()

            # Fill missing values
            df = df.fillna("Not Available")

            print("\nCleaned Data:")
            print(df)

            # Save cleaned file
            df.to_csv("output/cleaned_data.csv", index=False)

            print("\nCleaned CSV saved successfully!")

        except Exception as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    processor = CSVProcessor("sample.csv")
    processor.clean_data()