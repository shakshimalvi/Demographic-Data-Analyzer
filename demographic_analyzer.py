
import os
import pandas as pd


def calculate_demographic_data(print_data=True):

    # Get the path of the current Python file
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(BASE_DIR, "adult.data.csv")

    # Column names
    column_names = [
        "age",
        "workclass",
        "fnlwgt",
        "education",
        "education-num",
        "marital-status",
        "occupation",
        "relationship",
        "race",
        "sex",
        "capital-gain",
        "capital-loss",
        "hours-per-week",
        "native-country",
        "salary"
    ]

    # Read data
    df = pd.read_csv(
    file_path,
    header=None,
    names=column_names,
    skipinitialspace=True
)

    # How many people of each race are represented in this dataset?
    race_count = df["race"].value_counts()

    # Average age of men
    average_age_men = round(df[df["sex"] == "Male"]["age"].mean(), 1)

    # Percentage with Bachelor's degrees
    percentage_bachelors = round(
        (df["education"] == "Bachelors").mean() * 100, 1
    )


    # People with advanced education
    higher_education = df["education"].isin(
        ["Bachelors", "Masters", "Doctorate"]
    )

    # Percentage with salary >50K (advanced education)
    higher_education_rich = round(
        (
            df[higher_education]["salary"] == ">50K"
        ).mean()
        * 100,
        1,
    )

    # Percentage with salary >50K (without advanced education)
    lower_education_rich = round(
        (
            df[~higher_education]["salary"] == ">50K"
        ).mean()
        * 100,
        1,
    )

    # Minimum work hours
    min_work_hours = df["hours-per-week"].min()

    # Rich percentage among minimum workers
    num_min_workers = df[df["hours-per-week"] == min_work_hours]

    rich_percentage = round(
        (
            num_min_workers["salary"] == ">50K"
        ).mean()
        * 100,
        1,
    )

    # Country with highest percentage of >50K earners
    country_percent = (
        df[df["salary"] == ">50K"]["native-country"].value_counts()
        / df["native-country"].value_counts()
        * 100
    )

    highest_earning_country = country_percent.idxmax()
    highest_earning_country_percentage = round(
        country_percent.max(), 1
    )

    # Most popular occupation for >50K earners in India
    top_IN_occupation = (
        df[
            (df["native-country"] == "India")
            & (df["salary"] == ">50K")
        ]["occupation"]
        .value_counts()
        .idxmax()
    )

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print("Percentage with Bachelors degrees:", percentage_bachelors)
        print(
            "Percentage with higher education that earn >50K:",
            higher_education_rich,
        )
        print(
            "Percentage without higher education that earn >50K:",
            lower_education_rich,
        )
        print("Min work time:", min_work_hours)
        print(
            "Percentage of rich among those who work fewest hours:",
            rich_percentage,
        )
        print(
            "Country with highest percentage of rich:",
            highest_earning_country,
        )
        print(
            "Highest percentage of rich people in country:",
            highest_earning_country_percentage,
        )
        print(
            "Top occupations in India:",
            top_IN_occupation,
        )

    return {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }