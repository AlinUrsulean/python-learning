from neo4j import GraphDatabase

class Neo4jConnection:
    def __init__(self, uri, user, pwd):
        self._driver = GraphDatabase.driver(uri, auth=(user, pwd))

    def close(self):
        self._driver.close()

    def execute_query(self, query, parameters=None, fetch=True):
        with self._driver.session() as session:
            if fetch:
                result = session.run(query, parameters)
                return [record for record in result]
            else:
                session.run(query, parameters)
                return None
