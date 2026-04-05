from src.dive.event import Event


#Möjlighet att spara deltagare för ett specifikt event
#Event.register_participant(name) -> None
#Event.get_participants() -> [string]

def test_get_participants__empty():
    event = Event()

    participants = event.get_participants()

    assert len(participants) == 0