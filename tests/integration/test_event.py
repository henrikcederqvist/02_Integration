

from src.dive.event import Event
from src.dive.member_service import MemberService
import pytest


#integrationstest: register_new_member
@pytest.mark.integration
@pytest.mark.example
def test_register_new_member(mocker):
    event = Event()
    ms = MemberService()
    name = "Tjatte"
    event_spy = mocker.spy(event, "register_participant")

    event.register_new_member(name, ms)

    #Testa Event-delen
    assert name in event.get_participants()
    event_spy.assert_called_once()

    #Testa MemberService-delen
    assert ms.is_registered(name)

