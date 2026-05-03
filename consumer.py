from kafka import KafkaConsumer
import json
import pandas as pd
import os

# Create output folder if not exists
if not os.path.exists("output"):
    os.makedirs("output")

consumer = KafkaConsumer(
    'sensor-data',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

data_list = []

for message in consumer:
    data = message.value
    print(data)

    data_list.append(data)
    df = pd.DataFrame(data_list)

    df.to_csv("output/data.csv", index=False)