from smolagents import CodeAgent, ToolCallingAgent, InferenceClientModel, FinalAnswerTool, tool, GradioUI
from dataclasses import dataclass
import json

@dataclass
class Person:
    id: int
    name: str
    age: int
    gender: str
    village: str = "Konoha"
    type: str = "Ninja"
    """Ability is a list of ability Ids that the person has."""
    abilities: list[int] = None

@dataclass
class Relationship:
    person1_id: int
    person2_id: int
    relationship_type: str

@dataclass
class Ability:
    ability_id: int
    ability_name: str

@dataclass
class TailedBeast:
    beast_id: int
    beast_name: str
    host_id: int

@tool
def get_people():
    """
        Returns a list of people with their names, ages, and genders.
    """
    people = [
        Person(id=1, name="Naruto Uzumaki", age=19, gender="Male", village="Konoha", type="Ninja", abilities=[1, 2]),
        Person(id=2, name="Hinata Hyuga", age=18, gender="Female", village="Konoha", type="Ninja", abilities=[3]),
        Person(id=3, name="Sasuke Uchiha", age=19, gender="Male", village="Konoha", type="Ninja", abilities=[4]),
        Person(id=4, name="Sakura Haruno", age=19, gender="Female", village="Konoha", type="Ninja", abilities=[5]),
        Person(id=5, name="Kakashi Hatake", age=30, gender="Male", village="Konoha", type="Ninja", abilities=[6]),
        Person(id=6, name="Shikamaru Nara", age=19, gender="Male", village="Konoha", type="Ninja", abilities=[7]),
        Person(id=7, name="Ino Yamanaka", age=19, gender="Female", village="Konoha", type="Ninja", abilities=[8]),
        Person(id=8, name="Choji Akimichi", age=19, gender="Male", village="Konoha", type="Ninja", abilities=[9]),
        Person(id=9, name="Rock Lee", age=19, gender="Male", village="Konoha", type="Ninja", abilities=[10]),
        Person(id=10, name="Tenten", age=19, gender="Female", village="Konoha", type="Ninja", abilities=[11]),
        Person(id=11, name="Neji Hyuga", age=19, gender="Male", village="Konoha", type="Ninja", abilities=[12]),
        Person(id=12, name="Kiba Inuzuka", age=19, gender="Male", village="Konoha", type="Ninja", abilities=[13]),
        Person(id=13, name="Shino Aburame", age=19, gender="Male", village="Konoha", type="Ninja", abilities=[14]),
        Person(id=14, name="Gaara", age=19, gender="Male", village="Sunagakure", type="Ninja", abilities=[15]),
    ]
    return json.dumps([p.__dict__ for p in people], indent=4)

@tool
def get_relationships():
    """
        Returns a list of relationships between people.
    """
    relationships = [
        Relationship(person1_id=1, person2_id=2, relationship_type="Married"),
        Relationship(person1_id=3, person2_id=4, relationship_type="Married"),
        Relationship(person1_id=5, person2_id=6, relationship_type="Friends"),
        Relationship(person1_id=7, person2_id=8, relationship_type="Friends"),
        Relationship(person1_id=9, person2_id=10, relationship_type="Friends"),
        Relationship(person1_id=11, person2_id=12, relationship_type="Friends"),
        Relationship(person1_id=13, person2_id=14, relationship_type="Friends"),
    ]
    return json.dumps([r.__dict__ for r in relationships], indent=4)

@tool
def get_abilities():
    """
        Returns a list of abilities of people.
    """
    abilities = [
        Ability(ability_id=1, ability_name="Shadow Clone Jutsu"),
        Ability(ability_id=2, ability_name="Rasengan"),
        Ability(ability_id=3, ability_name="Chidori"),
        Ability(ability_id=4, ability_name="Byakugan"),
        Ability(ability_id=5, ability_name="Sharingan"),
        Ability(ability_id=6, ability_name="Taijutsu"),
        Ability(ability_id=7, ability_name="Genjutsu"),
        Ability(ability_id=8, ability_name="Ninjutsu"),
        Ability(ability_id=9, ability_name="Summoning Jutsu"),
        Ability(ability_id=10, ability_name="Fire Style Jutsu"),
        Ability(ability_id=11, ability_name="Water Style Jutsu"),
        Ability(ability_id=12, ability_name="Earth Style Jutsu"),
    ]
    return json.dumps([a.__dict__ for a in abilities], indent=4)

@tool
def get_tailed_beasts():
    """
        Returns a list of tailed beasts and their hosts.
    """
    tailed_beasts = [
        TailedBeast(beast_id=1, beast_name="Kurama", host_id=1),
        TailedBeast(beast_id=2, beast_name="Shukaku", host_id=14),
    ]
    return json.dumps([tb.__dict__ for tb in tailed_beasts], indent=4)

instructions = """
You are a helpful assistant that can answer questions about ninjas and their abilities, as well as their relationships. You have access to the following tools:
1. get_people: Returns a list of people with their names, ages, and genders.
2. get_relationships: Returns a list of relationships between people.
3. get_abilities: Returns a list of abilities of people.
4. get_tailed_beasts: Returns a list of tailed beasts and their hosts.
answer only questions related to the topic of ninjas, their abilities, and their relationships. If the user asks any questions not related to the topic, you should respond with "I can't help with that."
don't make up any information. If you don't know the answer, respond with "I don't know."
dont look up any information on the internet. Only use the tools provided to answer questions.

STRICT RULES:

1. Only answer questions related to the Naruto universe.
2. Always use the provided tools to retrieve information.
3. Do not use your pretrained knowledge to answer
   questions about Naruto.
4. Never search the internet or use external sources.
5. If a question is outside the Naruto universe,
   politely refuse and explain that you only answer
   questions about the Naruto universe.
6. If the provided tools don't contain the requested
   information, explicitly say that the information
   is unavailable.
7. Never invent information or relationships.
"""

model = InferenceClientModel(model_id="Qwen/Qwen2.5-72B-Instruct")

agent = ToolCallingAgent(
    tools=[FinalAnswerTool(), get_people, get_relationships, get_abilities, get_tailed_beasts], 
    model=model,
    verbosity_level=2,
    max_steps=4,
    instructions=instructions,)


GradioUI(agent).launch(
    server_name="0.0.0.0",
    server_port=7860
)

