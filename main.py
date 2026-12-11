import pandas as pd


def main():
    df = pd.DataFrame({"project": ["poc-renovate-python"], "python": ["3.7"]})
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
