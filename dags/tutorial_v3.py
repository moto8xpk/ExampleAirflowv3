# dags/tutorial_v3.py
from datetime import datetime
from airflow.decorators import dag, task


@dag(
    dag_id="tutorial_v3",
    start_date=datetime(2024, 1, 1),
    schedule=None,          # chỉ chạy khi trigger thủ công
    catchup=False,
    tags=["example", "airflow3"],
)
def tutorial_v3():
    @task
    def generate_numbers():
        """Sinh 10 số nguyên ngẫu nhiên."""
        import random
        nums = [random.randint(1, 100) for _ in range(10)]
        print("Generated:", nums)
        return nums

    @task
    def square_numbers(nums: list[int]):
        """Bình phương mỗi số."""
        squared = [n * n for n in nums]
        print("Squared:", squared)
        return squared

    @task
    def show_result(values: list[int]):
        """In kết quả."""
        print("✅ Final result:", values)

    # pipeline: generate → square → show
    show_result(square_numbers(generate_numbers()))


tutorial_v3()
