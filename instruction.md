# Log Report

Your task is to analyze the access log provided at `/app/access.log` and produce a JSON summary.

## Requirements

1. Read the input file located at `/app/access.log`.
2. Generate a file named `/app/report.json`.
3. The output file must contain valid JSON.
4. The JSON must contain the required summary fields:
   - `total_requests`
   - `unique_ips`
   - `top_path`
5. The values in the JSON must accurately summarize the contents of `access.log`.

## Success Criteria

1. `/app/report.json` is created.
2. `report.json` contains valid JSON.
3. `report.json` contains all required fields.
4. Every value in `report.json` is correct for the supplied `access.log`.