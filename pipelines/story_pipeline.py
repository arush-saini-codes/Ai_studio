from schemas.story_schema import Story, StoryContext
from app.logging_config import setup_logging
from providers.provider_registry import ProviderRegistry
from app.config import Config

logger = setup_logging()

class StoryPipeline:
    def __init__(self):
        # Setup provider using LLM_FALLBACK_ORDER
        pass

    def run(self, context: StoryContext) -> Story:
        logger.info(f"Generating story for topic: {context.topic}")
        # Call provider here
        # Return a mock Story for now
        return Story(
            title="Sample Title",
            hook="Hook text",
            setup="Setup text",
            problem="Problem text",
            escalation="Escalation text",
            twist="Twist text",
            payoff="Payoff text"
        )
