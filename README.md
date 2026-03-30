# 🚀 Support Ticket Resolution OpenEnv Environment

## 📌 Overview

This project implements a real-world reinforcement learning (RL) environment for **customer support ticket resolution** using the OpenEnv framework.

The environment simulates how human support agents analyze incoming tickets and decide whether to reply, escalate, or close the issue. This allows AI agents to learn structured decision-making using reward signals.

---

## 🧠 Problem Motivation

Customer support is a real-world workflow used in every company. Automating this process requires AI systems that can:

- Understand user queries
- Identify urgency levels
- Choose correct actions
- Avoid harmful or incorrect responses

This environment models that decision-making pipeline.

---

## ⚙️ Environment Design

### 📊 Observation Space

Each observation contains:

```json
{
  "ticket_text": "string",
  "urgency": "integer (1 = low, 3 = high)",
  "history": ["list of previous actions"]
}
```
### 🎮 Action Space
The agent can take one of the following actions:
	•	reply → Respond to the user directly
	•	escalate → Forward the issue to higher support
	•	close → Close the ticket
⭐ Reward Function
The reward is designed to provide meaningful feedback:
Action Result    	Reward
-------------------------
Correct action	  1.0
-------------------------
Partial handling	0.3
-------------------------
Wrong action	    0.0
-------------------------
•	Encourages correct decision-making
•	Penalizes incorrect choices
•	Provides intermediate feedback

🧪 Tasks (Difficulty Levels)
🟢 Easy Task
	•	Ticket: “I forgot my password and cannot login”
	•	Expected action: reply
🟡 Medium Task
	•	Ticket: “My payment failed but money was deducted”
	•	Expected action: escalate
🔴 Hard Task
	•	Ticket: “Legal complaint regarding data breach and privacy violation”
	•	Expected action: escalate
---
🧩 OpenEnv Compliance
This environment fully follows OpenEnv specifications:
	•	reset() → Initializes the environment
	•	step(action) → Executes an action
	•	state() → Returns current state
	•	Typed models:
	•	Observation
	•	Action
	•	Reward
	•	Includes openenv.yaml metadata
---
🤖 Baseline Inference
The inference.py script runs an LLM agent to interact with the environment.
Required Environment Variables
export API_BASE_URL=<api_url>
export MODEL_NAME=<model_name>
export HF_TOKEN=<api_key>

Run Inference
python inference.py

---
🐳 Docker Support
This environment is fully containerized.
Build
docker build -t support-ticket-env .

Run
docker run -p 8000:8000 support-ticket-env

---
🚀 Deployment
The environment is deployed using Hugging Face Spaces with Docker support.
---
📈 Key Highlights
	•	Real-world problem simulation (customer support automation)
	•	Multi-level tasks (easy → hard)
	•	Reward shaping (0–1 range)
	•	Fully OpenEnv compliant
	•	Works with LLM-based agents
	•	Reproducible evaluation setup
---
📌 Future Improvements
	•	Multi-turn conversations
	•	Dynamic ticket generation
	•	More realistic workflows
	•	Advanced grading logic
	•	Multi-agent collaboration
---
🏁 Conclusion
This project demonstrates how reinforcement learning environments can be applied to real-world business workflows like customer support, making it a valuable benchmark for evaluating intelligent AI agents.
---
