from database.clickhouse import create_activity_events_table

if __name__ == "__main__":
    create_activity_events_table()
    print("ClickHouse activity_events table created successfully!")