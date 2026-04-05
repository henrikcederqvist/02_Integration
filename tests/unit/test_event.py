import pytest

from src.dive.event import Event


#Möjlighet att spara deltagare för ett specifikt event
#Event.register_participant(name) -> None
#Event.get_participants() -> [string]

def test_get_participants__empty():
    event = Event()

    participants = event.get_participants()

    assert len(participants) == 0

@pytest.fixture
def ducks():
    return ["Kalle Anka", "Alexander Lukas"]

def test_get_participants__get_list(ducks):
    event = Event()
    event.register_participant(ducks[0])
    event.register_participant(ducks[1])
    #Alternativ:
    #for duck in ducks: event.register_participant(duck)

    participants = event.get_participants()

    assert len(participants) == 2
    assert ducks[0] in participants
    assert ducks[1] in participants
