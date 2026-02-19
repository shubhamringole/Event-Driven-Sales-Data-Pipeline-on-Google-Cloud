import functions_framework
from google.cloud import bigquery
from google.cloud.bigquery import LoadJobConfig
import time

@functions_framework.cloud_event
def hello_gcs(cloud_event):
    data = cloud_event.data

    bucket = data["bucket"]
    filename = data["name"]

    print(f"Bucket: {bucket}")
    print(f"File: {filename}")

    load_bq(bucket, filename)


dataset = 'sales'
table = 'orders'

def load_bq(bucket, filename):
    client = bigquery.Client()

    table_ref = client.dataset(dataset).table(table)

    job_config = LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
    )

    uri = f'gs://{bucket}/{filename}'  # ✅ FIXED

    load_job = client.load_table_from_uri(
        uri,
        table_ref,
        job_config=job_config
    )

    load_job.result()

    num_rows = load_job.output_rows
    print(f"{num_rows} rows loaded into {table}.")
