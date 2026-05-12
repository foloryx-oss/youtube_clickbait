from reports.clickbait import ClickbaitReport


def test_clickbait_report_filters_and_sorts():
    rows = [
        {
            "title": "Video 1",
            "ctr": 20,
            "retention_rate": 30,
        },
        {
            "title": "Video 2",
            "ctr": 10,
            "retention_rate": 20,
        },
        {
            "title": "Video 3",
            "ctr": 25,
            "retention_rate": 35,
        },
        {
            "title": "Video 4",
            "ctr": 30,
            "retention_rate": 50,
        },
    ]

    report = ClickbaitReport(rows)

    result = report.build()

    assert result == [
        {
            "title": "Video 3",
            "ctr": 25,
            "retention_rate": 35,
        },
        {
            "title": "Video 1",
            "ctr": 20,
            "retention_rate": 30,
        },
    ]