from dotenv import load_dotenv
import os

load_dotenv()
from neo4j_connection import Neo4jConnection
conn = Neo4jConnection(
   uri=os.getenv("NEO4J_URI"),
   user=os.getenv("NEO4J_USER"),
   pwd=os.getenv("NEO4J_PASSWORD")
)


conn.execute_query("""CREATE (:Person {name:'Ana', age:25})""", fetch=False)
conn.execute_query("""CREATE (:Person {name:'Mihai', age:31})""", fetch=False)
conn.execute_query("""CREATE (:Film {name:'Matrix', year:1999})""", fetch=False)
conn.execute_query("""CREATE (:Film {name:'Avatar', year:2009})""", fetch=False)



conn.execute_query("""
MATCH (a:Person {name:'Ana'}), (m:Person {name:'Mihai'})
CREATE (a)-[:PRIETEN_CU]->(m)
""", fetch=False)

conn.execute_query("""
MATCH (a:Person {name:'Ana'}), (ma:Film {name:'Matrix'})
CREATE (a)-[:A_VAZUT]->(ma)
""", fetch=False)

conn.execute_query("""
MATCH (m:Person {name:'Mihai'}), (ma:Film {name:'Matrix'})
CREATE (m)-[:A_VAZUT]->(ma)
""", fetch=False)

conn.execute_query("""
MATCH (m:Person {name:'Mihai'}), (av:Film {name:'Avatar'})
CREATE (m)-[:A_VAZUT]->(av)
""", fetch=False)

conn.execute_query("""
MATCH (a:Person {name:'Ana'}), (av:Film {name:'Avatar'})
CREATE (a)-[:A_VAZUT]->(av)
""", fetch=False)


def get_friends_of_ana():
    result = conn.execute_query("""MATCH (a:Person)-[:PRIETEN_CU]->(m:Person) RETURN a.name AS name, m.name AS friend""")
    return result


def get_films_watched_by_ana():
    result = conn.execute_query("""MATCH (a:Person)-[:A_VAZUT]->(f:Film) RETURN a.name AS name, f.name AS film""")
    return result

def get_films_watched_by_mihai():
    result = conn.execute_query("""MATCH (m:Person)-[:A_VAZUT]->(f:Film) RETURN m.name AS name, f.name AS film""")
    return result

def get_films_watched_by_both():
    result = conn.execute_query("""MATCH (a:Person)-[:A_VAZUT]->(f:Film), (m:Person)-[:A_VAZUT]->(f:Film) RETURN a.name AS name, f.name AS film""")
    return result

print(get_friends_of_ana())
print(get_films_watched_by_ana())
print(get_films_watched_by_both())