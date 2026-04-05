class MemberService:
    def __init__(self):
        self.members = []

    def is_registered(self, name):
        return name in self.members

    def register_member(self, name):
        self.members.append(name)

