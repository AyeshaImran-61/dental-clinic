from collections import defaultdict


class SessionManager:

    def __init__(self):
        self.sessions = defaultdict(list)

    def add_message(self, session_id, role, message):
        self.sessions[session_id].append({
            "role": role,
            "message": message
        })

        print("\n====================")
        print("Conversation Saved")
        print(self.sessions)
        print("====================\n")

    def get_history(self, session_id):
        print("\nLoading History")
        print(self.sessions[session_id])
        return self.sessions[session_id]

    def clear(self, session_id):
        self.sessions.pop(session_id, None)