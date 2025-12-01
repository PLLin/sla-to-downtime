# SLA Downtime Calculator

A simple web application built with Python and Flask that calculates allowable downtime for various time periods (Daily, Weekly, Monthly, Quarterly, Yearly) based on a provided Service Level Agreement (SLA) percentage.

## Description

Service Level Agreements (SLAs) often specify a percentage of uptime (e.g., 99.9%). It can be difficult to visualize what that means in terms of actual time. This tool allows users to input an SLA percentage and immediately see the corresponding maximum allowable downtime.

## Prerequisites

- Python 3.x
- `pip` (Python package installer)

## Installation

1. Clone the repository or download the source code.
2. Navigate to the project directory.
3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To start the web server, run:

```bash
python3 app.py
```

The application will start on `http://127.0.0.1:5000/`.

## Usage

1. Open your web browser and navigate to `http://127.0.0.1:5000/`.
2. Enter your Agreed SLA Level (percentage) in the input field (e.g., `99.9`).
3. Click the "Calculate" button.
4. View the table showing the allowable downtime for:
   - Daily
   - Weekly
   - Monthly
   - Quarterly
   - Yearly
