
from locust import HttpUser, task, between


class ProductUser(HttpUser):
    wait_time = between(0, 0.1)

    @task
    def get_products(self):
        self.client.get("/todo/products/")
    
    @task
    def get_products2(self):
        self.client.get("/todo/products2/")
    