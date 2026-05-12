# YouTube Reports CLI

CLI-приложение для формирования отчетов по CSV-файлам с метриками YouTube-видео.

поддерживаемые отчёты:

- `clickbait` — видео с высоким CTR и низким retention rate

запуск:

```bash
python main.py --files stats1.csv stats2.csv  --report clickbait

```

тесты находятся в папке tests, всего 2 теста написал на проверку корректно ли читаются CSV-файлы и правильно ли строится отчёт clickbait
