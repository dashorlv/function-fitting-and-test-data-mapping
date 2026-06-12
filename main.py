import sys

from data_visualisation import DataVisualiser

from data_analysis import DataAnalyser
from data_loader import DataLoader
from database import Database
from ideal_function_selection import IdealFunctionSelector
from function_test_mapping import FunctionTestMapper


def main():
    print(
        """
        Execute finding the best fit for training and test data from ideal functions.
        - Load training data, ideal and test data from CSV into SQLite Database.
        - Find bet fit for the training functions from 50 ideal functions using least-squares method.
        - Map each test data point to the selected ideal functions using sqrt(2)*max_deviation as criterion.
        - Visualize training data, ideal functions, test mappings, and deviations using Bokeh.
        """
    )

    # Loading data into pandas dataframes and database

    training_file_path = "dataset/train.csv"
    ideal_file_path = "dataset/ideal.csv"
    test_file_path = "dataset/test.csv"

    dataloader = DataLoader()
    training_df = dataloader.load_data_into_df(training_file_path)
    ideal_df = dataloader.load_data_into_df(ideal_file_path)
    test_df = dataloader.load_data_into_df(test_file_path)

    database = Database("database.db")
    print("Insert data into database")
    database.insert_into_table(table_name= "training_data", data=training_df)
    database.insert_into_table(table_name= "ideal_data", data=ideal_df)

    print("Select data from database")
    database.select_data(table_name= "training_data")
    database.select_data(table_name= "ideal_data")


    # To understand the data, and it's shape we're going to run some descriptive statistics and draw plots.

    training_df = database.get_table(table_name="training_data")
    ideal_df = database.get_table(table_name="ideal_data")

    data_analyser = DataAnalyser()
    data_analyser.describe_data(training_df, "training_data")
    data_analyser.describe_data(ideal_df, "ideal_data")

    data_visualiser = DataVisualiser()
    # data_visualiser.scatter_plot_grid(training_df, 2)
    # data_visualiser.scatter_plot_grid(ideal_df, 6 )
    # data_visualiser.histogram_plot_grid(training_df, 2)

    data_analyser.describe_data(test_df, "test_data")
    data_visualiser.scatter_plot_grid(test_df, 1)

    # Already from the shape and grid ranges we can already identify that
    # visually best fix for y1 -> y13, y2 -> y24, y3 -> y36, y4 -> y40
    # let's apply the least-square method to identify if this assumption is correct.

    # Applying methodology of the least squares for fitting the best function
    print("Finding best fit for 4 training functions from the 50 ideal functions.")
    ideal_function_selector = IdealFunctionSelector(training_df, ideal_df)
    summary_df = ideal_function_selector.find_best_fit()
    print(summary_df)

    # The result of least_squares confirms the visual assessment.
    # The training data functions match best with those functions from ideal dataset:
    # ┌──────────┬───────┬───────────┐
    # │ training │ ideal │ deviation │
    # ├──────────┼───────┼───────────┤
    # │ y1       │ y13   │ 34.08     │
    # ├──────────┼───────┼───────────┤
    # │ y2       │ y24   │ 33.45     │
    # ├──────────┼───────┼───────────┤
    # │ y3       │ y36   │ 35.57     │
    # ├──────────┼───────┼───────────┤
    # │ y4       │ y40   │ 34.99     │
    # └──────────┴───────┴───────────┘

    # The criterion for mapping the individual test case to the four ideal functions
    # is that the existing maximum deviation of the calculated regression does not exceed
    # the largest deviation between training dataset and the ideal function chosen
    # for it by more than factor sqrt(2)

    # data_analyser.describe_data(test_df, "test_data")

    print("Mapping each test point to the best fitted points from the selected ideal function.")
    selected_ideal_df = ideal_df[["x"] + list(summary_df["ideal_function"])]
    function_test_mapper = FunctionTestMapper(test_df, selected_ideal_df, summary_df)
    # (intermediate_results,
    results = function_test_mapper.map_test_points()
    # print("Intermediate dataframe shows all y-values and deviations for all mapped x-values.")
    # print(intermediate_results.sort_values(by=["x"]).tail(30))
    # print(intermediate_results)
    print("Final dataframe shows which ideal function is assigned to each test point.")
    print(results.sort_values(by=["x"]).tail(30))
    print(results)

    # Loading test_df into db
    database.insert_into_table(table_name="test_data", data=results)
    data_analyser.describe_data(results, table_name="test_data")
    data_analyser.grouped_stats(results, col_to_group="No. of ideal func", stats_col="Delta Y")


    # Results visualisation
    # data_visualiser.training_vs_ideal_plot(df_ideal=ideal_df, df_train=training_df, summary=summary_df, num_cols=2)
    data_visualiser.test_vs_ideal_plot(test_df, results)



if __name__ == "__main__":
    main()
