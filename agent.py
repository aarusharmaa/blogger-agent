
import os
import datetime

from dotenv import load_dotenv
from google.genai import types

from google.adk.agents import Agent, LoopAgent
from google.adk.tools import agent_tool, exit_loop


# ==========================================
# 1. ENVIRONMENT CONFIGURATION
# ==========================================

load_dotenv()

MODEL = os.getenv("MODEL", "gemini-flash-latest")


# ==========================================
# 2. RETRY CONFIGURATION
# ==========================================

def get_retry_config():
    return types.GenerateContentConfig(
        http_options=types.HttpOptions(
            retry_options=types.HttpRetryOptions(
                attempts=4,
                initial_delay=2.0,
                max_delay=30.0,
                exp_base=2.0,
                jitter=0.5,
                http_status_codes=[408, 429, 500, 502, 503, 504],
            )
        )
    )


# ==========================================
# 3. SUB-AGENT: BLOG PLANNER
# ==========================================

blog_planner = Agent(
    name="BlogPlanner",
    model=MODEL,
    description="Creates a practical, skimmable outline in Markdown.",

    generate_content_config=get_retry_config(),

    instruction="""
You are a technical content strategist.

Produce a clear Markdown outline with:
- Title
- Short introduction
- 4–6 main sections
- 2–3 bullet points under each section
- Conclusion

If codebase_context exists in state, include relevant
details from it.

If validation_result contains feedback from a previous
attempt, fix those issues.

Return only the outline in Markdown.
""",

    output_key="blog_outline",
)


# ==========================================
# 4. OUTLINE VALIDATION CHECKER
# ==========================================

class OutlineValidationChecker(Agent):

    def __init__(self):
        super().__init__(
            name="OutlineValidationChecker",
            model=MODEL,
            description="Validates the generated blog outline.",

            generate_content_config=get_retry_config(),

            instruction="""
Check the outline stored in state under blog_outline.

Verify that it contains:
1. A title
2. An introduction
3. 4–6 main sections
4. 2–3 bullet points under each section
5. A conclusion

If everything is correct:
- Call the exit_loop tool.
- Respond with "ok".

If something is missing:
- Do NOT call exit_loop.
- Respond with "retry".
- Clearly list the missing pieces.

Be strict while checking.
""",

            tools=[exit_loop],

            output_key="validation_result",
        )


# ==========================================
# 5. ROBUST BLOG PLANNER
# ==========================================

robust_blog_planner = LoopAgent(
    name="RobustBlogPlanner",
    description="Creates and validates an outline with retries.",

    sub_agents=[
        blog_planner,
        OutlineValidationChecker(),
    ],

    max_iterations=3,
)


# ==========================================
# 6. SUB-AGENT: BLOG WRITER
# ==========================================

blog_writer = Agent(
    name="BlogWriter",
    model=MODEL,
    description="Writes a complete technical blog from the outline.",

    generate_content_config=get_retry_config(),

    instruction="""
Write a complete Markdown article using the outline
stored in state under blog_outline.

Guidelines:

- Audience: Software engineers.
- Skip unnecessary basics.
- Explain both how and why.
- Include concise code snippets when useful.
- Follow the outline's structure using H2 and H3 headings.
- Make the article technically accurate and practical.
- Include an introduction and conclusion.

If validation_result contains feedback from a previous
attempt, fix those issues.

Output only the final article in Markdown.
Do not wrap the entire article in a code block.
""",

    output_key="blog_post",
)


# ==========================================
# 7. BLOG POST VALIDATION CHECKER
# ==========================================

class BlogPostValidationChecker(Agent):

    def __init__(self):
        super().__init__(
            name="BlogPostValidationChecker",
            model=MODEL,
            description="Validates the final technical blog.",

            generate_content_config=get_retry_config(),

            instruction="""
Check the blog stored in state under blog_post.

Verify:
1. It has an introduction.
2. It has clear sections matching the outline.
3. Technical explanations are accurate and clear.
4. Code snippets are relevant, if included.
5. It has a proper conclusion.

If everything passes:
- Call the exit_loop tool.
- Respond with "ok".

If something is incorrect or missing:
- Do NOT call exit_loop.
- Respond with "retry".
- List the specific corrections required.

Be strict while checking.
""",

            tools=[exit_loop],

            output_key="validation_result",
        )


# ==========================================
# 8. ROBUST BLOG WRITER
# ==========================================

robust_blog_writer = LoopAgent(
    name="RobustBlogWriter",
    description="Writes and validates a blog with retries.",

    sub_agents=[
        blog_writer,
        BlogPostValidationChecker(),
    ],

    max_iterations=3,
)


# ==========================================
# 9. CONVERT AGENTS INTO TOOLS
# ==========================================

planner_tool = agent_tool.AgentTool(
    agent=robust_blog_planner
)

writer_tool = agent_tool.AgentTool(
    agent=robust_blog_writer
)


# ==========================================
# 10. ROOT AGENT: BLOGGER
# ==========================================

root_agent = Agent(
    name="Blogger",
    model=MODEL,
    description="Multi-agent system that plans, writes and validates technical blogs.",

    generate_content_config=get_retry_config(),

    instruction=f"""
You are the main Blogger agent.

When the user provides a blog topic, follow these steps:

STEP 1:
Call planner_tool to generate and validate the outline.

STEP 2:
Use the generated outline and call writer_tool
to create and validate the complete blog.

STEP 3:
Present the final blog post.

STEP 4:
At the end, provide:
- 3 alternative blog titles.
- 2 tweet-length promotional hooks.

Important:
- Do not skip the planning stage.
- Do not skip the writing stage.
- Use the outline generated by the planner.
- Do not invent technical information.
- Keep the final output well structured.

Today's date:
{datetime.datetime.now().strftime("%Y-%m-%d")}
""",

    tools=[
        planner_tool,
        writer_tool,
    ],
)
