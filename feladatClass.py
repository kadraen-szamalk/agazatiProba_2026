class Feladat:
    def __init__(self, category: str, task: str, points: str):
        self.category: str=str(category)
        self.task: str=str(task)
        self.points: int=int(points)
    def get_points(self) -> int:
        return self.points