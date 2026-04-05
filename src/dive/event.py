class Event:

    def __init__(self):
        self.participants = []

    def get_participants(self):
        return self.participants

    def register_participant(self, name):
        self.participants.append(name)

#register_new_member