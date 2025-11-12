from neo4j_connection import Neo4jConnection
import os

conn = Neo4jConnection(
   uri=os.getenv("NEO4J_URI"),
   user=os.getenv("NEO4J_USER"),
   pwd=os.getenv("NEO4J_PASSWORD")
)

# 1. Toți oamenii
result = conn.execute_query("MATCH (p:Person) RETURN p.name AS name, p.age AS age")
print("Toți oamenii:")
for r in result:
    print(r)

# 2. Cine îl cunoaște pe Carol
result = conn.execute_query(
    "MATCH (p:Person)-[:KNOWS]->(c:Person {name:'Carol'}) RETURN p.name AS name"
)
print("\nCine îl cunoaște pe Carol:")
for r in result:
    print(r)

# 3. Relații între toți oamenii
result = conn.execute_query(
    "MATCH (a:Person)-[:KNOWS]->(b:Person) RETURN a.name AS from, b.name AS to"
)
print("\nRelații KNOWS:")
for r in result:
    print(r)

conn.close()
