# Basic agent code structure

class Agent:
	def __init__(self, name: str):
		self.name = name

	def run(self, input_data):
		"""Process the input data and return a response."""
		# Placeholder for agent logic
		return f"Agent {self.name} received: {input_data}"


if __name__ == "__main__":
	agent = Agent("BasicAgent")
	user_input = input("Enter input for the agent: ")
	response = agent.run(user_input)
	print(response)
