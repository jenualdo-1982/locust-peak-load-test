from locust import HttpUser, task, between

class PeakLoadUser(HttpUser):
    wait_time = between(1, 3)
    host = "http://example.com"   

    @task
    def load_test(self):
        response = self.client.get("/")
        if response.status_code == 200:
            print("Запрос прошел успешно")
        else:
            print(f"Ошибка: {response.status_code}")
