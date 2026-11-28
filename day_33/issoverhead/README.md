# ISS Overhead Notifier

A Python project that checks whether the International Space Station (ISS) is near a set of saved locations and, when it is dark there, emails the listed contact.

This project was built as a hands-on exercise in working with web APIs, CSV data, time zones, and email delivery in Python.

## How it works

1. Reads contacts and their cities from `people.csv`.
2. Looks up each city's coordinates and time zone with the Open-Meteo Geocoding API.
3. Retrieves dawn and dusk times for each location.
4. Checks the ISS's current coordinates every 10 seconds.
5. Sends an email when the ISS is within 5 degrees of a location in both latitude and longitude and it is dark there.

The location check is a simple approximation; it does not calculate the ISS's exact visibility or path overhead.

## Requirements

- Python 3.12 or newer
- Internet access
- A Gmail account with an app password for sending email

Install the required packages:

```bash
python -m pip install pandas requests
```

## Configuration

### Contacts

Create `people.csv` in the project folder with these column headers:

```csv
name,city,email
Example Person,London,person@example.com
```

Add one row per contact. Use real recipient addresses only when you have permission to contact them.

### Email credentials

Set `MY_EMAIL` in `main.py` to the Gmail address that will send notifications. Put that account's Gmail app password in a local file named `password.txt`, with no extra text or spaces.

Do not commit `password.txt`, email credentials, or real contact details to a public repository. `password.txt` is ignored by the repository's `.gitignore`. The current `people.csv` contains personal contact information, so replace its contents with fictional example data before making the repository public.

## Run

From this folder, run:

```bash
python main.py
```

The program keeps running and checks again every 10 seconds. Stop it with `Ctrl+C`.

## APIs and libraries

- [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api) — city coordinates and time zones
- [Sunrise-Sunset API](https://sunrise-sunset.org/api) — dawn and dusk times
- [Where the ISS at?" (WTIA) REST API](https://api.wheretheiss.at/v1/satellites/25544) — current ISS coordinates
- Python `smtplib`, `datetime`, and `zoneinfo`; [`pandas`](https://pandas.pydata.org/) and [`requests`](https://requests.readthedocs.io/)

## Notes

- The script requires the APIs to be reachable and a valid Gmail app password.
- Notifications are sent whenever the conditions match during a check; the script does not maintain a history or suppress repeated notifications.
- This is a learning project, not a precision satellite-tracking or production notification service.
