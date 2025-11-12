from neo4j_connection import Neo4jConnection
import os
# Conexiunea la baza de date
conn = Neo4jConnection(
   uri=os.getenv("NEO4J_URI"),
   user=os.getenv("NEO4J_USER"),
   pwd=os.getenv("NEO4J_PASSWORD")
)

# Ștergem grafurile existente (optional, pentru test)
conn.execute_query("MATCH (n) DETACH DELETE n", fetch=False)

# Creăm noduri
people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Carol", "age": 27},
    {"name": "David", "age": 22}
]

for person in people:
    conn.execute_query(
        "CREATE (p:Person {name: $name, age: $age})",
        parameters=person,
        fetch=False
    )

# Creăm relații
connections = [
    ("Alice", "Bob"),
    ("Bob", "Carol"),
    ("Alice", "David"),
    ("David", "Carol")
]

for a, b in connections:
    conn.execute_query(
        "MATCH (p1:Person {name: $a}), (p2:Person {name: $b}) "
        "CREATE (p1)-[:KNOWS]->(p2)",
        parameters={"a": a, "b": b},
        fetch=False
    )

print("Graf creat cu succes!")
conn.close()
