from neo4j_connection import Neo4jConnection
import os
# Conectare 
conn = Neo4jConnection(
   uri=os.getenv("NEO4J_URI"),
   user=os.getenv("NEO4J_USER"),
   pwd=os.getenv("NEO4J_PASSWORD")
)

def add_person_from_input():
    # 1. Primești input de la user
    name = input("Numele persoanei: ")
    age = input("Vârsta persoanei: ")
    
    # validare simplă
    if not name or not age.isdigit():
        print("Input invalid!")
        return
    
    age = int(age)
    
    # 2. Creezi nodul în Neo4j
    conn.execute_query(
        "CREATE (p:Person {name: $name, age: $age})",
        parameters={"name": name, "age": age},
        fetch=False
    )
    
    print(f"Persoana {name} ({age}) a fost adăugată în graf!")

def show_all_people():
    result = conn.execute_query("MATCH (p:Person) RETURN p.name AS name, p.age AS age")
    print("\nToți oamenii din graf:")
    for r in result:
        print(f"- {r['name']} ({r['age']})")

# Main
if __name__ == "__main__":
    while True:
        print("\n1. Adaugă persoană\n2. Vezi toate persoanele\n3. Ieși")
        choice = input("Alege opțiunea: ")
        if choice == "1":
            add_person_from_input()
        elif choice == "2":
            show_all_people()
        elif choice == "3":
            break
        else:
            print("Opțiune invalidă.")

conn.close()
