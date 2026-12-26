# candle-cadence

Audit candle open times for duplicate, missing and off-grid records. First line is the expected interval in seconds. Follow with one ISO timestamp per line including a UTC offset. Gaps include holidays and market closures. The first observation anchors the grid.

## Try it offline

Use Python 3.10+ with no dependencies. Save your input as UTF-8 and replace example.txt with its path.

~~~sh
python main.py example.txt
~~~

### Sample input

~~~
60
2026-01-05T09:00:00+00:00
2026-01-05T09:03:00+00:00
~~~

### Expected JSON

~~~json
{
  "unique": 2,
  "duplicate_lines": [],
  "off_grid_lines": [],
  "gaps": [
    {
      "after": "2026-01-05T09:00:00+00:00",
      "missing": 2
    }
  ]
}
~~~

Import `analyze(text)` from main.py to use the same logic in a pipeline. Invalid input exits with status 2.

## Contributing

Run `python -m unittest -v`. Include a small anonymized failing example and a regression test with fixes. Keep private exports out of commits.

Released under CC0 1.0. See LICENSE.
