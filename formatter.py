from tabulate import tabulate


def print_table(rows):
    print(
        tabulate(
            rows,
            headers="keys",
            tablefmt="github",
        )
    )