import re
import pandas as pd

def preprocess(data):
    pattern = "\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s-\s"
    masseges = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data)
    df = pd.DataFrame(
        {"user_massages":
             masseges,
         "massage_date": dates}
    )

    df["massage_date"] = pd.to_datetime(df["massage_date"], format="%d/%m/%y, %H:%M - ")
    df.rename(columns={"massage_date": "Date"}, inplace=True)

    user = []
    messages = []

    for message in df["user_massages"]:
        m = re.match(r"^([^:]+?)\s*:\s", message)
        if m:
            user.append(m.group(1).strip())
            messages.append(message[m.end():].strip())
        else:
            user.append("Group notification")
            messages.append(message.strip())

    df["user"] = user
    df["messages"] = messages
    df.drop(columns=["user_massages"], inplace=True)
    df["Month_number"] = df["Date"].dt.month
    df["Month"] = df["Date"].dt.month_name()
    df["Year"] = df["Date"].dt.year
    df["Day"] = df["Date"].dt.day
    df["Hour"] = df["Date"].dt.hour
    df["Minute"] = df["Date"].dt.minute
    df["only_date"] = df["Date"].dt.date
    df["day_name"] = df["Date"].dt.day_name()
    period = []

    for hour in df[["day_name", "Hour"]]["Hour"]:
        if hour == 23:
            period.append(str(hour) + "-" + str("00"))
        elif hour == 0:
            period.append(str("00") + "-" + str(hour + 1))
        else:
            period.append(str(hour) + "-" + str(hour + 1))

    df["period"] = period
    return df
