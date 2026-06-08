from kafka.admin import kafkaAdminClient, NewTopic

client = kafkaAdminClient(bootstrap_servers='localhost:9092')
topic_list = [
    NewTopic(name="norm-events", num_partitions=1, replication_factor=1),
    NewTopic(name="impersonation-attacks", num_partitions=1, replication_factor=1)
]


client.create_topics(new_topics=topic_list, validate_only=False)
print("Topics created")