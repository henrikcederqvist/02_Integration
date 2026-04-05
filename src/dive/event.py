class Event:

    def __init__(self):
        self.participants = []

    def get_participants(self):
        return self.participants

    def register_participant(self, name):
        self.participants.append(name)

    def register_new_member(self, name, ms):
        self.register_participant(name)
        ms.register_member(name)