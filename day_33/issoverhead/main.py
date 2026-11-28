import requests
import datetime as dt
import pandas as pd
from zoneinfo import ZoneInfo
import time
import smtplib

# Load all notification recipients and convert them into dictionaries so
# each person's location and sun-times can be stored and updated.
EMAIL_LIST = "./real_people_email_list.csv"
people_dataframe = pd.read_csv(EMAIL_LIST)
people_to_notify = people_dataframe.to_dict(orient="records")

# Gmail credentials used to send notification emails.
MY_EMAIL = "kormociadam@gmail.com"
with open("password.txt") as password_file:
    password = password_file.read().strip()


def geocode_person(person):
    # Look up the person's city and add latitude, longitude, and timezone data.
    response = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search", params={"name": person["city"], "count": 1}
    )
    response.raise_for_status()
    data = response.json()
    person["latitude"] = data["results"][0]["latitude"]
    person["longitude"] = data["results"][0]["longitude"]
    person["timezone"] = data["results"][0]["timezone"]


def update_sun_times(person):
    # Get dawn and dusk in UTC, then store them as datetime objects.
    sun_parameters = {
        "lat": person["latitude"],
        "lng": person["longitude"],
    }
    response = requests.get("https://api.sunrise-sunset.org/v2", params=sun_parameters)
    response.raise_for_status()
    data = response.json()
    person["dawn"] = dt.datetime.fromisoformat(data["dawn"])
    person["dusk"] = dt.datetime.fromisoformat(data["dusk"])


def is_dark(person, timenow):
    # It is dark outside when the local time is before dawn or after dusk.
    return not (person["dawn"] <= timenow <= person["dusk"])


def get_iss_position():
    # Request the ISS's current latitude and longitude from the public API.
    response = requests.get(url="https://api.wheretheiss.at/v1/satellites/25544")
    response.raise_for_status()
    data = response.json()
    iss_latitude = round(float(data["latitude"]), 5)
    iss_longitude = round(float(data["longitude"]), 5)
    return iss_latitude, iss_longitude


def is_iss_above(person, iss_lat, iss_long):
    # The ISS counts as overhead when it is within 5 degrees in both directions.
    lat_close = abs(iss_lat - person["latitude"]) <= 5
    long_close = abs(iss_long - person["longitude"]) <= 5
    return lat_close and long_close


# Geocode every recipient and calculate each location's initial dawn/dusk times.
for person in people_to_notify:
    geocode_person(person)
    update_sun_times(person)


# Continuously check the ISS position and notify eligible people.
while True:
    iss_lat, iss_long = get_iss_position()
    # print("Iss:", iss_lat, iss_long) # ! checking the iss position
    for person in people_to_notify:
        # Use the person's timezone so darkness is evaluated at the correct local time.
        now = dt.datetime.now(ZoneInfo(person["timezone"]))

        # Dawn/dusk values are refreshed once after the local calendar date changes.
        if now.date() != person["dawn"].date():
            update_sun_times(person)
        # print(person["name"], ":", person["latitude"], person["longitude"]) #!checking the people's coordinates
        if is_dark(person, now) and is_iss_above(person, iss_lat, iss_long):
            EMAIL_TEXT = f"Hi {person["name"]}!\n\nThe International Space Station is right above you, look up to the sky and check it out"
            # Send the notification through Gmail using TLS and the account password.
            with smtplib.SMTP("smtp.gmail.com", 587) as connection:
                connection.starttls()
                connection.login(MY_EMAIL, password)
                connection.sendmail(
                    from_addr=MY_EMAIL,
                    to_addrs=person["email"],
                    msg=f"Subject:ISS is above you\n\n{EMAIL_TEXT}".encode("utf-8"),
                )
            # print("email sent") # !check if the mail sent

    # Avoid making API or email requests continuously.
    time.sleep(10)
