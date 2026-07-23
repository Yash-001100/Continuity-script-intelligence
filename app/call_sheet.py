import re


def parse_call_sheet(text):

    data = {

        "date": "",
        "production":"",
        "director":"",
        "location":"",
        "scenes":[],
        "cast":[],
        "crew":[],
        "shooting_time":""

    }


    date = re.search(
        r"Date:\s*(.*)",
        text
    )

    if date:
        data["date"] = date.group(1)


    location = re.search(
        r"Location:\s*(.*)",
        text
    )

    if location:
        data["location"] = location.group(1)


    return data
    