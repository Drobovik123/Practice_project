from datetime import datetime
id = 0


class Notification:
    def __init__(self, user_id, message, send_at, priority):
        global id
        id += 1
        self.id = id
        self.user_id = user_id
        self.message = message
        self.send_at = send_at
        self.priority = priority

    def get_info(self):
        d = dict()
        d['id'] = self.id
        d['user_id'] = self.user_id
        d['message'] = self.message
        d['send_at'] = self.send_at
        return d


class Scheduler:
    def __init__(self):
        self.pending = []

    def schedule(self, notification):
        self.pending.append(notification.get_info())

    def send_notification(self):
        for notification in self.pending:
            if notification['send_at'] <= datetime.now():
                print(f'INFO: Sending notification to user_id="{notification['user_id']}": "{notification['message']}"')


#n1 = Notification(12356, 'Задание проверено', datetime.now())
#n2 = Notification(544, 'Запись успешна', datetime(2026, 10, 26, 10))
#SCH = Scheduler()
#SCH.schedule(n1)
#SCH.schedule(n2)
#SCH.send_notification()
#print(n1.get_info())
#print(n2.get_info())