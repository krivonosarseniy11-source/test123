import random
import tkinter as tk


CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
START_SPEED = 120


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Змейка")

        self.canvas = tk.Canvas(
            root,
            width=GRID_WIDTH * CELL_SIZE,
            height=GRID_HEIGHT * CELL_SIZE,
            bg="black",
            highlightthickness=0,
        )
        self.canvas.pack()

        self.info = tk.Label(
            root,
            text="Счёт: 0",
            font=("Arial", 14),
        )
        self.info.pack(pady=5)

        self.root.bind("<KeyPress>", self.change_direction)
        self.reset()

    def reset(self):
        if hasattr(self, "tick_after_id"):
            self.root.after_cancel(self.tick_after_id)

        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2
        self.snake = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y),
        ]
        self.direction = "Right"
        self.next_direction = "Right"
        self.score = 0
        self.running = True
        self.info.config(text="Счёт: 0")
        self.spawn_food()
        self.draw()
        self.tick()

    def spawn_food(self):
        while True:
            self.food = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1),
            )
            if self.food not in self.snake:
                return

    def change_direction(self, event):
        if event.keysym.lower() == "r":
            self.reset()
            return

        direction_keys = {
            "Up": (0, -1),
            "Down": (0, 1),
            "Left": (-1, 0),
            "Right": (1, 0),
        }
        if event.keysym not in direction_keys:
            return

        dx, dy = direction_keys[event.keysym]
        current_dx, current_dy = direction_keys[self.direction]
        if (dx, dy) != (-current_dx, -current_dy):
            self.next_direction = event.keysym

    def tick(self):
        if not self.running:
            return

        self.direction = self.next_direction
        dx, dy = {
            "Up": (0, -1),
            "Down": (0, 1),
            "Left": (-1, 0),
            "Right": (1, 0),
        }[self.direction]

        head_x, head_y = self.snake[0]
        new_head = (head_x + dx, head_y + dy)

        if (
            new_head[0] < 0
            or new_head[0] >= GRID_WIDTH
            or new_head[1] < 0
            or new_head[1] >= GRID_HEIGHT
            or new_head in self.snake[:-1]
        ):
            self.running = False
            self.draw()
            self.canvas.create_text(
                GRID_WIDTH * CELL_SIZE // 2,
                GRID_HEIGHT * CELL_SIZE // 2,
                text=f"Игра окончена! Счёт: {self.score}\nНажмите R для перезапуска",
                fill="white",
                font=("Arial", 16),
                justify="center",
            )
            return

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 1
            self.info.config(text=f"Счёт: {self.score}")
            self.spawn_food()
        else:
            self.snake.pop()

        self.draw()
        speed = max(50, START_SPEED - self.score * 3)
        self.tick_after_id = self.root.after(speed, self.tick)

    def draw(self):
        self.canvas.delete("all")

        for x in range(GRID_WIDTH):
            for y in range(GRID_HEIGHT):
                if (x + y) % 2 == 0:
                    self.canvas.create_rectangle(
                        x * CELL_SIZE,
                        y * CELL_SIZE,
                        (x + 1) * CELL_SIZE,
                        (y + 1) * CELL_SIZE,
                        fill="#111111",
                        outline="#111111",
                    )

        food_x, food_y = self.food
        self.canvas.create_oval(
            food_x * CELL_SIZE + 3,
            food_y * CELL_SIZE + 3,
            (food_x + 1) * CELL_SIZE - 3,
            (food_y + 1) * CELL_SIZE - 3,
            fill="red",
        )

        for index, (x, y) in enumerate(self.snake):
            color = "lime green" if index == 0 else "green"
            self.canvas.create_rectangle(
                x * CELL_SIZE + 1,
                y * CELL_SIZE + 1,
                (x + 1) * CELL_SIZE - 1,
                (y + 1) * CELL_SIZE - 1,
                fill=color,
                outline="dark green",
            )


if __name__ == "__main__":
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()