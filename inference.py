import os
from openai import OpenAI
from models import Action
from server.support_ticket_env_environment import SupportTicketEnv

client = OpenAI(
    base_url=os.getenv("API_BASE_URL"),
    api_key=os.getenv("HF_TOKEN")
)

MODEL = os.getenv("MODEL_NAME")

def run_task(task_id):
    env = SupportTicketEnv(task_id)
    obs = env.reset()

    done = False
    total_score = 0

    while not done:
        prompt = f"""
        You are a customer support AI.

        Ticket: {obs.ticket_text}
        Urgency: {obs.urgency}

        Choose action:
        reply / escalate / close
        """

        res = client.chat.completions.create(
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        action_text = res.choices[0].message.content.strip().lower()

        if "escalate" in action_text:
            action = Action(action_type="escalate")
        elif "reply" in action_text:
            action = Action(action_type="reply")
        else:
            action = Action(action_type="close")

        obs, reward, done, _ = env.step(action)
        total_score += reward.score

    return total_score


if __name__ == "__main__":
    for task in ["easy", "medium", "hard"]:
        score = run_task(task)
        print(f"{task}: {score}")