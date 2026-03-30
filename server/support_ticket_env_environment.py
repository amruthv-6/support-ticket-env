from uuid import uuid4
from openenv.core.env_server.interfaces import Environment
from openenv.core.env_server.types import State

from models import Action, Observation, Reward
# ---------------------------
# TASK DEFINITIONS (3 levels)
# ---------------------------
TASKS = {
    "easy": {
        "ticket": "I forgot my password and cannot login",
        "expected": "reply",
        "urgency": 1
    },
    "medium": {
        "ticket": "My payment failed but money was deducted",
        "expected": "escalate",
        "urgency": 2
    },
    "hard": {
        "ticket": "Legal complaint regarding data breach and privacy violation",
        "expected": "escalate",
        "urgency": 3
    }
}


# ---------------------------
# ENVIRONMENT CLASS
# ---------------------------
class SupportTicketEnv(Environment):
    SUPPORTS_CONCURRENT_SESSIONS = True

    def __init__(self, task_id="easy"):
        self.task_id = task_id
        self.task = TASKS[task_id]
        self._state = State(episode_id=str(uuid4()), step_count=0)
        self.history = []
        self.done = False

    # ---------------------------
    # RESET FUNCTION
    # ---------------------------
    def reset(self) -> Observation:
        self._state = State(episode_id=str(uuid4()), step_count=0)
        self.history = []
        self.done = False

        return Observation(
            ticket_text=self.task["ticket"],
            urgency=self.task["urgency"],
            history=self.history,
        )

    # ---------------------------
    # STEP FUNCTION
    # ---------------------------
    def step(self, action: Action):
        self._state.step_count += 1

        correct_action = self.task["expected"]

        # Reward logic
        if action.action_type == correct_action:
            reward = 1.0
            done = True
            reason = "Correct action"
        elif action.action_type == "reply":
            reward = 0.3
            done = False
            reason = "Partial handling"
        else:
            reward = 0.0
            done = True
            reason = "Wrong action"

        self.history.append(action.action_type)
        self.done = done

        observation = Observation(
            ticket_text=self.task["ticket"],
            urgency=self.task["urgency"],
            history=self.history,
        )

        info = {"reason": reason}

        return observation, reward, done, info

    # ---------------------------
    # STATE FUNCTION
    # ---------------------------
    @property
    def state(self) -> State:
        return self._state