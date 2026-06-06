# GPT-5 Prompting Guide Summary

This guide provides prompting tips to maximize the quality of outputs from OpenAI's GPT-5, a new flagship model with significant advancements in agentic task performance, coding, raw intelligence, and steerability. The guide emphasizes that while GPT-5 performs well out-of-the-box, specific prompting strategies can further enhance its capabilities.

## Key Concepts and Prompting Tips:

### 1. Improving Agentic Task Performance:

GPT-5 is designed to excel in agentic applications, particularly with tool calling, instruction following, and long-context understanding. The guide recommends upgrading to the **Responses API** for agentic and tool-calling flows, as it persists reasoning between tool calls, leading to more efficient and intelligent outputs.

**Calibrating Agentic Eagerness (Proactivity vs. Guidance):**

*   **To Reduce Scope/Latency:**
    *   Switch to a lower `reasoning_effort` to reduce exploration depth and improve efficiency.
    *   Define clear criteria in your prompt for how the model should explore the problem space. This reduces the need for extensive reasoning.
    *   Consider setting fixed tool call budgets for maximum prescriptiveness.
    *   Provide an "escape hatch" clause (e.g., "even if it might not be fully correct") to allow the model to proceed under uncertainty when a shorter context gathering step is desired.

*   **To Encourage Autonomy/Persistence:**
    *   Increase `reasoning_effort` to encourage more thorough task completion and reduce clarifying questions.
    *   Use prompts that instruct the agent to persist until the query is completely resolved, research or deduce the most reasonable approach, and avoid handing back to the user when encountering uncertainty.

### 2. Tool Preambles for Better User Experience:

GPT-5 is trained to provide clear upfront plans and consistent progress updates via "tool preamble" messages. These can drastically improve the user's ability to follow along with complex agentic work.

*   **Steering Preamble Content:** You can control the frequency, style, and content of tool preambles in your prompt.
*   **High-Quality Preamble Prompt Example:** Always begin by rephrasing the user's goal, outline a structured plan, narrate each step succinctly, and summarize completed work distinctly from the upfront plan.

### 3. Maximizing Coding Performance:

The guide highlights GPT-5's improvements in coding, particularly for frontend and software engineering tasks. It mentions insights from AI code editor Cursor's prompt tuning work with GPT-5, suggesting that specific prompting can optimize coding performance from planning to execution.

### 4. Optimizing Intelligence and Instruction-Following:

GPT-5 shows enhanced raw intelligence and instruction adherence. The guide implies that careful prompting can further optimize these aspects, ensuring the model follows instructions precisely and delivers intelligent outputs.

## General Prompting Principles:

*   **Experiment and Iterate:** Prompting is not a one-size-fits-all exercise; continuous experimentation and iteration are encouraged to find the best solution for specific problems.
*   **Canonical Tools:** Whenever possible, adopt OpenAI's canonical tools (like the prompt optimizer tool and Responses API) to maximize the quality of model outputs.

In essence, the GPT-5 prompting guide provides actionable strategies for developers to fine-tune the model's behavior, particularly in agentic workflows and coding tasks, by adjusting parameters like `reasoning_effort` and crafting detailed instructions and tool preambles.

