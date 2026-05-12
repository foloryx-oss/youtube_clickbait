from reports.base import BaseReport


class ClickbaitReport(BaseReport):
    CTR_THRESHOLD = 15
    RETENTION_THRESHOLD = 40

    def build(self):
        result = [
            {
                "title": row["title"],
                "ctr": row["ctr"],
                "retention_rate": row["retention_rate"],
            }
            for row in self.rows
            if (
                row["ctr"] > self.CTR_THRESHOLD
                and row["retention_rate"] < self.RETENTION_THRESHOLD
            )
        ]

        result.sort(
            key=lambda row: row["ctr"],
            reverse=True,
        )

        return result