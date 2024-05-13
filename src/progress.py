from config import PUSHER_APP_KEY, PUSHER_APP_SECRET, PUSHER_APP_ID


class ProgressTracker:
    def __init__(self, sys_group_id, repository_id):
        self.channel = f"private-channel-{sys_group_id}"
        self.repository_id = repository_id

        # import pusher when needed
        import pusher

        try:
            self._pusher_client = pusher.Pusher(
                app_id=PUSHER_APP_ID,
                key=PUSHER_APP_KEY,
                secret=PUSHER_APP_SECRET,
                cluster="eu",
            )
        except Exception:
            return

    def send_failure_event(self, scan_type="sast-scan"):
        try:
            self._pusher_client.trigger(
                self.channel,
                scan_type,
                {"type": "failure", "repositoryId": self.repository_id},
            )
        except Exception:
            return
