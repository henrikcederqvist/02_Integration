import pytest

#from pytest_mock import mocker
from src.dive.event import Event
from src.dive.member_service import MemberService


#Möjlighet att spara deltagare för ett specifikt event
#Event.register_participant(name) -> None
#Event.get_participants() -> [string]

@pytest.fixture
def ducks():
    return ["Kalle Anka", "Alexander Lukas"]

@pytest.fixture
def event():
    return Event()

@pytest.mark.unit
def test_get_participants__empty(event):

    participants = event.get_participants()

    assert len(participants) == 0

@pytest.mark.unit
def test_get_participants__get_list(event, ducks):
    event.register_participant(ducks[0])
    event.register_participant(ducks[1])
    #Alternativ:
    #for duck in ducks: event.register_participant(duck)

    participants = event.get_participants()

    assert len(participants) == 2
    assert ducks[0] in participants
    assert ducks[1] in participants

@pytest.mark.unit
@pytest.mark.example
def test_register_participants(event):
    name = "Knatte"

    event.register_participant(name)

    assert name in event.get_participants()

@pytest.mark.unit
def test_register_new_member(event, mocker):
    ms = mocker.Mock(spec=MemberService)
    name = "Fnatte"

    event.register_new_member(name, ms)

    assert name in event.get_participants()
    ms.register_member.assert_called()