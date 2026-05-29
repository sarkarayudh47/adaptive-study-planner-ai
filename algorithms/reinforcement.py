import random
import numpy as np


ACTIONS = ["study", "break", "sleep"]


class ReinforcementScheduler:

    def __init__(self):

        self.num_slots = 24

        self.q_table = np.zeros((self.num_slots, len(ACTIONS)))

        self.learning_rate = 0.1
        self.discount_factor = 0.9
        self.epsilon = 0.2

    def get_reward(self, action):

        if action == 0:
            return 5

        elif action == 1:
            return 2

        else:
            return 1

    def train(self, episodes=50):

        for _ in range(episodes):

            for state in range(self.num_slots - 1):

                if random.uniform(0, 1) < self.epsilon:
                    action = random.randint(0, 2)

                else:
                    action = np.argmax(self.q_table[state])

                reward = self.get_reward(action)

                next_state = state + 1

                old_value = self.q_table[state, action]

                future_reward = np.max(self.q_table[next_state])

                new_value = old_value + self.learning_rate * (
                    reward +
                    self.discount_factor * future_reward -
                    old_value
                )

                self.q_table[state, action] = new_value

    def get_best_slots(self):

        study_scores = self.q_table[:, 0]

        best_slots = np.argsort(study_scores)[::-1]

        return best_slots[:8]
